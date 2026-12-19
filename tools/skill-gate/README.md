# `skill-gate`: beceri kurulumunda insan onayı

[English](README.en.md)

`beceri-alimi` ajana "onaysız kurma" der, ama bu bir metindir ve ajanın uymasına güvenir. `skill_gate.py` aynı kuralı Claude Code `PreToolUse` kancasıyla zorlar: onay yoksa beceri dizinine yazan araç çağrısı çalışmaz.

## Kurulum
`~/.claude/settings.json` (yolu kendinize göre değiştirin):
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

## Akış
1. Ajan beceriyi `beceri-alimi` ile inceler, raporu gösterir. Kurmayı denerse kanca engeller.
2. Siz kendi terminalinizde onaylarsınız: `python3 tools/skill-gate/skill_gate.py approve <ad> <40 haneli SHA>` (kendi beceriniz için SHA yerine `own`)
3. Onay yalnız o beceri için ve bir saat geçerlidir.

Korunan dizinler: `~/.claude/skills` ve projenin `.claude/skills` dizini. Değiştirmek için `SKILL_DIRS` kullanın. Kendi becerinizi düzenlemek de onay ister; beceriyi okumak ve betiğini çalıştırmak istemez.

## Neyi durdurmaz
- **Bash denetimi sezgiseldir, kum havuzu değildir.** Yolu parça parça kuran ya da başka bir betiğin içine saklayan komutu kaçırabilir. Kötü niyetli koda karşı beceri dizinini ajanın kullanıcısına salt okunur yapın ya da ajanı yalıtılmış ortamda çalıştırın.
- Onaydaki SHA kayıt içindir. Kanca, yazılan içeriğin o commit'ten geldiğini denetlemez.
- Ajan `settings.json` dosyasını değiştirebiliyorsa kancayı kaldırabilir.
- Beceri dizinini anan satır içi kodu (`python3 - <<EOF`) yazma niyeti olmasa da engelleyebilir; komutu bölmek yeter.
- Codex ve diğer ajanlar bu kancayı okumaz.

Sınama: `python3 tools/skill-gate/test_skill_gate.py`
