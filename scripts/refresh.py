"""Refreshes, one at a time, the deployed version of every semantic model in src/.

A model that fails does not stop the others. The run fails at the end if any did.
"""
import os
import time
from uuid import UUID

from fab_client import FabError, item_id, local_models, power_bi, say, target_workspace

SECONDS_BETWEEN_CHECKS = 10
STILL_RUNNING = {"NotStarted", "InProgress", "Unknown"}


def start(refreshes: str) -> UUID:
    """Asks for a full refresh and returns its ID, which the service sends in the headers."""
    answer = power_bi(refreshes, {"type": "Full"}, "--show_headers")
    if answer["status_code"] != 202:
        raise FabError(f"the refresh was not accepted: {answer}")
    headers = {name.lower(): value for name, value in answer["headers"].items()}
    location = headers.get("location", "").rstrip("/")
    refresh_id = location.split("/")[-1] or headers.get("requestid")
    if not refresh_id:
        raise FabError("the refresh started, but the service did not say its ID")
    return UUID(refresh_id)


def wait(refresh: str, minutes: float) -> str:
    """Follows a refresh until it ends, and returns its last status."""
    deadline = time.monotonic() + minutes * 60
    previous = None
    while time.monotonic() < deadline:
        answer = power_bi(refresh)
        if answer["status_code"] not in (200, 202):
            raise FabError(f"could not read the status: {answer}")
        details = answer["text"]
        status = details.get("extendedStatus") or details["status"]
        if status != previous:
            say(f"  {status}")
            previous = status
        if status not in STILL_RUNNING:
            if status != "Completed":
                raise FabError(f"ended as {status}: {details}")
            return status
        time.sleep(SECONDS_BETWEEN_CHECKS)
    raise FabError(f"still running after {minutes:g} minutes. It was not cancelled: check it in the service")


def main():
    workspace = target_workspace()
    minutes = float(os.getenv("REFRESH_TIMEOUT_MINUTES") or 10)
    models = local_models()
    say(f"Workspace: {workspace}")
    root = f"/{workspace}.Workspace"
    workspace_id = item_id(root)

    problems = []
    for model in models:
        say(f"Refreshing {model.name}")
        try:
            refreshes = f"groups/{workspace_id}/datasets/{item_id(f'{root}/{model.name}.SemanticModel')}/refreshes"
            wait(f"{refreshes}/{start(refreshes)}", minutes)
        except Exception as error:  # whatever happened, the other models still get their turn
            say(f"  Failed: {type(error).__name__}: {error}")
            problems.append(model.name)

    if problems:
        raise SystemExit(f"Not refreshed: {', '.join(problems)}")
    say(f"{len(models)} model(s) refreshed")


if __name__ == "__main__":
    main()
