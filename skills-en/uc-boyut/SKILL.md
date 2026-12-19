---
name: uc-boyut
description: Headless Blender 3D rendering and animation workflow (bpy, Cycles CPU). Use for 3D objects, relief maps, rotating title sequences, or STL/GLB exports without a GUI or GPU.
---
# Headless 3D Rendering (`uc-boyut`)

Automated 3D scene generation, animation, and frame-sequence rendering with Blender (`bpy`) and **Cycles CPU**.

## Environment variables
- `BLENDER_BIN`: path to the Blender binary (default: `blender` on `PATH`, falling back to `~/.local/share/blender/blender`)
- `BLENDER_THREADS`: CPU render thread count (default: `0` = auto-detect)

## Workflow
1. Author the scene as a standalone `bpy` script (e.g., `~/.local/share/video/<project>/common/intro3b.py`).
2. **Render one test frame first:** `skills/uc-boyut/scripts/blender.sh <script.py> <args>`, then inspect framing, lighting, and bounds visually.
3. Estimate `single_frame_time × frame_count`. If it exceeds 15 minutes, lower sample count or resolution first (720p renders composite cleanly into 1080p video).
4. Run the full frame sequence in the background. Done when all expected frames exist on disk and start, mid, and end frames are visually verified.

## Defaults & security
- Start around `960x540` with `12` samples to benchmark CPU speed.
- Use `cycles.samples` 16–32 + `use_denoising`, `max_bounces = 3`, and `use_persistent_data = True`.
- Set `view_transform = "Standard"` when exact brand colors matter (default `AgX` desaturates saturated tones).
- Render crisp typography in the 2D compositor (`video-uretim`); keep 3D strictly for geometry and lighting.
- Never open untrusted `.blend` files: they can execute arbitrary Python. Prefer GLB, OBJ, or STL and log source/license.

Wrapper script lives in `../../skills/uc-boyut/scripts/blender.sh`.
