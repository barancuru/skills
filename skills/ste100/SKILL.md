---
name: ste100
description: ASD-STE100 Simplified Technical English (sade teknik İngilizce) tarzında İngilizce arayüz metni, hata mesajı, yardım sayfası, sürüm notu ve prosedür yazımı veya düzenlemesi için kullan.
---
# Sade Teknik İngilizce (ASD-STE100 tarzı)

Ana dili İngilizce olmayan okurların ve makine çevirisinin tek anlam çıkaracağı İngilizce teknik metin üretir. Bu dosya temel STE yazım kurallarının **pratik özetidir**; resmi ASD-STE100 şartnamesi veya onaylı sözlük değildir (`asd-ste100.org` adresinde ücretsiz yayımlanır). Resmi STE uyumluluğu iddiasında bulunmayın.

## Sözcük seçimi
- Tek kavram = tek sözcük. Ürün için sabit terim listesi tutun ve her yerde aynı sözcüğü kullanın (ör. bir yerde `household`, başka yerde `family` demeyin).
- Basit ve yaygın sözcükler seçin: `utilize` → `use`, `initiate` → `start`, `facilitate` → `help`, `approximately` → `about`, `display` → `show`.
- Öbek fiillerden kaçının: `take out` → `remove`, `carry on` → `continue`, `look into` → `examine`.
- Sabit teknik adlar dışında `-ing` biçimlerinden kaçının: `Before installing the update` yerine `Before you install the update`.
- Ürün ve teknik adları değiştirmeyin (`AcmeApp`, `PostgreSQL`, `QR code`).

## Cümle yapısı
- Prosedür (talimat) cümlesi: en fazla **20 sözcük**. Açıklayıcı cümle: en fazla **25 sözcük**.
- Cümle başına tek talimat (aynı anda yapılan iki kısa eylem birlikte olabilir).
- Talimata emir kipinde fiille başlayın: `Select the asset.` `Enter your email address.`
- Koşulu talimattan önce yazın: `If the plan is overdue, select Postpone.`
- Etken çatı kullanın; edilgen yalnız öznenin bilinmediği veya önemsiz olduğu açıklayıcı cümlede kullanılabilir.
- Yalnız basit zamanlar kullanın (geniş, geçmiş, `will`); talimatlarda `would`, `should`, `might` kullanmayın.
- Kısa arayüz etiketleri dışında tam cümle ve tanımlık (`the`, `a`) kullanın.

## Paragraf ve yapı
- Paragraf başına tek konu, en fazla 6 cümle.
- Uyarıyı doğrudan komut ve gerekçeyle yazın: `Do not delete the backup. You cannot restore the data without it.`
- Prosedür adımlarını numaralı listede verin; her adımda tek eylem.

## Arayüz metinleri
- Düğme/menü: fiille başlayan kısa etiket (`Save plan`, `Postpone maintenance`).
- Hata mesajı: ne olduğunu ve kullanıcının ne yapabileceğini söyleyin: `The date is in the past. Enter a future date.`
- `{name}` veya `%s` gibi yer tutucuları değiştirmeyin ve cümle içinde dilbilgisine uygun konumda tutun.

## Bitirmeden önce kontrol
1. Her cümle sözcük sınırının içinde mi?
2. Her terim ürün terim listesiyle tutarlı mı?
3. Öbek fiil, gereksiz `-ing` veya talimatta edilgen çatı kaldı mı?
4. Her talimat fiille başlıyor ve koşul başta mı?
