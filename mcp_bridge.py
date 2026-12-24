#!/usr/bin/env python3
"""
Ultra-lightweight MCP (Model Context Protocol) stdio bridge for Claude Desktop.
Forwards JSON-RPC MCP calls from Claude Desktop (or any MCP client) to your
Colab Win11 Desktop & Blender server URL with zero third-party dependencies.

Usage:
  COLAB_DESKTOP_URL=https://your-tunnel-url.trycloudflare.com python mcp_bridge.py
"""
import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = os.environ.get("COLAB_DESKTOP_URL", "http://127.0.0.1:8000").rstrip("/")
MCP_CLIENT = os.environ.get("COLAB_MCP_CLIENT", "generic").strip() or "generic"
ACCESS_TOKEN = os.environ.get("COLAB_ACCESS_TOKEN", "").strip()
MCP_ENDPOINT = f"{BASE_URL}/mcp"


def forward_to_colab(payload: dict) -> dict:
    data = json.dumps(payload).encode("utf-8")
    hdrs = {"Content-Type": "application/json", "X-MCP-Client": MCP_CLIENT, "User-Agent": "ColabStudioOS/2.2"}
    if ACCESS_TOKEN:
        hdrs["Authorization"] = f"Bearer {ACCESS_TOKEN}"
    req = urllib.request.Request(
        MCP_ENDPOINT,
        data=data,
        headers=hdrs,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=130) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        return {
            "jsonrpc": "2.0",
            "id": payload.get("id"),
            "error": {"code": -32000, "message": f"Cannot reach Colab Desktop at {MCP_ENDPOINT}: {exc}"},
        }


def main():
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue

        # Notifications have no id and require no response
        if "id" not in msg:
            continue

        response = forward_to_colab(msg)
        sys.stdout.write(json.dumps(response) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
