---
name: iso27001
description: ISO/IEC 27001:2022 bilgi güvenliği yönetim sistemi (BGYS) rehberi — kapsam, risk değerlendirme/işleme, Ek-A kontrolleri ve Uygulanabilirlik Bildirgesi (SoA), olay müdahalesi, iç denetim ve belgelendirme hazırlığı.
---
# ISO/IEC 27001:2022 (BGYS)

Pratik bilgi güvenliği yönetim sistemi (BGYS) rehberi. `alirezarezvani/claude-skills` (MIT, commit `08cd8a9`) içindeki `iso27001-audit-prep`, `information-security-manager-iso27001` ve `isms-audit-expert` başvuru belgelerinden uyarlanmıştır; özgün Python betikleri çıkarılmıştır. Bazı referans örnekleri sağlık sektöründendir — ilgili ürüne uyarlayın.

Belgelendirme veya tam uyumluluk iddiasında bulunmayın; kanıtların neyi gösterdiğini ve nelerin eksik olduğunu yazın. Kontrol numaraları ISO 27001:2022 Ek-A'yı izler (`A.5` kurumsal, `A.6` insan, `A.7` fiziksel, `A.8` teknolojik). Standart metni teliflidir: uzun alıntı yapmayın, özetleyin.

## BGYS kurma veya gözden geçirme
1. **Kapsam ve bağlam (Madde 4–5):** kapsamdaki ürünler, lokasyonlar, ekipler, bulut servisleri, ilgili taraflar ve liderlik rolleri.
2. **Risk değerlendirme (6.1.2):** sahipleri ve sınıflandırmasıyla varlık envanteri → tehdit ve zafiyetler → olasılık × etki → işleme kararı. Yöntem ve şablonlar: `references/risk-assessment-guide.md`.
3. **Risk işleme ve SoA (6.1.3):** her yüksek/kritik riski en az bir Ek-A kontrolüne bağlayın; Uygulanabilirlik Bildirgesi (SoA) her kontrolün uygulanma veya hariç tutulma gerekçesini içerir.
4. **Kontroller:** uygulama rehberi için `references/iso27001-controls.md`.
5. **İşletim ve olay yönetimi (A.5.24–A.5.28, A.6.8):** önem dereceleri, müdahale aşamaları, olay sonrası inceleme: `references/incident-response.md`.
6. **Performans (Madde 9):** metrikler, iç denetim programı ve zorunlu girdileriyle yönetimin gözden geçirmesi.
7. **İyileştirme (Madde 10):** uygunsuzlukların ve düzeltici faaliyetlerin kapanana kadar takibi.

## Denetim hazırlığı — denetçinin sorduğu 6 soru
1. **Denetim kapsamı** nedir; 3 yıllık kayan program tüm maddeleri ve uygulanabilir kontrolleri kapsıyor mu? Denetçi bağımsız mı?
2. **Risk kaydı** en son ne zaman yenilendi; her yüksek risk bir kontrole ve imzalı artık risk kabulüne bağlı mı?
3. Son 4 çeyreğin **erişim gözden geçirmelerini** (A.5.15, A.8.2, A.8.3) ve ayrılan personel için yetki kapatma kanıtlarını gösterin.
4. **Tedarikçi envanterini** ve son değerlendirmeleri (A.5.19–A.5.21), veri işleme sözleşmeleri dahil gösterin.
5. Son olayların **olay müdahale kanıtlarını** ve olay sonrası incelemelerini gösterin.
6. Madde 9.3'ün tüm girdilerini ve takip edilen aksiyonları içeren **yönetimin gözden geçirmesi** kayıtlarını gösterin.

Çıktıyı şu sırayla yaz: alınan karar · örneklenmiş kanıtlarla soru başına durum · hüküm (`hazır` / `önce kritik eksikler kapatılmalı` / `hazır değil`) · sahip ve terminli ilk 3 aksiyon. Ayrıntılar: `references/iso27001_audit_playbook.md`.

## Ürün / SaaS projelerinde kullanım ipuçları
- GRC veya uyum ürünü içine ISO 27001 içeriği yazarken kontrol açıklamalarını kendi cümlelerinizle özetleyin ve yalnız kontrol numarasına atıf yapın; telifli standart metnini ürüne koymayın.
- Mevcut teknik kontrolleri (yedekleme, imzalı güncelleme, MFA, denetim izi, kiracı yalıtımı, sağlık izleme) Ek-A ile eşleyerek boşlukları çıkarın; teknik zafiyet analizi için ayrı güvenlik incelemesi, kişisel veri soruları için `gdpr-kvkk` kullanın.
