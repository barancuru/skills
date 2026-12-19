# `ses-uretim` kurulumu (TR / EN)

Model ağırlıkları ve üçüncü taraf kod bu depoda dağıtılmaz. `hazirla.sh` bunları sabit sürümden indirir, her dosyayı SHA-256 ile doğrular ve imajı kurar.

**Gerekenler:** Linux x86_64, Docker, `curl`, `python3`, yaklaşık 2,9 GB indirme ve Docker'a ayrılmış 7 GB bellek.

1. İmajı ve modelleri kurun (yeniden çalıştırmak güvenlidir, doğru dosyayı atlar):
   ```bash
   bash skills/ses-uretim/docker/hazirla.sh
   ```
2. Dinleyerek doğrulama için Whisper ortamını kurun:
   ```bash
   python3 -m venv ~/.local/share/ses/venv
   ~/.local/share/ses/venv/bin/pip install faster-whisper==1.2.1 numpy==2.5.5
   ```
3. Tek cümleyle sınayın. Son satır `temiz` ile başlamalı, çıkış kodu `0` olmalı:
   ```bash
   mkdir -p /tmp/ses-deneme
   echo '{"sahneler":[{"id":"01","replik":[{"metin":"Bu ses yerel bilgisayarda üretildi.","tohum":9}]}]}' > /tmp/ses-deneme/bolum.json
   ~/.local/share/ses/venv/bin/python skills/ses-uretim/scripts/denetle.py /tmp/ses-deneme
   ```

Yalnız 1. ve 2. adım ağa çıkar. Üretim `--network none` ile çalışır.

**Üst kaynaktan farklar:** `vae.py` ağsız yükleyiciyle değiştirilir. `voxcpm` paketinden yalnız `audiovae` modülü alınır ve torch 2.16'da bulunmayan `@torch.jit.script` süsleyicisi çıkarılır.

| Kaynak | Sürüm | Lisans |
|---|---|---|
| FreyaTTS | `146d36c1cb6660646be57d31339db4eed9315de3` | Apache-2.0 |
| freya-tts-small | `fd42f4f23a4f477f24138eb487ff0226b9e56913` | Apache-2.0 |
| VoxCPM2 AudioVAE ağırlığı | `7936080b41163874f38610f46f438e2c0757f9fd` | Apache-2.0 |
| voxcpm (yalnız `audiovae`) | 2.0.3 | Apache-2.0 |
| faster-whisper-medium | `08e178d48790749d25932bbc082711ddcfdfbc4f` | MIT |

---

## English

Model weights and third-party code are not distributed here. `hazirla.sh` downloads pinned revisions (about 2.9 GB, Linux x86_64), verifies every file with SHA-256 and builds the image. Run the three commands above in order: build, create the Whisper environment, test with one sentence. The last line must start with `temiz` (clean) and the exit code must be `0`. Only steps 1 and 2 use the network.

Differences from upstream: `vae.py` is replaced by an offline loader, only the `audiovae` module is taken from `voxcpm`, and the `@torch.jit.script` decorator, which torch 2.16 no longer has, is removed.
