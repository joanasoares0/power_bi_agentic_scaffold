"""Tests the deployed semantic models. Two checks per model:

1. Every measure evaluates without an error. Automatic: nothing to write.
2. The DAX function Tests.Run, if the model has one: every row must have Passed = TRUE.
   Start from scripts/tests/functions.template.tmdl.

A model without Tests.Run gives a warning. Set REQUIRE_TESTS=true to make it fail.
A model that cannot be tested, e.g. because it is not deployed, fails and does not stop the others.
"""
import json
import os
import re
from pathlib import Path
from uuid import UUID

from fab_client import item_id, local_models, power_bi, say, target_workspace

MEASURES_PER_QUERY = 20
MEASURE = re.compile(r"^\tmeasure\s+('(?:[^']|'')+'|[^\s=]+)\s*=", re.M)
TESTS_RUN = re.compile(r"^function\s+'?Tests\.Run'?\s*=", re.M | re.I)


def run_dax(model_id: UUID, query: str):
    """Returns (rows, error). Raises when the request itself fails, e.g. no permission."""
    answer = power_bi(f"datasets/{model_id}/executeQueries", {"queries": [{"query": query}]})
    status, body = answer["status_code"], answer["text"]
    if status == 400:  # The query was refused: DAX error
        return None, json.dumps(body)
    if status != 200:
        raise RuntimeError(f"The query was not run: {json.dumps(answer)}")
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


def check_measures(model_id: UUID, names, failures: list):
    """Evaluates every measure with no filter. Values are never printed."""
    for start in range(0, len(names), MEASURES_PER_QUERY):
        group = names[start:start + MEASURES_PER_QUERY]
        if run_dax(model_id, measures_query(group))[1] is None:
            continue
        for name in group:  # Something in the group failed: find out which
            error = run_dax(model_id, measures_query([name]))[1]
            if error:
                failures.append(f"[{name}] does not evaluate: {error}")


def print_table(rows, columns):
    table = [columns] + [
        [" ".join(str(row.get(f"[{column}]", "")).splitlines()) for column in columns] for row in rows
    ]
    widths = [max(len(row[index]) for row in table) for index in range(len(columns))]
    for index, cells in enumerate(table):
        say(" | ".join(cell.ljust(width) for cell, width in zip(cells, widths)))
        if index == 0:
            say("-+-".join("-" * width for width in widths))


def check_tests_run(model_id: UUID):
    rows, error = run_dax(model_id, "EVALUATE Tests.Run()")
    if error:
        return [f"Tests.Run failed: {error}"]
    if not rows:
        return ["Tests.Run returned no tests"]
    print_table(rows, ["TestName", "Expected", "Actual", "Passed"])
    return [f"Test failed: {json.dumps(row)}" for row in rows if row.get("[Passed]") is not True]


def check_model(model, workspace: str, require_tests: bool, failures: list):
    """Both checks on one model. Adds to failures as it goes: if a request breaks, what was found is kept."""
    model_id = item_id(f"/{workspace}.Workspace/{model.name}.SemanticModel")
    measures = read_measures(model.definition)
    check_measures(model_id, measures, failures)
    say(f"Measures that evaluate: {len(measures) - len(failures)} of {len(measures)}")

    files = model.definition.glob("*.tmdl")
    if any(TESTS_RUN.search(file.read_text(encoding="utf-8-sig")) for file in files):
        failures += check_tests_run(model_id)
    elif require_tests:
        failures.append("The model has no Tests.Run function, and REQUIRE_TESTS is true")
    else:
        prefix = "::warning::" if os.getenv("GITHUB_ACTIONS") else "WARNING: "
        say(f"{prefix}{model.name} has no Tests.Run function: its numbers were not tested. "
            "Start from scripts/tests/functions.template.tmdl")


def main():
    workspace = target_workspace()
    require_tests = (os.getenv("REQUIRE_TESTS") or "").strip().lower() == "true"
    models = local_models()
    say(f"Workspace: {workspace}")

    failures = []
    for model in models:
        say(f"\nTesting {model.name}")
        found = []
        try:
            check_model(model, workspace, require_tests, found)
        except Exception as error:  # whatever happened, the other models still get their turn
            say(f"  Failed: {type(error).__name__}: {error}")
            found.append(f"The tests did not finish: {type(error).__name__}: {error}")
        failures += [f"{model.name}: {failure}" for failure in found]

    if failures:
        raise SystemExit("\nSemantic model tests failed:\n" + "\n".join(failures))
    say("\nAll checks passed")


if __name__ == "__main__":
    main()
