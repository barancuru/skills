# Agent Skills (`barancuru/skills`)

[English](README.en.md) · [Kürasyon & Dış Kaynaklar](KAYNAKLAR.md) · [Lisans](LICENSE) · [NOTICE](NOTICE)

Yapay zekâ kodlama ve otomasyon ajanları (Claude Code, OpenAI Codex, Gemini CLI, Cursor vb.) için **`SKILL.md`** standardında hazırlanmış **çift dilli (birincil Türkçe, ikincil İngilizce)** beceriler (6 özgün, 3 uyarlama), çakışma denetleyicisi, yönlendirme politikası (`skill-router`) ve kurulum onay kancası (`skill-gate`).

> Bu depo tüm dış becerilerin kopyalarını barındırmaz. Yalnız **6 özgün ve 3 uyarlanmış becerimizi** ve **3 küçük stdlib aracımızı** yayınlar; günlük kullanımda yararlandığımız açık kaynak becerilere [KAYNAKLAR.md](KAYNAKLAR.md) dosyasında sabit commit SHA ve lisanslarıyla atıf yaparız.

## Beceriler (9)

| Beceri | Köken | Türkçe | İngilizce | Özet |
|---|---|---|---|---|
| `ses-uretim` | Özgün | [SKILL.md](skills/ses-uretim/SKILL.md) | [SKILL.md](skills-en/ses-uretim/SKILL.md) | Yerel, ağsız Türkçe TTS (FreyaTTS-small) + Whisper QA döngüsü + SRT altyazı + telifsiz jenerik ezgisi |
| `video-uretim` | Özgün | [SKILL.md](skills/video-uretim/SKILL.md) | [SKILL.md](skills-en/video-uretim/SKILL.md) | Deterministik `ciz(t)` HTML canvas + Playwright + ffmpeg ile sesli, altyazılı MP4 üretimi |
| `uc-boyut` | Özgün | [SKILL.md](skills/uc-boyut/SKILL.md) | [SKILL.md](skills-en/uc-boyut/SKILL.md) | Headless Blender (`bpy`, Cycles CPU) ile 3B sahne, model ve animasyon |
| `beceri-alimi` | Özgün | [SKILL.md](skills/beceri-alimi/SKILL.md) | [SKILL.md](skills-en/beceri-alimi/SKILL.md) | Sabit 40 haneli SHA okuma, risk/lisans envanteri, A/B/C/D düzey önerisi ve insan onayı kapısı |
| `once-ara` | Uyarlama | [SKILL.md](skills/once-ara/SKILL.md) | [SKILL.md](skills-en/once-ara/SKILL.md) | Tekerleği yeniden icat etme: önce yerel beceri/kod, gerekirse en fazla 3 web araması (`affaan-m/ECC` uyarlama) |
| `gdpr-kvkk` | Uyarlama | [SKILL.md](skills/gdpr-kvkk/SKILL.md) | [SKILL.md](skills-en/gdpr-kvkk/SKILL.md) | GDPR ve Türkiye KVKK (6698 sayılı Kanun) gizlilik uyumu, DPIA ve denetim rehberi (`alirezarezvani` uyarlama) |
| `iso27001` | Uyarlama | [SKILL.md](skills/iso27001/SKILL.md) | [SKILL.md](skills-en/iso27001/SKILL.md) | ISO/IEC 27001:2022 BGYS, Ek-A kontrolleri, SoA, olay yönetimi ve denetim hazırlığı (`alirezarezvani` uyarlama) |
| `ste100` | Özgün | [SKILL.md](skills/ste100/SKILL.md) | [SKILL.md](skills-en/ste100/SKILL.md) | ASD-STE100 sade teknik İngilizce tarzında arayüz metni, hata mesajı ve prosedür yazımı |
| `slop-gatekeeper` | Özgün | [SKILL.md](skills/slop-gatekeeper/SKILL.md) | [SKILL.md](skills-en/slop-gatekeeper/SKILL.md) | Poteto Pyramid 4 katmanlı repo denetimi ve bağlam-dostu `verify.sh` kalite kapısı şablonu |

Ortak betikler, Docker tarifi ve referans belgeler `skills/<ad>/` altındadır; `skills-en/<ad>/SKILL.md` aynı dosyaları göreli yollarla paylaşır.

## Bonus Araçlar (`tools/`)

Üçü de sıfır bağımlılıklıdır (yalnız Python standart kütüphanesi):

- **[`tools/skill-overlap.py`](tools/skill-overlap.py):** `SKILL.md` açıklamalarındaki kelime örtüşmesini (Jaccard benzerliği) ölçerek tetik çakışmalarını kurulumdan önce yakalar.
  ```bash
  python3 tools/skill-overlap.py skills
  python3 tools/skill-overlap.py --threshold=0.15 ~/.claude/skills ./skills
  ```
- **[`tools/skill-router/`](tools/skill-router/README.md):** zorunlu beceriler, aile çağrı sınırları (`entry`, `members`, `max`), `CLAUDE.md`/`AGENTS.md` özet listeleri ve değerlendirme vakalarını tek bir JSON politikasında toplar. **Danışma aracıdır:** `check` çağrılan becerileri `--called=` ile sizden alır, ajanı durdurmaz.
  ```bash
  python3 tools/skill-router/skill_router.py validate tools/skill-router/skill-router.example.json --skills-dir skills
  python3 tools/skill-router/skill_router.py check tools/skill-router/skill-router.example.json --job=media --called=video-uretim,ses-uretim,uc-boyut
  python3 tools/skill-router/skill_router.py render tools/skill-router/skill-router.example.json agent-prompt
  ```

- **[`tools/skill-gate/`](tools/skill-gate/README.md):** Claude Code, Codex ve Antigravity için `PreToolUse` kancası. İnsan onayı olmadan beceri dizinine yazmayı **engeller**; `beceri-alimi` metnindeki onay kuralını ajanın uyumuna bırakmaz. Sınırları README'sinde yazılıdır.

## Kurulum

İstediğiniz beceri klasörünü ajanınızın beceri dizinine kopyalayın (ör. Claude Code için `~/.claude/skills/` veya proje içi `.claude/skills/`):

```bash
git clone https://github.com/barancuru/skills.git
cp -r skills/beceri-alimi skills/once-ara ~/.claude/skills/
```

İngilizce sürümleri kullanmak için `skills-en/<ad>/SKILL.md` dosyasını alın.

## Güvenlik ve Tasarım İlkeleri

1. **Sabit commit, otomatik kurulum yok:** Dış kaynak beceriler yalnız 40 haneli commit SHA'sında okunur ve insan onayından sonra alınır (`beceri-alimi`).
2. **Ağsız çalışma:** `ses-uretim` kapsayıcısı `--network none --cap-drop ALL --security-opt no-new-privileges` ile çalışır.
3. **Sızıntı ve kalite kapısı:** Her yayın öncesi [`scripts/check-export.py`](scripts/check-export.py) gizli anahtar, iç terim, frontmatter, çift dilli eşlik ve sözdizimi denetimini çalıştırır.
4. **Dış kaynaklara saygı:** Uyarlanan üç beceri ve üst depodan aynen gelen referans dosyaları, telif satırı, 40 haneli commit ve lisans metniyle [NOTICE](NOTICE) dosyasında yazılıdır. Yalnız kullandığımız beceriler kopyalanmaz, [KAYNAKLAR.md](KAYNAKLAR.md) dosyasında listelenir.

> **Sorumluluk reddi:** `gdpr-kvkk` hukuki görüş değildir; `iso27001` telifli standart metnini yeniden üretmez; `ste100` resmi ASD-STE100 şartnamesi değildir.
