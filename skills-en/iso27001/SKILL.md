---
name: iso27001
description: ISO/IEC 27001:2022 ISMS guidance — scope, risk assessment and treatment, Annex A controls, Statement of Applicability (SoA), incident response, internal audit, and certification readiness.
---
# ISO/IEC 27001:2022 (`iso27001`)

Practical ISMS guidance adapted from `alirezarezvani/claude-skills` (MIT, commit `08cd8a9`): `iso27001-audit-prep`, `information-security-manager-iso27001`, and `isms-audit-expert` reference guides. Upstream Python tools are excluded; work from documents and evidence. Some reference examples originate in healthcare—translate them to your product.

Do not claim certification or conformity; report what the evidence proves and what is missing. Control numbers follow ISO 27001:2022 Annex A (`A.5` organizational, `A.6` people, `A.7` physical, `A.8` technological). Standard text is copyrighted: paraphrase, never quote at length.

## Building or reviewing an ISMS
1. **Scope and context (Clauses 4–5):** products, sites, teams, cloud services, interested parties, and leadership roles.
2. **Risk assessment (6.1.2):** asset inventory with owners and classification → threats and vulnerabilities → likelihood × impact → treatment. Templates: `../../skills/iso27001/references/risk-assessment-guide.md`.
3. **Risk treatment and SoA (6.1.3):** link every high/critical risk to at least one Annex A control; the Statement of Applicability records each control as applicable or excluded with justification.
4. **Controls:** implementation guidance in `../../skills/iso27001/references/iso27001-controls.md`.
5. **Operation and incidents (A.5.24–A.5.28, A.6.8):** severity tiers, response phases, post-incident review: `../../skills/iso27001/references/incident-response.md`.
6. **Performance (Clause 9):** metrics, internal audit programme, and management review inputs.
7. **Improvement (Clause 10):** track nonconformities and corrective actions to closure.

## Audit preparation — six questions an auditor asks
1. What is the **audit scope**, and does the rolling 3-year programme cover every clause and applicable control? Is the auditor independent?
2. When was the **risk register** last refreshed, and is every high risk linked to a control with signed residual-risk acceptance?
3. Show **access reviews** for the past four quarters (A.5.15, A.8.2, A.8.3) and deprovisioning evidence for recent leavers.
4. Show the **supplier inventory** and latest reviews (A.5.19–A.5.21), including data processing agreements.
5. Show **incident evidence** and post-incident reviews for recent incidents.
6. Show **management review** records covering all Clause 9.3 inputs and tracked actions.

Format output as: decision being made · status per question with sampled evidence · verdict (`ready` / `close criticals first` / `not ready`) · top 3 actions with owner and deadline. Full playbook: `../../skills/iso27001/references/iso27001_audit_playbook.md`.

## Product / SaaS usage tips
- When shipping ISO 27001 content inside a GRC/compliance product, paraphrase control descriptions and cite control numbers only; never redistribute copyrighted standard text.
- Map existing technical controls (backups, signed updates, MFA, audit logs, tenant isolation, health monitoring) to Annex A to surface gaps. Pair with a dedicated security audit for vulnerabilities and `gdpr-kvkk` for personal data.
