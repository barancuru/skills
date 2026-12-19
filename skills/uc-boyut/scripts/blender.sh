#!/usr/bin/env bash
# kullanım / usage: blender.sh <betik.py> [argüman...]
# Arka planda, kullanıcı ayarı ve eklentisi olmadan; betik argümanları sys.argv'de "--" sonrasında.
set -euo pipefail
betik=$(realpath -e -- "${1:?betik gerekli}"); shift
BLENDER_BIN="${BLENDER_BIN:-$(command -v blender || echo "$HOME/.local/share/blender/blender")}"
BLENDER_THREADS="${BLENDER_THREADS:-0}"
exec "$BLENDER_BIN" -b --factory-startup --python-exit-code 1 -t "$BLENDER_THREADS" -P "$betik" -- "$@"
