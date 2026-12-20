# ⊞ Colab Studio OS

![Colab Studio OS Banner](assets/banner.png)

**A lightweight, Windows 11-style AI & 3D Studio (PWA) for Google Colab GPUs** — built specifically for **low-end PCs, laptops, and phones** with **AI Image Studio**, **Wan 2.2 Video (12 GB Compressed Mode)**, **Easy Local AI (Ollama)**, **Blender GPU**, **Zero-VRAM Neural Voiceover Studio**, **Visual Model & Storage Manager**, and **1-Click MCP** for **Antigravity, Claude Desktop, and Codex CLI**.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vincergames2011-hue/colab-studio-os/blob/main/colab_desktop_standalone.ipynb)
[![Get Pro ($10 Lifetime)](https://img.shields.io/badge/Upgrade%20to%20Pro-%2410%20One--Time%20Lifetime-f59e0b?style=flat&logo=lightning)](https://payhip.com/b/xJqfU)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Low-End PC Ready](https://img.shields.io/badge/Low--End%20PC-Auto%20Lite%20Mode-2563eb)
![12GB RAM Safe](https://img.shields.io/badge/Colab%20T4-12GB%20Compressed-22c55e)

---

## Live Desktop Interface

![Colab Studio OS Desktop Preview](assets/desktop_preview.png)

## 🎥 Video Walkthroughs (1080p HD + Voiceover)

| Video Guide | Duration | Watch / Download |
| :--- | :---: | :--- |
| **▶ Full Setup Guide** (GitHub → Colab GPU → Fullscreen → 1-Click MCP) | `1m 38s` | [Watch / Download MP4](https://github.com/vincergames2011-hue/colab-studio-os/blob/main/assets/Colab_Studio_OS_Full_Setup_Guide.mp4) · [Direct Raw MP4](https://github.com/vincergames2011-hue/colab-studio-os/raw/main/assets/Colab_Studio_OS_Full_Setup_Guide.mp4) |
| **⭐ How to Upgrade to Pro ($10 One-Time Lifetime)** | `1m 26s` | [Watch / Download MP4](https://github.com/vincergames2011-hue/colab-studio-os/blob/main/assets/Colab_Studio_OS_How_To_Upgrade_To_Pro.mp4) · [Direct Raw MP4](https://github.com/vincergames2011-hue/colab-studio-os/raw/main/assets/Colab_Studio_OS_How_To_Upgrade_To_Pro.mp4) |

## Why Colab Studio OS?

Google Colab gives you cloud GPUs (T4, L4, A100), but using it normally requires coding, messy terminals, and crashing Gradio tabs. **Colab Studio OS** turns your Colab GPU into a clean, familiar Windows 11 desktop that boots in **~4 seconds**, includes a **1-Click Fullscreen New-Tab launcher**, and runs smoothly even on weak laptops or phones.

## Key Features

- **⚡ Instant Boot + 1-Click Fullscreen New Tab** — UI launches immediately inside Colab with a blue **Open Fullscreen (New Tab)** button + taskbar `⛶` toggle while Blender, Wan 2.2, and Claude CLI install silently in the background.
- **🎨 Fast AI Image Studio + 1-Click "Send to Video AI"** — Generate sharp images in ~15–25s on a Free T4 (`SDXL-Turbo` & `SD 1.5`, plus `FLUX.1 8-bit` in Pro) with `1:1 / 16:9 / 9:16` aspect ratios and seed control, then click **🎬 Send to Video AI Reference** to animate instantly.
- **🎬 Unified Video AI Studio (Wan 2.2 + Pro Seedance Alt: LTX-Video)** — One clean icon with an engine switcher between **Wan 2.2** (12GB Compressed Mode, `16:9 / 9:16 / 1:1`, seeds, Control Video, Reference Image & Queue) and **Lightricks LTX-Video** (free open-weight Seedance-class cinematic engine — Pro only!).
- **🤖 Dedicated Local AI Studio (16 Models: 3B up to 70B — Live GPU/RAM Verification)** — 9 Free T4/L4 models (`Qwen 2.5 3B/14B`, `Llama 3.2/3.1`, `Gemma 3 4B/27B`, `DeepSeek-R1 7B/14B`, `Qwen 2.5 Coder 7B`) plus 7 Pro-only strongest models (`Gemma 3 12B`, `Qwen 3 30B MoE`, `Qwen 3 / 2.5 / DeepSeek-R1 32B`, `Llama 3.3 70B`, `DeepSeek-R1 70B`) with automatic hardware checks + **✨ 1-Click Prompt Enhancer**.
- **📊 Accurate Colab Plan Preview + Live Upgrade / Downgrade GPU Advisor** — Detects Colab Pro/Pro+/Free (including 200GB+ disk Pro T4 runtimes + 1-click plan switch) and monitors real-time VRAM/workloads to tell you when to **Downgrade** (save Compute Units) or **Upgrade** (prevent OOM).
- **🔊 Zero-VRAM Neural Voiceover Studio** — Turn silent Wan 2.2 / LTX-Video clips into voiced MP4s right inside Gallery (~3s using free neural voices in English, Arabic, Spanish, French, Japanese — or upload your own MP3/WAV track).
- **🧊 Blender GPU Studio + No-Code Text-to-3D + Interactive 3D Viewer** — Upload `.blend` files or describe a scene in plain English (Pro), with Cycles GPU rendering (`720p / 1080p / 4K` + Denoise) and automatic `.glb` export for interactive 3D rotation right inside Gallery.
- **💾 Visual Model & Storage Manager + Optional `HF_TOKEN`** — Inspect exact GB used by cached HuggingFace models, Ollama models, and renders with 1-click delete + optional `HF_TOKEN` for 3–5× faster downloads.
- **🔌 1-Click MCP Connector (Antigravity, Claude, ChatGPT & Codex)** — Full `2025-03-26` Streamable HTTP + zero-file `.bat` installer + optional permanent Cloudflare Tunnel token so AI agents can control Colab GPU, Files, Blender, Image Studio, Prompt Enhancer, and Wan 2.2 directly.

---

## Quick Start

### Option 1: Google Colab (Zero Setup — 1 Click)
1. Click the **Open in Colab** badge at the top (no manual upload needed!).
2. Choose a GPU runtime (**Runtime -> Change runtime type -> T4 / L4 / A100** — turn **High-RAM** ON if you have Colab Pro).
3. Press **`Ctrl + F9`** — click the blue **Open Fullscreen (New Tab)** button or use the embedded Windows 11 Desktop right below.

### Option 2: Windows One-Click Desktop Icon + MCP Setup
1. Download or clone this repository.
2. Double-click **`install.bat`** — creates **`Colab Studio OS`** and **`Setup Colab MCP`** icons on your Desktop and wires MCP configs for **Antigravity**, **Claude Desktop**, and **Codex CLI**.
3. Double-click **`Colab Studio OS`** on your Desktop to launch directly in Chrome.

---

## Free Edition vs. Pro ($10 One-Time Lifetime)

> **[Upgrade to Pro ($10 One-Time)](https://payhip.com/b/xJqfU)** — single **$10 one-time payment** (PayPal / Visa / Mastercard), lifetime access on up to 2 devices, and **never pay again** (no subscriptions). Paste your key directly inside Settings or the Lock Screen to unlock everything immediately — no separate download needed!

| Feature | Free Edition | Pro Edition ($10 One-Time) |
| :--- | :---: | :---: |
| Weekly Interface Usage | **5 hours / week** | **Unlimited Forever** |
| All MCPs (Antigravity, Codex, etc.) | **5 hours / week** | **Unlimited Forever** |
| Claude MCP | **3 hours / week** | **Unlimited Forever** |
| Video AI Studio (Wan 2.2 + Seedance Alt) | **5 videos / week** (Wan 2.2 Draft & High) | **Unlimited + Max Cinema 720p + Seedance Alt (LTX-Video)** |
| AI Image Studio | **15 images / week** (512/768px) | **Unlimited + 1024px & FLUX.1 8-bit** |
| Visual Render & Video Gallery | **3 videos / week** | **Unlimited + Drive Sync** |
| Dedicated Local AI Studio (Ollama GPU & Custom URL) | ✅ 9 Models (T4 & L4) | ✅ + 7 Strongest Models (Top T4, Top L4, All A100/H100) + Custom |
| Prompt Enhancer, Voiceover & Storage Manager | ✅ Included | ✅ Included |
| Blender GPU Render | ✅ Classic Upload & Render | ✅ + 4K, Denoise, No-Code Text-to-3D & 3D `.glb` Viewer |
| Bottom-Right Quick Settings (Auto-Drive Sync, 4 Themes, Keep Alive, Pro Auto-Restore) | 🔒 Visible Teaser | ✅ Unlocked |

---

## Files Included

| File | Description |
| :--- | :--- |
| `colab_desktop_standalone.ipynb` | Self-contained 1-file Google Colab launcher |
| `launcher.py` | Chrome-first Windows Desktop launcher |
| `setup_mcp.py` & `mcp_bridge.py` | 1-click MCP setup & zero-dependency stdio bridge for Antigravity, Claude & Codex |
| `install.bat` | One-click Windows Desktop icon & MCP installer |
| `LICENSE` | Free & Pro End-User License |
