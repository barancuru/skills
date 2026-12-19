---
name: uc-boyut
description: Blender ile arka planda 3B (3D) sahne, model ve animasyon üretir (bpy, Cycles CPU). 3B nesne, kabartma harita, dönen jenerik ya da STL/GLB dosyası gerektiğinde kullan.
---
# 3B üretimi

Headless Blender (`bpy`) ile CPU üzerinde **Cycles** tabanlı 3B sahne, model ve kare dizisi üretimi.

## Ortam değişkenleri
- `BLENDER_BIN`: Blender çalıştırılabilir dosya yolu (varsayılan: `PATH`'teki `blender`, yoksa `~/.local/share/blender/blender`)
- `BLENDER_THREADS`: render iş parçacığı sayısı (varsayılan: `0` = otomatik tüm çekirdekler)

## Adımlar
1. Sahneyi bir `bpy` betiği olarak yaz (örnek yapı: `~/.local/share/video/<proje>/ortak/intro3b.py`).
2. **Tek kare ölç:** `skills/uc-boyut/scripts/blender.sh <betik.py> <argümanlar>`; çıktıyı açıp kadraj, ışık ve taşmayı görsel olarak kontrol et.
3. Kare süresi × toplam kare sayısını hesapla. 15 dakikayı aşıyorsa önce örnek sayısını ve çözünürlüğü düşür (720p kareler 1080p videoda kabul edilir).
4. Tam diziyi arka planda üret. Bitti ölçütü: beklenen kare sayısı diskte ve baş, orta, son kare gözle kontrol edildi.

## Ayarlar ve güvenlik
- Örnek referans: 960x540 çözünürlük, 12 örnek (CPU hızı donanıma göre değişir).
- `cycles.samples` 16–32 + `use_denoising`, `max_bounces` 3, `use_persistent_data` açık.
- `view_transform = "Standard"`: marka renkleri olduğu gibi çıkar (varsayılan AgX renkleri soldurur).
- Metin 2B katmanda (`video-uretim`) basılır; 3B yalnız nesne ve ortam üretir.
- Güvenilmeyen harici `.blend` dosyalarını açma: içinde Python betiği çalışabilir. Dış varlıklar için GLB, OBJ ya da STL kullan, kaynağını ve lisansını kaydet.
