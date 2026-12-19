# Kürasyon: Kullandığımız Açık Kaynak Beceriler ve Kaynaklar

[English](CURATED.en.md) · [Ana Sayfa](README.md)

Bu liste, iş akışlarımızda kullandığımız veya esinlendiğimiz açık kaynak beceri depolarına **atıf** niteliğindedir. Buradaki beceriler bu depoda yoktur; uyarlama olarak yayımladığımız üçü (`gdpr-kvkk`, `iso27001`, `once-ara`) [NOTICE](NOTICE) dosyasında açıklanır. Her depo kendi lisansına tabidir. Commit SHA değerleri **aldığımız sabit sürümleri** gösterir ve kendiliğinden güncellenmez.

**Bu liste bir güvenlik onayı değildir.** "İnceleme kaydı" sütunu, hangi dosyaların okunduğuna dair elimizde yazılı kayıt olan kadarını söyler. Kurmadan önce sabit commit'i kendiniz okuyun.

## Kodlama ve Mühendislik

| Kaynak Depo | Seçilen Beceriler | Sabit Commit | Lisans | Neden Seçildi | İnceleme kaydı |
|---|---|---|---|---|---|
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | `karpathy-guidelines` | `2c606141936f1eeef17fa3043a72095b4765b9c2` | Belirsiz (frontmatter MIT) | Cerrahi değişiklik, varsayımları açığa çıkarma, gereksiz soyutlamadan kaçınma | Dosya dosya okuma kaydı yok |
| [obra/superpowers](https://github.com/obra/superpowers) | `systematic-debugging`, `verification-before-completion`, `receiving-code-review` | `22f0b463e7a5e579904dd6211a520321035526f7` | MIT | Kanıta dayalı hata ayıklama, tamamlamadan önce doğrulama, inceleme bulgusu değerlendirme | Dosya dosya okuma kaydı yok |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `ponytail` | `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10` | MIT | İşi tam çözen en küçük değişiklik ve yalın iletişim | Dosya dosya okuma kaydı yok |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | `caveman`, `ultracave` | `e74a11ccdb38b98d15c9f9545787c907dd15f0ab` | Apache-2.0 | Kısa ve yüksek sinyalli yanıt kipi (hook/CLI hariç) | Dosya dosya okuma kaydı yok |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `api-and-interface-design`, `observability-and-instrumentation`, `performance-optimization`, `shipping-and-launch`, `accessibility-engineering`, `idea-refine` | `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` | MIT | API sınırları, gözlemlenebilirlik, performans, WCAG 2.2 erişilebilirlik ve fikir rafinesi | `audit-a11y.sh` okundu; diğerleri için kayıt yok |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `grilling`, `domain-modeling`, `writing-for-agents`, `codebase-design`, `handoff`, `to-questionnaire` | `5863806dd4e15c63174bee4e7515a4256792ecfa`, `bbadaa631c37af594e5a05c9cefacd9956136b18` | MIT | Sorgulayarak netleştirme, alan modelleme, derin modül tasarımı, ajan belgesi yazımı | Dosya dosya okuma kaydı yok |
| [wshobson/agents](https://github.com/wshobson/agents) | `postmortem-writing`, `incident-runbook-templates`, `bash-defensive-patterns`, `market-sizing-analysis`, `startup-metrics-framework`, `startup-financial-modeling` | `c96b5f6552dba32e4492307493ee613581430715` | MIT | Olay sonrası inceleme, runbook, güvenli bash, pazar/girişim analitiği | Dosya dosya okuma kaydı yok |
| [upstash/context7](https://github.com/upstash/context7) | `context7` (`skills/find-docs` uyarlama) | `e8d84b8ebcc82866703f7ea86a61c7261dbc07d4` | MIT | Güncel kütüphane ve API belgelerini sabit CLI ile doğrulama | Dosya dosya okuma kaydı yok |

## Tasarım, Arayüz ve Sunum

| Kaynak Depo | Seçilen Beceriler | Sabit Commit | Lisans | Neden Seçildi | İnceleme kaydı |
|---|---|---|---|---|---|
| [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | `modern-web` | `4dd968349e54ca45a05dd5c818fb035c9054b022` | Apache-2.0 | Güncel HTML/CSS/JS platform özellikleri ve erişilebilirlik rehberleri | Dosya dosya okuma kaydı yok |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | `emil-design-eng`, `review-animations`, `animation-vocabulary` | `64eb3deb9a5fbfa041faf783e0bc3fd635872e9c` | MIT | Arayüz cilası, etkileşim ve hareket/animasyon inceleme | Dosya dosya okuma kaydı yok |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `ui-ux-pro-max` | `11ca2b3bdd555649f278ee348c32a9302b24dcf1` | MIT | Çevrimdışı palet, tipografi ve UI/UX kural veritabanı (dış görsel API kardeşleri hariç) | Betiklerin ağ, süreç ve yazma davranışı incelendi |
| [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | `frontend-slides` | `9906a34d640d2111f724544cbc50f7f130569ae1` | MIT | HTML tabanlı sunum şablonları (yayın/PDF betikleri hariç) | Betikler incelendi ve alınmadı; diğerleri için kayıt yok |
| [anthropics/skills](https://github.com/anthropics/skills) | `theme-factory` | `e4bb5d960d87126ff3b3a8af1a104b7db67560ba` | Apache-2.0 | Belge ve HTML sayfaları için hazır renk/yazı tipi temaları | Dosya dosya okuma kaydı yok |

## Güvenlik, Uyum ve Tersine Mühendislik

| Kaynak Depo | Seçilen Beceriler | Sabit Commit | Lisans | Neden Seçildi | İnceleme kaydı |
|---|---|---|---|---|---|
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | `security-audit` | `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8` | MIT | Sistematik güvenlik açığı ve kod inceleme çerçevesi | Doğrulama betikleri incelendi; diğerleri için kayıt yok |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `agent-security-hardening`, `market-research`, `council`, `product-lens`, `seo`, `investor-materials`, `once-ara` (uyarlama) | `d2ef2680594f9a17526a6e1a2e18b3d242c5d17b`, `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | MIT | Ajan güvenliği, karar konseyi, ürün ve hazır çözüm tarama disiplini | Dosya dosya okuma kaydı yok |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | `gdpr-kvkk`, `iso27001` (uyarlama) | `08cd8a9fc86cc370e2c0d448e8171fbcfdbc5a30` | MIT | GDPR/KVKK ve ISO 27001:2022 başvuru rehberleri | Dosya dosya okuma kaydı yok |
| [morluto/rea](https://github.com/morluto/rea) | Statik APK/DEX/ikili inceleme iş akışı | `e15d64ec0faa3b59c41a9d53972e274eacf4c6ae` | MIT | MCP yerine ağsız yalıtılmış CLI kullanım kalıbı | Dosya dosya okuma kaydı yok |

## Pazarlama, İçerik, Bilgi ve Diyagram

| Kaynak Depo | Seçilen Beceriler | Sabit Commit | Lisans | Neden Seçildi | İnceleme kaydı |
|---|---|---|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `product-marketing`, `pricing`, `launch`, `copywriting`, `copy-editing`, `cro`, `customer-research`, `content-strategy`, `onboarding`, `competitor-profiling` | `1f837447b20bb6f0e72d87b80ece1c221c362c7d`, `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64` | MIT | Ürün pazarlaması, fiyatlama, dönüşüm ve rakip analizi | Dosya dosya okuma kaydı yok |
| [blader/humanizer](https://github.com/blader/humanizer) | `humanizer` | `a32f24407364c74c812b43c15926d638bee1e072` | MIT | Yapay zekâ kalıplarını temizleyen doğal editörlük | Dosya dosya okuma kaydı yok |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | `obsidian-markdown`, `json-canvas`, `obsidian-bases` | `398127736bd4ba42d767b1419fee1a927508370b` | MIT | Obsidian markdown, `.canvas` ve `.base` dosya sözdizimi | Kısmi: README, dosya ağacı, kurulu kopya |
| [Aryanutkarsh/SeeCode](https://github.com/Aryanutkarsh/SeeCode) | `seecode` | `9967db28e86e0e212d4ddf5a60f90fe62f3436c0` | MIT | Kısa JSON tanımından bağımsız HTML diyagram ve görselleştirme | Betiklerin tamamı okundu |
| [milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot) | Doğrulama tarifi, rapor grafik ve sosyal gönderi kalıpları (fikir uyarlama) | `447c8c1ac132092ff1aaff91f94223db14d26833` | Apache-2.0 | Kısa doğrulama reçetesi ve görsel rapor kontrol listesi | 10 `SKILL.md` okundu; bir betik kısmen |

## Takip ettiğimiz ekosistem standartları ve resmi kataloglar
- [agentskills/agentskills](https://github.com/agentskills/agentskills) — açık `SKILL.md` standardı
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) ve [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)
- [openai/skills](https://github.com/openai/skills) ve [openai/plugins](https://github.com/openai/plugins)
- [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills), [google-gemini/demolab](https://github.com/google-gemini/demolab), [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)
- [xai-org/plugin-marketplace](https://github.com/xai-org/plugin-marketplace) ve [xai-org/grok-build-plugin-cc](https://github.com/xai-org/grok-build-plugin-cc)
- [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills), [steipete/agent-scripts](https://github.com/steipete/agent-scripts), [cloudflare/skills](https://github.com/cloudflare/skills), [huggingface/skills](https://github.com/huggingface/skills), [trailofbits/skills](https://github.com/trailofbits/skills) *(CC-BY-SA-4.0 lisans uyarısı)*
- [cursor/plugins](https://github.com/cursor/plugins) *(kök `LICENSE` dosyası yok; kurulum öncesi alt beceri lisansı kontrol edilmeli)*
- [poteto/how](https://github.com/poteto/how), [poteto/noodle](https://github.com/poteto/noodle), [poteto/brainmaxxing](https://github.com/poteto/brainmaxxing) *(MIT — `brainmaxxing` kurulmadı, fikir olarak incelendi; `how` `b1ef42969ea7a2bb50aa26c2480274828a0385e7` Explain modu uyarlandı)*
- [Goblinmine/homelab-diagram](https://github.com/Goblinmine/homelab-diagram) *(MIT — `4710990c19815292e780da35d8d6ffb42a000334`, A düzeyi `.homelab.json` şema özeti)*
