"""
One-Click MCP Setup for Antigravity, Claude Desktop, OpenAI Codex CLI & ChatGPT/Remote MCP.
- Antigravity: Native Streamable HTTP (`url`) written to official ~/.gemini/config/mcp_config.json (ZERO bridge needed!)
- Claude Desktop: Full resolved python.exe path + zero-file inline stdio bridge (no Windows Store python stub bugs!)
- Codex CLI: Native Streamable HTTP (`url`) in ~/.codex/config.toml
"""
import json
import os
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
CFG_FILE = APP_DIR / "launcher_config.json"

INLINE_MCP_BRIDGE = (
    "import json,os,sys,urllib.request;"
    "u=os.environ['COLAB_DESKTOP_URL'].rstrip('/')+'/mcp';"
    "c=os.environ.get('COLAB_MCP_CLIENT','claude')\n"
    "for l in sys.stdin:\n"
    " l=l.strip()\n"
    " if not l:continue\n"
    " try:\n"
    "  m=json.loads(l)\n"
    "  if 'id' not in m:continue\n"
    "  req=urllib.request.Request(u,l.encode(),{'Content-Type':'application/json','X-MCP-Client':c,'User-Agent':'ColabStudioOS/2.0'})\n"
    "  sys.stdout.write(urllib.request.urlopen(req,timeout=120).read().decode().strip()+'\\n')\n"
    " except Exception as e:\n"
    "  try:rid=json.loads(l).get('id')\n"
    "  except Exception:rid=None\n"
    "  if rid is not None:sys.stdout.write(json.dumps({'jsonrpc':'2.0','id':rid,'error':{'code':-32000,'message':str(e)}})+'\\n')\n"
    " sys.stdout.flush()"
)


def get_colab_url(explicit_url: str = "") -> str:
    if explicit_url.startswith("http"):
        return explicit_url.rstrip("/")
    if CFG_FILE.exists():
        try:
            u = json.loads(CFG_FILE.read_text(encoding="utf-8")).get("colab_url", "")
            if u.startswith("http"):
                return u.rstrip("/")
        except Exception:
            pass
    return "http://127.0.0.1:8000"


def merge_json_mcp(path: Path, entry: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {}
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            data = {}
    servers = data.setdefault("mcpServers", {})
    servers.pop("colab-win11-blender", None)
    servers["colab-studio-os"] = entry
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def merge_codex_toml(path: Path, url: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    for m1, m2 in (
        ("# >>> colab-win11-blender MCP >>>", "# <<< colab-win11-blender MCP <<<"),
        ("# >>> colab-studio-os MCP >>>", "# <<< colab-studio-os MCP <<<"),
    ):
        if m1 in existing and m2 in existing:
            existing = existing.split(m1)[0] + existing.split(m2)[1].lstrip("\n")
    m1, m2 = "# >>> colab-studio-os MCP >>>", "# <<< colab-studio-os MCP <<<"
    block = (
        f"{m1}\n"
        f"[mcp_servers.colab-studio-os]\n"
        f'url = "{url}/mcp?client=codex"\n'
        f"{m2}\n"
    )
    sep = "\n" if existing and not existing.endswith("\n") else ""
    path.write_text(existing + sep + block, encoding="utf-8")


def setup_all(url: str = "") -> list[str]:
    target_url = get_colab_url(url)
    home = Path.home()
    appdata = Path(os.environ.get("APPDATA", home / "AppData" / "Roaming"))

    agy_entry = {"url": f"{target_url}/mcp?client=antigravity"}
    claude_entry = {
        "command": sys.executable,
        "args": ["-u", "-c", INLINE_MCP_BRIDGE],
        "env": {"COLAB_DESKTOP_URL": target_url, "COLAB_MCP_CLIENT": "claude"},
    }

    merge_json_mcp(home / ".gemini" / "config" / "mcp_config.json", agy_entry)
    merge_json_mcp(home / ".gemini" / "antigravity" / "mcp_config.json", agy_entry)
    merge_json_mcp(appdata / "Claude" / "claude_desktop_config.json", claude_entry)
    merge_codex_toml(home / ".codex" / "config.toml", target_url)

    return [
        f"Antigravity (Streamable HTTP): {home / '.gemini' / 'config' / 'mcp_config.json'}",
        f"Claude Desktop (Zero-File Bridge): {appdata / 'Claude' / 'claude_desktop_config.json'}",
        f"Codex CLI (Streamable HTTP): {home / '.codex' / 'config.toml'}",
        f"ChatGPT / Remote MCP Direct URL: {target_url}/mcp?client=chatgpt",
    ]


if __name__ == "__main__":
    arg_url = sys.argv[1] if len(sys.argv) > 1 else ""
    results = setup_all(arg_url)
    print("Configured Colab Studio OS MCP for:")
    for line in results:
        print(" -", line)
