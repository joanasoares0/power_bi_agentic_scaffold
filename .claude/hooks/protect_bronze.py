"""PreToolUse: existing files in context/bronze/ are never edited. New ones are allowed."""
import json
import os
import sys

sys.stdin.reconfigure(encoding="utf-8")
path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "")

if "/context/bronze/" in path.replace("\\", "/").lower() and os.path.exists(path):
    print(
        "context/bronze/ holds the raw information and is never edited. "
        "Write the correction in context/silver/, or add a new file to bronze.",
        file=sys.stderr,
    )
    sys.exit(2)  # Exit code 2 blocks the action.
