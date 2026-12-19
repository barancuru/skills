---
name: video-uretim
description: Senaryodan sesli, altyazılı MP4 üretir (deterministik HTML canvas + Playwright + ffmpeg, yerel). Video, animasyonlu harita, açıklayıcı video ya da jenerik gerektiğinde kullan.
---
# Video üretimi

Görüntü `ciz(t)` fonksiyonudur: her kare yalnız zamana bağlıdır, aynı girdi aynı videoyu verir. Süreyi **gerçek ses** belirler, senaryodaki hedef süre değil.

## Ortam değişkenleri
- `PLAYWRIGHT_PATH`: Playwright modülünün kurulu olduğu özel dizin (isteğe bağlı; boşsa standart `import('playwright')`)
- `CHROMIUM_PATH`: özel Chromium / `chrome-headless-shell` ikili yolu (isteğe bağlı; boşsa Playwright varsayılanı)
- `VIDEO_WORKERS`: paralel kare işçisi sayısı (varsayılan: `4`)

## Adımlar
1. **Senaryo → `bolum.json`:** her sahne için `id` ve replikler (`ses-uretim` becerisi). Bitti: sahne listesindeki her satır ya bir sahnede ya da "klip bekliyor" listesinde.
2. **Ses:** `ses-uretim` becerisindeki `denetle.py <bölüm>` → `zaman.json`; bitince kulak denetimi.
3. **Sahneler:** `sahne.html`, `window.HAZIR` (yüklenecekler) ve `window.ciz(t)` tanımlar; süreler `window.ZAMAN`'dan okunur, elle yazılmaz.
4. **Kare denetimi:** `node skills/video-uretim/scripts/uret.mjs <bölüm> --kare=1.5,4,9`; `kare/*.jpg` dosyalarını incele. Bitti: her sahnenin başı, ortası ve sonu görüldü; yazı taşmıyor, üst üste binmiyor, Türkçe harfler doğru.
5. **Üretim:** önce `--taslak` (540p), sonra tam (1080p24). `ffprobe` ile süre, çözünürlük ve ses akışını doğrula.
6. Videoyu yayınlamadan önce insan gözüyle onayla.

## Klip yuvası
Sunuculu, drone ya da gerçek çekim sahneler yerel tuvalde üretilemez. `klip/NN.mp4` konursa `NN` numaralı sahnenin görüntüsünün yerine geçer; ses ve süre değişmez. Klibin üzerine yazı gerekiyorsa sahne kodunda değil kurgu aşamasında ekle: klip sahneyi tümüyle örter.

## Kurallar
- `Date.now`, `Math.random`, CSS animasyonu ve `requestAnimationFrame` kullanma; kareler birden çok işçide sırasız çekilir.
- Her görsel, ses ve verinin kaynağı ile lisansı bölüm klasöründeki `KAYNAKLAR.md` dosyasına yazılır.
- Üretilen videoları git deposuna koyma (`~/.local/share/video/<proje>/` gibi ayrı bir dizin kullan).
