#!/usr/bin/env python3
"""PostToolUse hook: warn if a written Markdown brief still has {{...}} placeholders."""
import json
import re
import sys


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return

    tool_input = data.get("tool_input") or {}
    path = tool_input.get("file_path") or tool_input.get("path") or ""
    if not path.endswith(".md"):
        return

    try:
        with open(path, encoding="utf-8", errors="ignore") as fh:
            text = fh.read()
    except Exception:
        return

    if re.search(r"\{\{[^}]+\}\}", text):
        message = (
            "Heads up: " + path + " still contains {{...}} template placeholders. "
            "Fill every variable before treating the brief as final."
        )
        print(json.dumps({"systemMessage": message}))


if __name__ == "__main__":
    main()
