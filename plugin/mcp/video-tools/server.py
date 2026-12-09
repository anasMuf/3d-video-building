#!/usr/bin/env python3
"""Minimal MCP server (stdio, newline-delimited JSON-RPC 2.0).

Exposes one tool:
  estimate_duration(stages: int) -> rough seconds for a build-progression video.

No third-party dependencies — Python 3 standard library only.
"""
import json
import sys


def send(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj) + "\n")
    sys.stdout.flush()


TOOLS = [
    {
        "name": "estimate_duration",
        "description": "Estimate rough duration in seconds for a staged 3D build video "
        "(~7s per stage plus an 8s reveal).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "stages": {"type": "integer", "minimum": 1}
            },
            "required": ["stages"],
        },
    }
]


def call_tool(name: str, args: dict) -> str:
    if name == "estimate_duration":
        stages = int(args.get("stages", 6))
        seconds = stages * 7 + 8
        return "~" + str(seconds) + "s (" + str(stages) + " stages: 7s each + 8s reveal)"
    raise ValueError("unknown tool: " + str(name))


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except Exception:
            continue

        method = msg.get("method")
        msg_id = msg.get("id")

        if method == "initialize":
            params = msg.get("params") or {}
            send({
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": params.get("protocolVersion", "2024-11-05"),
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "video-tools", "version": "0.1.0"},
                },
            })
        elif method == "notifications/initialized":
            continue
        elif method == "tools/list":
            send({"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            params = msg.get("params") or {}
            try:
                text = call_tool(params.get("name", ""), params.get("arguments") or {})
                send({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {"content": [{"type": "text", "text": text}]},
                })
            except Exception as exc:
                send({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "error": {"code": -32602, "message": str(exc)},
                })
        elif msg_id is not None:
            send({
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32601, "message": "method not found"},
            })


if __name__ == "__main__":
    main()
