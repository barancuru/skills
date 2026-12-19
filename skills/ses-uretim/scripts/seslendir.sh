#!/usr/bin/env bash
# kullanım / usage: seslendir.sh <bölüm klasörü>
# Ağsız, salt okunur model; yalnız bölüm klasörüne yazar.
set -euo pipefail
bolum=$(realpath -e -- "${1:?bölüm klasörü gerekli}")
[[ -f "$bolum/bolum.json" ]] || { echo "bolum.json yok: $bolum" >&2; exit 1; }

SES_DATA_DIR="${SES_DATA_DIR:-$HOME/.local/share/ses}"
SES_IMAGE="${SES_IMAGE:-ses-uretim:1}"
SES_CPUS="${SES_CPUS:-4}"
SES_MEMORY="${SES_MEMORY:-7g}"
SES_THREADS="${SES_THREADS:-4}"
SCRIPT_DIR="$(dirname "$(realpath "$0")")"

mount_sesler=()
if [[ -d "$SES_DATA_DIR/sesler" ]]; then
  mount_sesler=(-v "$SES_DATA_DIR/sesler:/sesler:ro")
fi

exec docker run --rm --network none --cpus "$SES_CPUS" --memory "$SES_MEMORY" \
  --cap-drop ALL --security-opt no-new-privileges \
  -e "SES_THREADS=$SES_THREADS" \
  -v "$SES_DATA_DIR/model:/model:ro" \
  -v "$SCRIPT_DIR/seslendir.py:/seslendir.py:ro" \
  "${mount_sesler[@]}" \
  -v "$bolum:/is" \
  "$SES_IMAGE" python /seslendir.py /is
