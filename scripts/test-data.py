"""Tests the deployed semantic models. Two checks per model:

1. Every measure evaluates without an error. Automatic: nothing to write.
2. The DAX function Tests.Run, if the model has one: every row must have Passed = TRUE.
   Start from scripts/tests/functions.template.tmdl.

A model without Tests.Run gives a warning. Set REQUIRE_TESTS=true to make it fail.
"""
import json
import os
import re
import subprocess
from pathlib import Path
from uuid import UUID

from dotenv import load_dotenv

MEASURES_PER_QUERY = 20
MEASURE = re.compile(r"^\tmeasure\s+('(?:[^']|'')+'|[^\s=]+)\s*=", re.M)
TESTS_RUN = re.compile(r"^function\s+'?Tests\.Run'?\s*=", re.M | re.I)


def run_fab(*args: str):
    result = subprocess.run(
        ["fab", *args, "--output_format", "json"],
        stdout=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        timeout=120,
    )
    if result.returncode:
        print(result.stdout, flush=True)
        result.check_returncode()
    return json.loads(result.stdout)["result"]["data"][0]


def run_dax(model_id: UUID, query: str):
    """Returns (rows, error). Raises when the request itself fails, e.g. no permission."""
    response = run_fab(
        "api", "-A", "powerbi", f"datasets/{model_id}/executeQueries",
        "-X", "post", "-i", json.dumps({"queries": [{"query": query}]}),
    )
    body = response["text"]
    if response["status_code"] == 400:  # The query was refused: DAX error
        return None, json.dumps(body)
    if response["status_code"] != 200:
        raise RuntimeError(f"Query request failed: {json.dumps(response)}")
    if "error" in body:
        return None, json.dumps(body["error"])
    result = body["results"][0]
    if "error" in result:
        return None, json.dumps(result["error"])
    return result["tables"][0]["rows"], None


def read_measures(definition: Path):
    names = []
    for file in sorted((definition / "tables").glob("*.tmdl")):
        for name in MEASURE.findall(file.read_text(encoding="utf-8-sig")):
            names.append(name[1:-1].replace("''", "'") if name.startswith("'") else name)
    return names


def measures_query(names):
    columns = (f'"M{index}", [{name.replace("]", "]]")}]' for index, name in enumerate(names))
    return f"EVALUATE ROW ( {', '.join(columns)} )"


def check_measures(model_id: UUID, names):
    """Evaluates every measure with no filter. Values are never printed."""
    failures = []
    for start in range(0, len(names), MEASURES_PER_QUERY):
        group = names[start:start + MEASURES_PER_QUERY]
        if run_dax(model_id, measures_query(group))[1] is None:
            continue
        for name in group:  # Something in the group failed: find out which
            error = run_dax(model_id, measures_query([name]))[1]
            if error:
                failures.append(f"[{name}] does not evaluate: {error}")
    return failures


def print_table(rows, columns):
    table = [columns] + [
        [" ".join(str(row.get(f"[{column}]", "")).splitlines()) for column in columns] for row in rows
    ]
    widths = [max(len(row[index]) for row in table) for index in range(len(columns))]
    for index, cells in enumerate(table):
        print(" | ".join(cell.ljust(width) for cell, width in zip(cells, widths)), flush=True)
        if index == 0:
            print("-+-".join("-" * width for width in widths), flush=True)


def check_tests_run(model_id: UUID):
    rows, error = run_dax(model_id, "EVALUATE Tests.Run()")
    if error:
        return [f"Tests.Run failed: {error}"]
    if not rows:
        return ["Tests.Run returned no tests"]
    print_table(rows, ["TestName", "Expected", "Actual", "Passed"])
    return [f"Test failed: {json.dumps(row)}" for row in rows if row.get("[Passed]") is not True]


def main():
    root = Path(__file__).resolve().parents[1]
    load_dotenv(root / ".env")

    workspace_name = os.getenv("WORKSPACE_NAME")
    if not workspace_name:
        raise ValueError("Set WORKSPACE_NAME in the environment or root .env file")
    require_tests = (os.getenv("REQUIRE_TESTS") or "").strip().lower() == "true"

    print(f"Target workspace: {workspace_name}", flush=True)

    models = sorted((root / "src").rglob("*.SemanticModel/.platform"))
    if not models:
        raise ValueError("No semantic models found in src")

    failures = []
    for platform_file in models:
        platform = json.loads(platform_file.read_text(encoding="utf-8-sig"))
        display_name = platform["metadata"]["displayName"]
        definition = platform_file.parent / "definition"
        print(f"\nTesting semantic model: {display_name}", flush=True)

        model_id = UUID(
            run_fab("get", f"/{workspace_name}.Workspace/{display_name}.SemanticModel", "-q", "id", "-f")
        )

        measures = read_measures(definition)
        found = check_measures(model_id, measures)
        print(f"Measures that evaluate: {len(measures) - len(found)} of {len(measures)}", flush=True)

        if any(TESTS_RUN.search(file.read_text(encoding="utf-8-sig")) for file in definition.glob("*.tmdl")):
            found += check_tests_run(model_id)
        elif require_tests:
            found.append("The model has no Tests.Run function, and REQUIRE_TESTS is true")
        else:
            prefix = "::warning::" if os.getenv("GITHUB_ACTIONS") else "WARNING: "
            print(f"{prefix}{display_name} has no Tests.Run function: its numbers were not tested. "
                  "Start from scripts/tests/functions.template.tmdl", flush=True)

        failures += [f"{display_name}: {failure}" for failure in found]

    if failures:
        raise SystemExit("\nSemantic model tests failed:\n" + "\n".join(failures))
    print("\nAll checks passed", flush=True)


if __name__ == "__main__":
    main()
