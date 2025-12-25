# Gemini Blender MCP

Control Blender using Gemini AI via natural language.

This project creates a local MCP-style bridge that allows Gemini (via normal chat UI)
to directly control Blender using Python (bpy).

No cloud API.  
No rate limits.  
No Claude.  
Pure local control.

---

## ✨ Features

- Gemini → Blender live control
- Works with Blender 4.2 LTS
- No UI automation (pure bpy)
- Stable socket-based bridge
- One-click Windows EXE
- Perfect for scene setup, object rename, lighting, camera framing

---

## 🧠 How It Works

Gemini Chat
↓ (copy Python)
Clipboard Listener (EXE)
↓ (socket)
Blender Addon
↓
bpy (main thread)


---

## 📦 Installation

### 1. Blender Addon

1. Download this repo
2. Go to `blender_addon/`
3. ZIP the folder `gemini_mcp_addon`
4. Blender → Edit → Preferences → Add-ons → Install
5. Select `gemini_mcp_addon.zip`
6. Enable addon

In Blender:

Object → Start Gemini MCP Server


---

### 2. Clipboard Bridge (Python)

```bash
pip install pyperclip
python tools/clipboard_to_blender.py

OR use the EXE (Windows): dist/clipboard_to_blender.exe

Copy this into Gemini:

import bpy
bpy.ops.mesh.primitive_cube_add(location=(2,0,0))

Cube should appear instantly.

Gemini System Prompt (IMPORTANT):

You are controlling Blender via Python.
Return ONLY executable Blender Python code.
No explanation.
No markdown.
No comments.
Always start with: import bpy

Safety Notes:

Code is executed inside Blender

Only copy trusted Gemini output

Save your scene frequently


