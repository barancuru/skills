#!/usr/bin/env bash
# Sabit sürümleri indirir, SHA-256 ile doğrular ve ses-uretim imajını kurar. Yaklaşık 2,9 GB indirir (Linux x86_64).
# Downloads pinned files, verifies SHA-256 and builds the image. Re-running skips files that already match.
set -euo pipefail

SES_DATA_DIR="${SES_DATA_DIR:-$HOME/.local/share/ses}"
SES_IMAGE="${SES_IMAGE:-ses-uretim:1}"
BURASI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMAJ="$SES_DATA_DIR/imaj"

FREYA=https://raw.githubusercontent.com/freyavoiceai/FreyaTTS/146d36c1cb6660646be57d31339db4eed9315de3
HF=https://huggingface.co
FREYA_HF=$HF/freyavoice/freya-tts-small/resolve/fd42f4f23a4f477f24138eb487ff0226b9e56913
VOX_HF=$HF/openbmb/VoxCPM2/resolve/7936080b41163874f38610f46f438e2c0757f9fd
WHISPER_HF=$HF/Systran/faster-whisper-medium/resolve/08e178d48790749d25932bbc082711ddcfdfbc4f
VOX_WHL=https://files.pythonhosted.org/packages/f5/50/76e912427684f7e71d443d9542802ad33df8764ef3bba954b96feeab41ba/voxcpm-2.0.3-py3-none-any.whl
TORCH=torch-2.16.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl

for arac in curl sha256sum python3 docker; do
  command -v "$arac" >/dev/null || { echo "gerekli araç yok: $arac" >&2; exit 1; }
done

indir() {  # <url> <sha256> <hedef>
  if [[ -f "$3" ]] && sha256sum --status -c <<<"$2  $3"; then echo "var    $3"; return; fi
  mkdir -p "$(dirname "$3")"
  curl -fL --retry 3 --progress-bar -o "$3.indiriliyor" "$1"
  sha256sum --status -c <<<"$2  $3.indiriliyor" || { echo "SHA-256 uyuşmuyor, kurulmadı: $1" >&2; exit 1; }
  mv -- "$3.indiriliyor" "$3"
  echo "indi   $3"
}

indir "$FREYA/freyatts/__init__.py"     acb2b9ee509c3d4010751fd329f7926b584b8bdaa4060cd2f3c80a07bb95f824 "$IMAJ/kod/freyatts/__init__.py"
indir "$FREYA/freyatts/char_vocab.json" f69a8f2abea4ec09535b92b1109d7dce743472b89e7cc6ab218cd3906781340c "$IMAJ/kod/freyatts/char_vocab.json"
indir "$FREYA/freyatts/model.py"        f4bec78eaa413381e984f6f661333dd89480296fdc6b5d8e995451b1f1080cd8 "$IMAJ/kod/freyatts/model.py"
indir "$FREYA/freyatts/pipeline.py"     bade3e25366321121826a7d19cc4ef352d0534e2255ebec721dfab118edb31b8 "$IMAJ/kod/freyatts/pipeline.py"
indir "$VOX_WHL" 24da58a30d094a9e9a7ead450ae9cffda0d31eaeba620b61ad99179dd87e486b "$SES_DATA_DIR/indirilen/voxcpm-2.0.3-py3-none-any.whl"
indir "https://download.pytorch.org/whl/cpu/${TORCH/+/%2B}" 3fbb45061f100b1ecc181ae0f4cae84f485569b51b59d069dff1127e2afb199e "$IMAJ/tekerlek/$TORCH"
indir "$FREYA_HF/config.json"       898c9a951a20f960e0936d4e222c2a4044d383f5691efa1a614d812812956a67 "$SES_DATA_DIR/model/config.json"
indir "$FREYA_HF/model.safetensors" 9e5828ce9eb6aaf197adc5cb098e2e80e8ff301d238add631418c5557fa08b22 "$SES_DATA_DIR/model/model.safetensors"
indir "$VOX_HF/audiovae.pth"        94b5d51e107e0507d4acc976cfdadb64edd6fd06d1f751dadbf2fd1594274bf1 "$SES_DATA_DIR/model/audiovae.pth"
W="$SES_DATA_DIR/modeller/faster-whisper-medium"
indir "$WHISPER_HF/config.json"    3622a2ddc41ec0e0fd4e68c13c6830f03b90c38d89aaad184de02c8c642cf807 "$W/config.json"
indir "$WHISPER_HF/tokenizer.json" fb7b63191e9bb045082c79fd742a3106a12c99513ab30df4a0d47fa6cb6fd0ab "$W/tokenizer.json"
indir "$WHISPER_HF/vocabulary.txt" 34ce3fe1c5041027b3f8d42912270993f986dbc4bb34cf27f951e34a1e453913 "$W/vocabulary.txt"
indir "$WHISPER_HF/model.bin"      9b45e1009dcc4ab601eff815b61d80e60ce3fd8c74c1a14f4a282258286b51ae "$W/model.bin"

# voxcpm paketinden yalnız audiovae modülü alınır; paketin geri kalanı ve bağımlılıkları kurulmaz.
python3 -I - "$SES_DATA_DIR/indirilen/voxcpm-2.0.3-py3-none-any.whl" "$IMAJ/kod/sesvae" <<'PY'
import os, sys, zipfile
os.makedirs(sys.argv[2], exist_ok=True)
with zipfile.ZipFile(sys.argv[1]) as z:
    for ad in ("__init__.py", "audio_vae.py", "audio_vae_v2.py"):
        with open(os.path.join(sys.argv[2], ad), "wb") as f:
            # torch 2.16'da torch.jit.script yok; bu süsleyici yalnız hızlandırma içindir
            f.write(z.read("voxcpm/modules/audiovae/" + ad).replace(b"@torch.jit.script\n", b""))
PY
cp -- "$BURASI/vae.py" "$IMAJ/kod/freyatts/vae.py"
cp -- "$BURASI/Dockerfile" "$IMAJ/Dockerfile"
docker build -t "$SES_IMAGE" "$IMAJ"
echo "Hazır: $SES_IMAGE"
