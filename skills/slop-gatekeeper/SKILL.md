---
name: slop-gatekeeper
description: Kod tabanını Poteto Pyramid (Ters Güven Piramidi) 4 katmanında denetler ve ajan-bağımsız, deterministik, bağlam-dostu verify.sh kalite kapısı kurar. Repo kalite denetimi, linter/tip sıkılaştırması, düz yazı kuralı koda çevirme veya PR öncesi tek komutluk doğrulama istendiğinde kullan.
---
# `slop-gatekeeper` — Poteto Pyramid Denetimi ve Kalite Kapısı

Lauren Tan'ın (*@poteto*) **"All Code Is Slop (Except Mine)"** konuşmasındaki Ters Güven Piramidi ilkelerini uygular: düz yazı kurallarını en aza indir, her tekrarlanan hatayı **deterministik kontrol** (lint, tip, mimari sınır, `verify.sh`) hâline getir.

## 1. Dört Katmanlı İç Döngü Denetimi
Her bulguyu somut `dosya:satır` veya sayısal ölçümle raporla:
1. **Mimari ve Sınırlar:** Ajanların kopyalayabileceği eski/kötü kalıplar, aşırı büyümüş monolit dosyalar, katman ihlalleri ve hataya açık (`footgun`) yapılar.
2. **Statik Analiz ve Escape Hatch'ler:** Linter, type-checker ve derleyici sıkılığı; susturulmuş uyarılar (`noqa`, `type: ignore`, `@ts-ignore`, `eslint-disable`, boş/çıplak `except`, `TODO/FIXME/HACK`).
3. **Çalışma Zamanı Doğrulaması:** Ajanın insana ihtiyaç duymadan koşabileceği deterministik test/derleme/smoke CLI komutları var mı? Çıktı bağlamı şişiriyor mu?
4. **Prose (Talimat Dosyaları):** `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` veya `.cursor/rules` gereksiz uzun mu? Tip, linter veya teste çevrilebilecek düz yazı kurallar hangileri?

## 2. Ajan-Bağımsız Proje Skill'i Kurma
Repoda kullanılan skill dizinini seç (`.agents/skills/` veya `.claude/skills/`; yoksa evrensel `.agents/skills/`):
- `<dizin>/slop-gatekeeper/SKILL.md`: **≤60 satır**, geçerli YAML frontmatter (`name`, `description`). Uzun düz yazı kural yazma; doğrudan `scripts/verify.sh` komutunu ve hata yorumunu göster.
- `<dizin>/slop-gatekeeper/scripts/verify.sh`: `scripts/verify-template.sh` şablonunu projenin gerçek linter, type-check, test ve build adımlarıyla uyarla.
  - Başarılı adımda tek satır (`[OK] <adım>`), başarısız adımda yalnız son 40 satır hatayı bas ve `exit 1` döndür.
- Her kod değişikliği veya commit/PR öncesinde ajanın `bash <dizin>/slop-gatekeeper/scripts/verify.sh` çalıştırıp `0` görmesini zorunlu tut.

## 3. Rapor Çıktısı
1. 4 katmanlı denetim bulguları (somut dosya/sayı).
2. Oluşturulan/önerilen `SKILL.md` ve `verify.sh` özeti.
3. Hemen uygulanacak **en kritik 3 deterministik iyileştirme** (linter, tip, mimari sınır).
