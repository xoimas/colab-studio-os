"""
99% Automatic One-Click Launcher for Colab Win11 Desktop.
- Uses Google Chrome automatically (uses the Google account already signed into Chrome).
- If Chrome isn't installed, falls back to the default browser (sign in to Google).
- If your Colab Desktop session is still live -> opens the app INSTANTLY (0 clicks).
- If you saved your Colab Drive notebook URL once -> opens THAT exact GPU notebook directly in Chrome (just press Ctrl+F9!).
- First time only -> opens Colab + selects colab_desktop_standalone.ipynb and auto-saves your notebook URL when copied.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time
import tkinter as tk
import urllib.request
import webbrowser
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
CFG_FILE = APP_DIR / "launcher_config.json"
NB_FILE = APP_DIR / "colab_desktop_standalone.ipynb"
DEFAULT_COLAB_URL = "https://colab.research.google.com/github/vincergames2011-hue/colab-studio-os/blob/main/colab_desktop_standalone.ipynb"
TUNNEL_RE = re.compile(r"https://[a-zA-Z0-9-]+\.trycloudflare\.com")
COLAB_NB_RE = re.compile(r"https://colab\.research\.google\.com/(?:drive|github)/[^\s]+")


def find_chrome() -> str | None:
    for path in (
        shutil.which("chrome"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
    ):
        if path and os.path.exists(path):
            return path
    return None


def open_browser(url: str, app_mode: bool = False):
    chrome = find_chrome()
    if chrome:
        subprocess.Popen([chrome, f"--app={url}"] if app_mode else [chrome, url])
        return
    if app_mode:
        edge = shutil.which("msedge") or r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        if edge and os.path.exists(edge):
            subprocess.Popen([edge, f"--app={url}"])
            return
    webbrowser.open(url)


def is_url_alive(url: str) -> bool:
    if not url.startswith("http"):
        return False
    try:
        with urllib.request.urlopen(f"{url.rstrip('/')}/api/system", timeout=2) as r:
            return r.status == 200
    except Exception:
        return False


def start_local_server() -> bool:
    if is_url_alive("http://127.0.0.1:8000"):
        return True
    subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "server:app", "--host", "127.0.0.1", "--port", "8000"],
        cwd=str(APP_DIR),
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    for _ in range(25):
        time.sleep(0.2)
        if is_url_alive("http://127.0.0.1:8000"):
            return True
    return False


def load_cfg() -> dict:
    if CFG_FILE.exists():
        try:
            return json.loads(CFG_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"colab_url": "", "notebook_url": ""}


def save_cfg(cfg: dict):
    CFG_FILE.write_text(json.dumps(cfg, indent=2), encoding="utf-8")


def main():
    cfg = load_cfg()

    # 1. If last live app session is still running -> open immediately (0 clicks!)
    if is_url_alive(cfg.get("colab_url", "")):
        open_browser(cfg["colab_url"], app_mode=True)
        return

    # 2. Show the clean launcher window (with both saved Colab and Show Notebook File options)
    saved_nb = cfg.get("notebook_url", "").strip()
    chrome_found = bool(find_chrome())
    root = tk.Tk()
    root.title("Colab Studio OS — One-Click Launcher")
    root.geometry("420x325")
    root.resizable(False, False)
    root.configure(bg="#0f172a")

    tk.Label(root, text="⊞ Colab Studio OS", font=("Segoe UI", 15, "bold"), bg="#0f172a", fg="#f8fafc").pack(pady=(14, 2))
    acct = "Using your signed-in Chrome account" if chrome_found else "Chrome not found — sign in to Google in browser"
    status_var = tk.StringVar(value=f"{acct}. Click below to open Colab GPU & press Ctrl+F9!")
    tk.Label(root, textvariable=status_var, font=("Segoe UI", 9), bg="#0f172a", fg="#94a3b8", wraplength=380).pack(pady=(0, 12))

    nb_var = tk.StringVar(value=saved_nb or DEFAULT_COLAB_URL)

    def open_first_time():
        saved = cfg.get("notebook_url", "").strip()
        target = saved if saved.startswith("https://colab.research.google.com/") else DEFAULT_COLAB_URL
        open_browser(target, app_mode=False)
        status_var.set("Press Ctrl+F9 in Colab! Copy your tunnel URL to connect automatically.")
        watch_clipboard()

    def watch_clipboard():
        try:
            clip = root.clipboard_get().strip()
            nb_match = COLAB_NB_RE.search(clip)
            if nb_match:
                cfg["notebook_url"] = nb_match.group(0)
                save_cfg(cfg)
                nb_var.set(cfg["notebook_url"])
                status_var.set("Saved! Next time you click the Desktop icon, it opens straight into your notebook!")
                return
            t_match = TUNNEL_RE.search(clip)
            if t_match:
                cfg["colab_url"] = t_match.group(0)
                save_cfg(cfg)
                open_browser(cfg["colab_url"], app_mode=True)
                root.destroy()
                return
        except Exception:
            pass
        root.after(1000, watch_clipboard)

    tk.Button(
        root, text="▶ Launch Colab Studio OS (1-Click Chrome)", command=open_first_time,
        bg="#2563eb", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2", pady=9
    ).pack(fill="x", padx=24)

    tk.Label(root, text="Or paste your saved Colab URL once:", font=("Segoe UI", 8), bg="#0f172a", fg="#94a3b8").pack(pady=(12, 3))
    row = tk.Frame(root, bg="#0f172a")
    row.pack(fill="x", padx=24)
    tk.Entry(row, textvariable=nb_var, font=("Consolas", 9), bg="#020617", fg="#f8fafc", insertbackground="#f8fafc", relief="flat").pack(side="left", fill="x", expand=True, ipady=5)

    def save_and_open():
        raw = nb_var.get().strip()
        t_match = TUNNEL_RE.search(raw)
        if t_match:
            cfg["colab_url"] = t_match.group(0)
            save_cfg(cfg)
            import setup_mcp
            setup_mcp.setup_all(cfg["colab_url"])
            open_browser(cfg["colab_url"], app_mode=True)
            root.destroy()
            return
        nb_match = COLAB_NB_RE.search(raw)
        if nb_match:
            cfg["notebook_url"] = nb_match.group(0)
            save_cfg(cfg)
            open_browser(cfg["notebook_url"], app_mode=False)
            root.destroy()

    tk.Button(row, text="Save", command=save_and_open, bg="#1e293b", fg="white", relief="flat", padx=10, pady=4).pack(side="left", padx=(6, 0))

    def run_mcp_setup():
        raw = nb_var.get().strip()
        t_match = TUNNEL_RE.search(raw)
        if t_match:
            cfg["colab_url"] = t_match.group(0)
            save_cfg(cfg)
        import setup_mcp
        setup_mcp.setup_all(cfg.get("colab_url", ""))
        status_var.set("✓ MCP configured for Claude, Antigravity & Codex!")

    tk.Button(
        root, text="🔌 1-Click MCP Setup (Claude + Antigravity + Codex)", command=run_mcp_setup,
        bg="#1e293b", fg="#93c5fd", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", pady=6
    ).pack(fill="x", padx=24, pady=(10, 0))

    if (APP_DIR / "server.py").exists():
        def open_local():
            if start_local_server():
                open_browser("http://127.0.0.1:8000", app_mode=True)
                root.destroy()

        tk.Button(
            root, text="Open Local Dev Preview (No GPU)", command=open_local,
            bg="#0f172a", fg="#94a3b8", font=("Segoe UI", 9, "underline"), relief="flat", cursor="hand2", pady=8
        ).pack()
    elif NB_FILE.exists():
        def reveal_nb():
            subprocess.Popen(["explorer", "/select,", str(NB_FILE)])

        tk.Button(
            root, text="Show Standalone .ipynb File (Manual Upload)", command=reveal_nb,
            bg="#0f172a", fg="#94a3b8", font=("Segoe UI", 9, "underline"), relief="flat", cursor="hand2", pady=8
        ).pack()

    root.mainloop()


if __name__ == "__main__":
    main()
