"""PreToolUse: ask for confirmation before an MCP tool changes a published model.

Read-only operations go ahead as usual. Anything not recognized as read-only
asks, so a new or unknown operation is never let through silently.
"""
import json
import re
import sys

sys.stdin.reconfigure(encoding="utf-8")

# Adapt these to the tools of your MCP server (list them with /mcp).
READ_ONLY_TOOL = re.compile(r"dax_query|execute_?query|(^|_)(get|list|search|find|read|describe)(_|$)", re.I)
READ_ONLY_OPERATION = re.compile(r"(get|list|find|help|validate|execute|connect)", re.I)
TOOLS_WITH_READ_ONLY_EXECUTE = re.compile(r"dax_query", re.I)


def find_operation(value):
    """Return the first "operation" found in the tool input, at any depth."""
    if isinstance(value, dict):
        for key, item in value.items():
            if key.lower() == "operation" and isinstance(item, str):
                return item
        value = list(value.values())
    if isinstance(value, list):
        for item in value:
            found = find_operation(item)
            if found:
                return found
    return None


event = json.load(sys.stdin)
tool = event.get("tool_name", "").split("__")[-1]
operation = find_operation(event.get("tool_input"))

if operation:
    read_only = bool(READ_ONLY_OPERATION.match(operation))
    if operation.lower().startswith("execute") and not TOOLS_WITH_READ_ONLY_EXECUTE.search(tool):
        read_only = False
else:
    read_only = bool(READ_ONLY_TOOL.search(tool))

if not read_only:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": (
                f"This may change a published model: {tool} ({operation or 'operation not stated'}). "
                "Check the workspace and the model before approving."
            ),
        }
    }))
