"""What refresh.py and test-data.py have in common: settings, the models in src/ and Fabric CLI calls."""
import json
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from uuid import UUID

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
CLI_TIMEOUT_SECONDS = 120


class FabError(RuntimeError):
    """Fabric CLI failed, or the service answered with an unexpected status."""


@dataclass(frozen=True)
class LocalModel:
    """A semantic model of the repository."""

    name: str
    definition: Path


def say(message: str = ""):
    """Prints at once, so that the pipeline log follows the work."""
    print(message, flush=True)


def target_workspace() -> str:
    """Name of the workspace, from the environment or from .env. The environment wins."""
    load_dotenv(ROOT / ".env")
    name = (os.getenv("WORKSPACE_NAME") or "").strip()
    if not name:
        raise SystemExit("WORKSPACE_NAME is empty. Set it in .env or in the environment.")
    return name


def local_models() -> list[LocalModel]:
    """Every *.SemanticModel folder in src/, at any depth, with its display name."""
    found = []
    for folder in sorted((ROOT / "src").rglob("*.SemanticModel")):
        platform = folder / ".platform"
        if platform.is_file():
            metadata = json.loads(platform.read_text(encoding="utf-8-sig"))["metadata"]
            found.append(LocalModel(metadata["displayName"], folder / "definition"))
    if not found:
        if any((ROOT / "src").rglob("*.Report")):  # reports connected to a model of another repository
            say("There are only reports in src/: no model to refresh or test.")
            raise SystemExit(0)
        raise SystemExit("There is no semantic model in src/.")
    return found


def fab(*arguments: str):
    """Runs one Fabric CLI command and returns the first item of its answer."""
    try:
        done = subprocess.run(
            ["fab", *arguments, "--output_format", "json"],
            stdout=subprocess.PIPE, encoding="utf-8", timeout=CLI_TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        raise FabError(f"fab {arguments[0]} did not answer in {CLI_TIMEOUT_SECONDS} seconds") from None
    if done.returncode != 0:
        raise FabError(f"fab {arguments[0]} ended with code {done.returncode}: {done.stdout.strip()}")
    try:
        return json.loads(done.stdout)["result"]["data"][0]
    except (ValueError, LookupError, TypeError):
        raise FabError(f"fab {arguments[0]} gave an unexpected answer: {done.stdout.strip()}") from None


def item_id(path: str) -> UUID:
    """ID of a workspace or item, e.g. /Sales Dev.Workspace/Sales.SemanticModel."""
    return UUID(fab("get", path, "-q", "id", "-f"))


def power_bi(endpoint: str, body: dict | None = None, *options: str) -> dict:
    """Calls the Power BI REST API: POST when there is a body, GET when there is none."""
    request = ["api", "-A", "powerbi", endpoint]
    if body is not None:
        request += ["-X", "post", "-i", json.dumps(body)]
    return fab(*request, *options)
