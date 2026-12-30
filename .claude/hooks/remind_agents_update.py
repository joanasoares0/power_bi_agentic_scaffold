"""PostToolUse: when context/silver/ changes, remind the agent that AGENTS.md may need an update."""
import json
import sys

sys.stdin.reconfigure(encoding="utf-8")
path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "")
normalized = path.replace("\\", "/").lower()

if "/context/silver/" in normalized and "/example/" not in normalized:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": (
                "context/silver/ changed. Before finishing, compare it with AGENTS.md and propose "
                "the update to the person. Do not change AGENTS.md without approval."
            ),
        }
    }))
