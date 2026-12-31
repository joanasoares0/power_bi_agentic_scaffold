"""Publishes the semantic models and reports in src/ to one Fabric workspace, with fabric-cicd.

Settings, from the environment or from .env (see .env.example):
    WORKSPACE_NAME   where to publish. Required
    ENVIRONMENT      which values of src/parameter.yml to use. Default: DEV
    AUTH             INTERACTIVE (default), CLI or SPN

Items that exist in the workspace and not in src/ are left alone.
"""
import os

import azure.identity
from fabric_cicd import FabricWorkspace, publish_all_items

from fab_client import ROOT, say, target_workspace

ITEM_TYPES = ["SemanticModel", "Report"]
SIGN_IN = {
    "INTERACTIVE": azure.identity.InteractiveBrowserCredential,  # opens the browser
    "CLI": azure.identity.AzureCliCredential,  # reuses "az login"
    "SPN": azure.identity.EnvironmentCredential,  # reads the AZURE_* variables
}


def setting(name: str, default: str) -> str:
    return (os.getenv(name) or default).strip().upper()


def main():
    workspace = target_workspace()
    environment = setting("ENVIRONMENT", "DEV")
    sign_in = setting("AUTH", "INTERACTIVE")
    if sign_in not in SIGN_IN:
        raise SystemExit(f"AUTH is '{sign_in}'. Use one of: {', '.join(SIGN_IN)}")

    say(f"Publishing {' and '.join(ITEM_TYPES)} items to '{workspace}' ({environment}, sign-in: {sign_in})")
    publish_all_items(FabricWorkspace(
        workspace_name=workspace,
        environment=environment,
        repository_directory=str(ROOT / "src"),
        item_type_in_scope=ITEM_TYPES,
        token_credential=SIGN_IN[sign_in](),
    ))


if __name__ == "__main__":
    main()
