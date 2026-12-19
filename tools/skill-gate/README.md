# `skill-gate`: beceri kurulumunda insan onayı

[English](README.en.md)

`beceri-alimi` ajana "onaysız kurma" der, ama bu bir metindir ve ajanın uymasına güvenir. `skill_gate.py` aynı kuralı Claude Code, Codex ve Antigravity'de `PreToolUse` kancasıyla zorlar: onay yoksa beceri dizinine yazan araç çağrısı çalışmaz.

## Kurulum
Yolları kendinize göre değiştirin. Dosyada başka kanca varsa üzerine yazmayın, ekleyin.

**Claude Code**, `~/.claude/settings.json`:
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Write|Edit|MultiEdit|NotebookEdit|Bash",
        "hooks": [{ "type": "command", "command": "python3 /tam/yol/tools/skill-gate/skill_gate.py" }]
      }
    ]
  }
}
```

**Codex**, `~/.codex/hooks.json`. Sonra Codex içinde `/hooks` ile kancaya güven verin; güven verilmeyen kanca çalışmaz:
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": ".*",
        "hooks": [{ "type": "command", "command": "python3 /tam/yol/tools/skill-gate/skill_gate.py", "timeout": 10 }]
      }
    ]
  }
}
```

**Antigravity**, `~/.gemini/config/hooks.json`:
```json
{
  "skill-gate": {
    "PreToolUse": [
      {
        "matcher": "*",
        "hooks": [{ "type": "command", "command": "python3 /tam/yol/tools/skill-gate/skill_gate.py antigravity", "timeout": 10 }]
      }
    ]
  }
}
```

## Akış
1. Ajan beceriyi `beceri-alimi` ile inceler, raporu gösterir. Kurmayı denerse kanca engeller.
2. Siz kendi terminalinizde onaylarsınız: `python3 tools/skill-gate/skill_gate.py approve <ad> <40 haneli SHA>` (kendi beceriniz için SHA yerine `own`)
3. Onay yalnız o beceri için ve bir saat geçerlidir.

Korunan dizinler: `~/.claude/skills`, `~/.codex/skills`, `~/.agents/skills`, `~/.gemini/config/skills` ve projenin `.claude/skills`, `.codex/skills`, `.agents/skills` dizinleri. Değiştirmek için `SKILL_DIRS` kullanın. Kendi becerinizi düzenlemek de onay ister; beceriyi okumak ve betiğini çalıştırmak istemez.

## Neyi durdurmaz
- **Bash denetimi sezgiseldir, kum havuzu değildir.** Yolu parça parça kuran ya da başka bir betiğin içine saklayan komutu kaçırabilir. Kötü niyetli koda karşı beceri dizinini ajanın kullanıcısına salt okunur yapın ya da ajanı yalıtılmış ortamda çalıştırın.
- Onaydaki SHA kayıt içindir. Kanca, yazılan içeriğin o commit'ten geldiğini denetlemez.
- Ajan kendi kanca ayarını değiştirebiliyorsa kancayı kaldırabilir.
- Beceri dizinini anan satır içi kodu (`python3 - <<EOF`) yazma niyeti olmasa da engelleyebilir; komutu bölmek yeter.
- Diğer ajanlar bu kancayı okumaz. Codex 0.178 ve Antigravity CLI 1.6 ile sınandı; araç adları değişirse yeniden sınayın.

Sınama: `python3 tools/skill-gate/test_skill_gate.py`
