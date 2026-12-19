---
name: gdpr-kvkk
description: GDPR ve Türkiye KVKK (6698 sayılı Kanun) uyum rehberi — hukuki sebep, açık rıza, ilgili kişi başvuruları, işleme envanteri (VERBİS/RoPA), DPIA, veri işleyenler, yurt dışı aktarım, ihlal kaydı ve denetim hazırlığı.
---
# GDPR ve KVKK gizlilik uyumu

Madde atıflarıyla pratik gizlilik ve uyum rehberi. `alirezarezvani/claude-skills` (MIT, commit `08cd8a9`) içindeki `gdpr-audit-prep` ve `gdpr-dsgvo-expert` başvuru belgelerinden uyarlanmıştır; özgün Python betikleri ve Almanya BDSG metinleri çıkarılmış, Türkiye KVKK bağlamı eklenmiştir.

**Hukuki görüş değildir.** Yorum gerektiren soruları hukukçuya işaretleyin; hiçbir sonucu kesin hukuki hüküm olarak sunmayın.

## Önce Türkiye: KVKK (6698 sayılı Kanun)
Ürün Türkiye'deki kullanıcılara hizmet veriyorsa birincil mevzuat **KVKK (6698 sayılı Kanun)** ve denetleyici kurum **KVK Kurumu**'dur; AB yerleşik kişilerin verileri işlendiğinde buna ek olarak **GDPR** uygulanır. KVKK, GDPR'a yakın olsa da birebir aynı değildir (ör. VERBİS kayıt yükümlülüğü, açık rıza şartları ve 2024'te güncellenen yurt dışı aktarım kuralları). Bir bulgu KVKK'ya dayanıyorsa hangi maddeye veya Kurum kararına dayandığını belirtin ve birincil kaynaktan (`mevzuat.gov.tr`, `kvkk.gov.tr`) doğrulayın. Madde numarası uydurmayın.

## Temel GDPR kuralları
- **Hukuki sebep (md. 6):** her amaç için tek ve net bir sebep — rıza, sözleşme, hukuki yükümlülük, yaşamsal menfaat, kamu görevi, meşru menfaat (yazılı denge testi gerekir). Rıza özgürce verilmiş, belirli, bilgilendirilmiş, geri alınabilir ve kayıtlı olmalıdır (md. 7).
- **Özel nitelikli veriler (md. 9):** sağlık, biyometrik, genetik, etnik köken, siyasi düşünce, din, sendika, cinsel yaşam/yönelim — md. 9(2) istisnası (çoğu durumda açık rıza) gerekir. Sağlık kaydı işleyen uygulamalar bu kapsama girer.
- **İlgili kişi hakları (md. 12–22):** erişim, düzeltme, silme, kısıtlama, taşınabilirlik, itiraz, otomatik kararlar. Yanıt süresi 1 aydır (md. 12(3); karmaşık dosyalarda 2 ay uzatılabilir). Silme işlemi yedeklere ve veri işleyenlere de ulaşmalıdır.
- **İşleme envanteri (md. 30)**, **veri işleyen sözleşmeleri (md. 28)**, **işleme güvenliği (md. 32)**.
- **DPIA (md. 35):** yüksek riskli işleme için — yöntem: `references/dpia_methodology.md`.
- **Veri ihlalleri (md. 33–34):** her ihlali kaydet (md. 33(5)); gerekiyorsa 72 saat içinde otoriteye, yüksek riskte ilgili kişilere bildir.
- **Yurt dışı aktarımlar (Bölüm V):** yeterlilik kararı, SCC veya istisna ve gerekiyorsa aktarım etki değerlendirmesi.

## Özellik veya kod tabanı incelemesi
1. Özelliğin dokunduğu kişisel verileri listele (alanlar, loglar, dosyalar, yedekler, analitik, LLM istemleri) ve nereye aktığını çıkar (veri işleyenler, ülkeler).
2. Her amaç için hukuki sebep, saklama süresi, erişim sınırı (kiracı/hesap yalıtımı) ve silme akışını doğrula.
3. Kodda şunları ara: log/hata mesajlarında kişisel veri, sonu olmayan saklama, yedekleri veya ekleri atlayan silme, erişim kontrolsüz dışa aktarım, zaman damgası/sürümü olmayan rıza kaydı.
4. DPIA gerekip gerekmediğine karar ver (`references/dpia_methodology.md`).
5. Bulguları ilgili madde (GDPR ve gerekiyorsa KVKK), somut dosya/satır ve en küçük düzeltmeyle raporla.

## Denetim hazırlığı — DPO'nun sorduğu 6 soru
1. Son güncelleme tarihiyle birlikte **md. 30 işleme envanterini** gösterin.
2. Bu faaliyet için hangi **md. 6 hukuki sebebi** kullanılıyor — denge testi veya rıza kayıtları nerede?
3. Her yüksek riskli faaliyet için **DPIA** nerede (md. 35(7) unsurları, DPO görüşü)?
4. Yakın tarihli bir **ilgili kişi başvurusunu** ve yanıt süresini gösterin.
5. En büyük yurt dışı aktarımlar için **aktarım mekanizmasını ve etki değerlendirmesini** gösterin.
6. **İhlal kaydını** gösterin — yalnız bildirilenler değil, tüm ihlaller.

Çıktıyı şu sırayla yaz: alınan karar · soru başına durum · hüküm (`hazır` / `eksikler var` / `hazır değil`) · sahip ve terminli ilk 3 aksiyon · hukukçu görüşü isteyen maddeler. Ayrıntılar: `references/gdpr_audit_playbook.md`, `references/gdpr_compliance_guide.md`.
