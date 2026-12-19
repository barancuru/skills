---
name: ses-uretim
description: Offline local Turkish text-to-speech (FreyaTTS-small) with a Whisper QA retry loop, SRT subtitle timing, and a procedural royalty-free intro track. Use when generating voiceovers, narration WAV files, or .srt subtitles locally.
---
# Local Turkish Voiceover (`ses-uretim`)

Offline, local, zero-API-cost Turkish narration pipeline. Runs inside the hardened `ses-uretim:1` Docker container (`--network none`) using weights stored in `$SES_DATA_DIR/model/`. Referenced upstream models are Apache-2.0 licensed. No prebuilt image is published. **First-time setup:** `bash skills/ses-uretim/docker/hazirla.sh` ([steps](../../skills/ses-uretim/docker/README.md)).

## Environment variables
- `SES_DATA_DIR`: base directory for models and optional speaker vectors (default: `~/.local/share/ses`)
- `SES_IMAGE`: Docker image tag (default: `ses-uretim:1`)
- `SES_CPUS`: container CPU limit (default: `4`)
- `SES_MEMORY`: container memory limit (default: `7g`)
- `SES_THREADS`: PyTorch thread count (default: `4`)
- `SES_WHISPER_MODEL`: local faster-whisper model path (default: `$SES_DATA_DIR/modeller/faster-whisper-medium`)
- `SES_WHISPER_THREADS`: Whisper CPU thread count (default: `4`)

## Workflow
1. Create `<dir>/bolum.json`:
   `{"sahneler":[{"id":"01","replik":[{"metin":"...","okunus":"...","tohum":9}],"giris":0.15,"bosluk":0.4,"sure":5,"muzik":true}]}`
   Only `id` plus either `replik` or `sure` is required.
2. Run `~/.local/share/ses/venv/bin/python skills/ses-uretim/scripts/denetle.py <dir>`: synthesizes audio in Docker, transcribes each line locally with Whisper, and retries flawed lines at alternate speaking rates/seeds (up to 10 attempts). Exit code `1` means at least one line could not pass QA—rewrite that sentence. For a single unverified pass, run `scripts/seslendir.sh <dir>`.
3. (Optional ear check) Listen to the final audio or ask a multimodal audio model (with timestamps and target text) to flag subtle syllable glitches Whisper might miss. Never send confidential text to external APIs. Flip any flagged clip to `false` in `ses/denetim.json` and re-run step 2.
4. Outputs: `anlatim.wav`, `zaman.json` (measured durations), `altyazi.srt`, and cached `ses/*.wav` clips (only changed lines regenerate).

Speed: roughly 4-6 s compute per 1 s of audio on 4 CPU cores, excluding retries.

Definition of done: `denetle.py` exits `0` and the final narration is reviewed by ear.

## Script rules
- `metin` goes to subtitles/screen; `okunus` goes to TTS. Provide `okunus` for decimals, abbreviations, units, and foreign names (e.g., `1,4` → `"bir virgül dört"`).
- Keep every line to one sentence of 4–11 words (lines over 11 words are rejected). Use `ara` for pause duration after a line.
- Spell numbers out in `okunus`. Split proper-noun lists longer than three items across two sentences.
- `tohum` selects speaker seed (numeric seeds produce distinct voices; string names load experimental `$SES_DATA_DIR/sesler/<name>.npy` direction vectors).
- Do not clone or imitate real people's voices without consent.

Scripts and Docker build recipe live in `../../skills/ses-uretim/`.
