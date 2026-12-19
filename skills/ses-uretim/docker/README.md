# `ses-uretim` Docker & Çevrimdışı Model Kurulumu (TR / EN)

Model ağırlıkları ve üçüncü taraf çıkarım kodu bu depoda dağıtılmaz. Aşağıdaki Apache-2.0 lisanslı kaynakları kendi ortamınıza indirip doğrulayarak kurun.

## Sabitlenmiş kaynak sürümleri
- **FreyaTTS:** commit `146d36c1cb66` (Apache-2.0) — `kod/freyatts`
- **freya-tts-small ağırlıkları:** revision `fd42f4f23a4f` (Apache-2.0) — `$SES_DATA_DIR/model/`
- **VoxCPM2 AudioVAE:** revision `7936080b4116` (Apache-2.0) — `kod/audiovae`

## İmaj derleme (örnek)
1. `./tekerlek/` dizinine doğruladığınız `torch` CPU wheel dosyasını (Python 3.12, Linux x86_64) koyun.
2. `./kod/` dizinine `freyatts` ve `voxcpm` içinden yalnız `audiovae` modülünü kopyalayın.
3. Derleyin:
   ```bash
   docker build -t ses-uretim:1 skills/ses-uretim/docker
   ```
4. Yerel QA döngüsü için ayrı bir Python sanal ortamına `faster-whisper` ve `numpy` kurun, `faster-whisper-medium` modelini `$SES_DATA_DIR/modeller/faster-whisper-medium` altına indirin.
5. `denetle.py` ve `seslendir.sh` çalışma anında `HF_HUB_OFFLINE=1` ve `--network none` ile çalışır; internete çıkmaz.

---

## English summary
Model weights and upstream inference code are NOT bundled here. Download the pinned Apache-2.0 revisions above (`FreyaTTS` `146d36c1cb66`, `freya-tts-small` `fd42f4f23a4f`, `VoxCPM2 AudioVAE` `7936080b4116`), place the CPU PyTorch wheel in `./tekerlek/` and modules in `./kod/`, build `docker build -t ses-uretim:1 skills/ses-uretim/docker`, and download `faster-whisper-medium` locally for offline QA.
