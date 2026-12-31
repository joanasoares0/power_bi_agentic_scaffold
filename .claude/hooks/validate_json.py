"""PostToolUse: after editing a JSON file in src/, check that it is still valid."""
import json
import os
import sys

sys.stdin.reconfigure(encoding="utf-8")
path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "")
normalized = path.replace("\\", "/").lower()
JSON_FILES = (".json", ".pbir", ".pbism", ".pbip", ".platform")

if "/src/" in normalized and normalized.endswith(JSON_FILES) and os.path.exists(path):
    try:
        with open(path, encoding="utf-8-sig") as file:
            json.load(file)
    except ValueError as error:  # Invalid JSON or invalid UTF-8
        print(f"{path} is not valid JSON: {error}. Fix it before continuing.", file=sys.stderr)
        sys.exit(2)  # The file is already written: this tells the agent about the error.
