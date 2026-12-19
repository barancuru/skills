---
name: video-uretim
description: Builds narrated, subtitled MP4 videos locally from a script using a deterministic HTML canvas function, Playwright, and ffmpeg. Use for explainer videos, animated maps, title cards, or motion graphics.
---
# Deterministic Video Production (`video-uretim`)

Every frame comes from a pure `ciz(t)` function: frame output depends only on time `t`, so identical inputs produce identical videos. **Actual measured voiceover length** drives duration—never estimated script timing.

## Environment variables
- `PLAYWRIGHT_PATH`: optional directory where `playwright` is installed (defaults to standard `import('playwright')`)
- `CHROMIUM_PATH`: optional custom Chromium / `chrome-headless-shell` binary path
- `VIDEO_WORKERS`: number of parallel frame workers (default: `4`)

## Workflow
1. **Script → `bolum.json`:** map every scene to an `id` and lines (using `ses-uretim`). Done when every planned row is either in a scene or marked "awaiting clip".
2. **Audio:** run `denetle.py <dir>` from `ses-uretim` to generate `zaman.json`, then verify by ear.
3. **Scenes:** `sahne.html` exposes `window.HAZIR` (asset promise) and `window.ciz(t)`; read timings from `window.ZAMAN`, never hard-code them.
4. **Frame inspection:** run `node skills/video-uretim/scripts/uret.mjs <dir> --kare=1.5,4,9` and inspect `kare/*.jpg`. Done when start, midpoint, and end frames of each scene have clean layout, no clipping/overlap, and proper glyphs.
5. **Render:** run `--taslak` (540p) first, then full 1080p24. Confirm duration, resolution, and audio track with `ffprobe`.
6. Review before publishing.

## External clip slots
Live-action or stock footage placed at `klip/NN.mp4` automatically replaces scene `NN` without altering voiceover or duration. Add overlays in post-edit rather than canvas, because the clip covers the full frame.

## Rules
- Never use `Date.now`, `Math.random`, CSS animations, or `requestAnimationFrame`: frames render out of order across parallel workers.
- Record source and license for every image, clip, font, and dataset in `<dir>/KAYNAKLAR.md`.
- Keep rendered videos outside git (e.g., `~/.local/share/video/<project>/`).

Renderer script lives in `../../skills/video-uretim/scripts/uret.mjs`.
