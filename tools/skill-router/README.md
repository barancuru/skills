# `skill-router` — Tek Kaynaklı Beceri Yönlendirme Politikası

[English](README.en.md)

Ajan beceri sayısı 20–30'un üstüne çıktığında aynı anda iki sorun başlar: **tetik çakışması** (benzer açıklamalı becerilerin birbirini ezmesi) ve **bağlam şişmesi** (bir koşuda aynı aileden 4–5 becerinin gereksiz yere yüklenmesi).

`skill_router.py`, tüm beceri kurallarını tek bir JSON dosyasında (`version: 1`) tutmanıza ve başka hiçbir bağımlılık olmadan doğrulamanıza yarar:
- **`required`:** iş türüne göre zorunlu çağrılması gereken beceriler.
- **`families`:** aynı ailedeki alt beceriler için giriş noktası ve en fazla çağrı sınırı (`entry`, `members`, `max`).
- **`lists`:** `CLAUDE.md` veya `AGENTS.md` içine yapıştırılacak beceri özet listelerinin tek kaynağı (`render`).
- **`eval_cases`:** yönlendirme isabetini ölçmek için beklenen / yasaklı beceri vakaları.

> **Danışma aracıdır.** `check`, çağrılan becerileri `--called=` ile sizden alır ve sonucu raporlar; çalışan ajanı durdurmaz. `--strict` yalnız çıkış kodunu değiştirir, engelleme için onu kendi kancanıza ya da CI adımınıza bağlamanız gerekir. Kurulum onayını zorlayan kanca: [`../skill-gate/`](../skill-gate/README.md).

## Kullanım
```bash
# Politikayı ve becerilerin kurulu olduğunu doğrula
python3 tools/skill-router/skill_router.py validate tools/skill-router/skill-router.example.json --skills-dir skills

# Özet görünüm
python3 tools/skill-router/skill_router.py show tools/skill-router/skill-router.example.json

# Bir koşu sonucunu denetle (--strict eksik zorunlu beceride exit 1 döner)
python3 tools/skill-router/skill_router.py check tools/skill-router/skill-router.example.json --job=media --called=video-uretim,ses-uretim,uc-boyut

# Sistem talimatına eklenecek listeyi üret
python3 tools/skill-router/skill_router.py render tools/skill-router/skill-router.example.json agent-prompt
```

Açıklama çakışmalarını kurulumdan önce yakalamak için [`../skill-overlap.py`](../skill-overlap.py) ile birlikte kullanın.
