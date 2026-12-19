---
name: ses-uretim
description: Yerel, ağsız Türkçe seslendirme (FreyaTTS-small), Whisper doğrulama döngüsü, altyazı zamanlaması (.srt) ve telifsiz jenerik ezgisi üretir. Metni sese çevirme, video anlatımı, ses dosyası ya da .srt gerektiğinde kullan.
---
# Ses üretimi

Yerel, ağsız ve ücretsiz Türkçe seslendirme hattı. Motor: `ses-uretim:1` Docker imajı (yayımlanmış imaj yok, yerelde kurulur), ağırlıklar `$SES_DATA_DIR/model/`. **İlk kurulum:** `bash skills/ses-uretim/docker/hazirla.sh` ([adımlar](docker/README.md)). Kaynak modeller Apache-2.0 lisanslıdır; ticari kullanım serbesttir.

## Ortam değişkenleri
- `SES_DATA_DIR`: veri ve model kök dizini (varsayılan: `~/.local/share/ses`)
- `SES_IMAGE`: Docker imaj adı (varsayılan: `ses-uretim:1`)
- `SES_CPUS`: kapsayıcı CPU sınırı (varsayılan: `4`)
- `SES_MEMORY`: kapsayıcı bellek sınırı (varsayılan: `7g`)
- `SES_THREADS`: PyTorch iş parçacığı sayısı (varsayılan: `4`)
- `SES_WHISPER_MODEL`: yerel faster-whisper model yolu (varsayılan: `$SES_DATA_DIR/modeller/faster-whisper-medium`)
- `SES_WHISPER_THREADS`: Whisper CPU iş parçacığı sayısı (varsayılan: `4`)

## Çalıştır
1. `<klasör>/bolum.json` yaz:
   `{"sahneler":[{"id":"01","replik":[{"metin":"...","okunus":"...","tohum":9}],"giris":0.15,"bosluk":0.4,"sure":5,"muzik":true}]}`
   Yalnız `id` ile `replik` ya da `sure` zorunludur.
2. `~/.local/share/ses/venv/bin/python skills/ses-uretim/scripts/denetle.py <klasör>`: seslendirir, yerel Whisper ile dinler, bozuk repliği farklı hız ve tohumla yeniden üretir (en çok 10 deneme). Uzun metinlerde arka planda çalıştır. Çıkış `1` = temizlenemeyen replik var; cümleyi yeniden yaz. Denetimsiz tek üretim için `scripts/seslendir.sh <klasör>`.
3. (İsteğe bağlı kulak/model denetimi) Whisper'ın kaçırdığı hece bozulmalarını yakalamak için bitmiş sesi kendin dinle ya da ses destekli bir değerlendirme modeline hedef metin + saniye aralığıyla incelet. Gizli metinleri dış servislere gönderme. Sorunlu repliği `ses/denetim.json` içinde `false` yapıp 2. adımı yinele.
4. Çıktı: `anlatim.wav`, `zaman.json` (gerçek süreler), `altyazi.srt`, `ses/*.wav` (önbellek: yalnız değişen replik yeniden üretilir).

Süre: CPU üzerinde 1 sn ses yaklaşık 4-6 sn hesap (4 çekirdek, denemeler hariç).

Bitti ölçütü: `denetle.py` `0` ile döndü, son ses dinlenip onaylandı. Son sözü insan kulağı söyler.

## Metin kuralları
- `metin` ekrana ve altyazıya gider, `okunus` modele. Ondalık sayı, kısaltma, birim ve yabancı adda `okunus` yaz: `1,4` → `"bir virgül dört"`. Tam sayıları ve `9.700` biçimini model kendisi açar.
- Her replik tek cümle, 4–11 kelime (11 kelimeden uzunu reddedilir; çok kısa cümleler takılabilir). `ara`: sonraki replikten önceki boşluk (sn).
- Sayıyı `okunus` içinde yazıyla ver. Üçten uzun özel ad listesini iki cümleye böl.
- `tohum` konuşmacıyı seçer: sayısal tohumlar (ör. `9`, `2`, `21`) farklı ses tınıları verir. String tohum adı `$SES_DATA_DIR/sesler/<ad>.npy` yön vektörü kullanır (deneyseldir; tını replikten repliğe kayabilir).
- Gerçek bir kişinin sesi izinsiz taklit edilmez.
