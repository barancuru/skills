---
name: gdpr-kvkk
description: GDPR (and Turkish KVKK Law No. 6698) privacy compliance guidance covering lawful basis, consent, data subject requests, RoPA/VERBIS, DPIA, processors, cross-border transfers, breach logging, and audit prep.
---
# GDPR / KVKK Privacy Compliance (`gdpr-kvkk`)

Practical GDPR and Turkish KVKK guidance with Article citations. Adapted from `alirezarezvani/claude-skills` (MIT, commit `08cd8a9`): `gdpr-audit-prep` and `gdpr-dsgvo-expert` reference guides. Upstream Python tools and Germany-specific BDSG references are excluded.

**Not legal advice.** Flag interpretation questions for a qualified lawyer; never present a conclusion as legally certain.

## Turkey first: KVKK (Law No. 6698)
When a product serves users in Turkey, the primary statute is **KVKK (Law No. 6698)**, supervised by the KVK Kurumu; GDPR applies additionally when EU residents' data is processed. KVKK closely tracks GDPR but differs on specifics such as the controller registry (VERBİS), explicit consent rules, and cross-border transfer rules amended in 2024. Cite the specific KVKK article or Board decision and verify against primary sources (`mevzuat.gov.tr`, `kvkk.gov.tr`). Never invent article numbers.

## Core GDPR rules
- **Lawful basis (Art. 6):** one basis per purpose — consent, contract, legal obligation, vital interests, public task, legitimate interests (requires a documented balancing test). Consent must be freely given, specific, informed, withdrawable as easily as given, and recorded (Art. 7).
- **Special categories (Art. 9):** health, biometric, genetic, ethnic origin, political, religious, trade union, sex life/orientation — requires an Art. 9(2) exception, typically explicit consent. Health-data features in consumer apps fall here.
- **Data subject rights (Art. 12–22):** access, rectification, erasure, restriction, portability, objection, automated decisions. Respond within one month (Art. 12(3)), extendable by two months for complex requests. Erasure must reach backups and processors.
- **Records of processing (Art. 30)**, **processor contracts (Art. 28)**, **security of processing (Art. 32)**.
- **DPIA (Art. 35)** for high-risk processing — see `../../skills/gdpr-kvkk/references/dpia_methodology.md`.
- **Breaches (Art. 33–34):** log every breach (Art. 33(5)); notify the supervisory authority within 72 hours when required; notify individuals when risk is high.
- **Transfers (Chapter V):** adequacy decision, SCCs, or derogation, plus a transfer impact assessment where needed.

## Reviewing a feature or codebase
1. List all personal data touched (fields, logs, files, backups, analytics, LLM prompts) and data flows (processors, countries).
2. For each purpose, verify lawful basis, retention period, access boundary (tenant/account isolation), and deletion path.
3. Inspect code paths for personal data in logs/errors, unbounded retention, deletion skipping backups/attachments, exports missing access checks, and consent records missing timestamp/version.
4. Determine whether a DPIA is required (`../../skills/gdpr-kvkk/references/dpia_methodology.md`).
5. Report findings with Article citations (and KVKK where applicable), concrete file/line location, and the smallest fix.

## Audit preparation — six questions a DPO asks
1. Show the **Art. 30 record of processing** with its last-updated date.
2. Which **Art. 6 basis** applies, and where is the balancing test or consent record?
3. Where is the **DPIA** for each high-risk activity (Art. 35(7) elements, DPO consulted)?
4. Show a recent **data subject request** and its response time.
5. Show the **transfer mechanism and impact assessment** for the largest cross-border transfers.
6. Show the **breach log** — all breaches, not only notified ones.

Format output as: decision being made · status per question · verdict (`ready` / `gaps` / `not ready`) · top 3 actions with owner and deadline · items needing a lawyer. Reference guides live in `../../skills/gdpr-kvkk/references/` (`gdpr_audit_playbook.md`, `gdpr_compliance_guide.md`, `dpia_methodology.md`).
