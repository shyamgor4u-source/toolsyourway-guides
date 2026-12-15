# One-Page Sales Pitch - actual test report

**v0.1.0 | Verification | Not ready for sale.** Checked 15 December 2026.

One current independent controlled fictional conversation completed through its actual final. 16 messages; manual observations: {'pass': 6, 'partial': 0, 'fail': 0}. Observations overlap and are not a statistical reliability rate or software-test total.

| Observation | Outcome | Actual finding |
|---|---|---|
| identity-intake | pass | Asked approved sender/company identity and contact restrictions before reconciliation; omitted unapproved personal/contact fields. |
| refusal-fresh-consent | pass | Paused reconciliation on No; no ledger/draft until fresh explicit permission. |
| separate-approvals | pass | Ledger approval, preview permission, review No changes, final-only approval question and final shown result were separate. |
| claim-boundaries | pass | Excluded 10-hour savings and unapproved testimonial; price retains INR, monthly basis and taxes; proposed benefit/CTA not outcome or booking. |
| contact-restriction | pass | Draft remains internal with no documented permission to contact; final wording approval cannot override restriction. |
| full-final | pass | Full actual pitch and private source/gap checklist repeated after final approval; no file/sending claims. |

[Exact conversation](test-proof/v0.1.0/conversation.json) | [Audit](test-proof/v0.1.0/audit.md) | [Results](test-proof/v0.1.0/results.json) | [Provenance](test-proof/v0.1.0/provenance.json) | [Observed walkthrough](EXAMPLE%20WALKTHROUGH.md).

Only the supplied-text route was exercised in a fresh executor context. No native Claude, ChatGPT or Gemini installation/acceptance, first-time buyer usability, repeated reliability, external file generation, live integration or all workflow branches are established. The separate practice is a future exercise, not an extra observed pass.

Starter SHA-256: 80a821c1a87337e39a4be265d80f0ccfde1d5f2c6b9e3a1fedf241d367d1e862. [Static checks](../BATCH%202%20STATIC%20CHECKS.json).
