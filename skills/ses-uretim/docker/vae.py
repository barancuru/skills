"""FreyaTTS freyatts/vae.py yerine geçen ağsız yükleyici (Apache-2.0 özgün dosyadan uyarlandı).

Özgün dosya ağırlığı çalışma anında Hugging Face'ten indirir ve voxcpm paketinin tamamını ister.
"""
import torch
from sesvae import AudioVAEConfigV2, AudioVAEV2


def load_audio_vae(device="cpu", token=None):
    vae = AudioVAEV2(AudioVAEConfigV2())
    agirlik = torch.load("/model/audiovae.pth", map_location="cpu", weights_only=True)
    eksik, _ = vae.load_state_dict(agirlik.get("state_dict", agirlik), strict=False)
    if eksik:
        raise RuntimeError(f"VAE ağırlığı eksik: {eksik[:5]}")
    return vae.to(device).float().eval().requires_grad_(False)
