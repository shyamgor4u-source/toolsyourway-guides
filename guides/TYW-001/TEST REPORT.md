# TYW-001 v0.3.0 — test report

Checked 13 December 2026. **Controlled text trials; native acceptance unverified.**

## Changes under test

Script-free route, separate rule/processing/final approvals, refusal/resume and complete task accounting.

## Actual observations

One actual 15-message controlled fictional workflow; 10 manual observations passed. Two separate helper CLI cases matched independently specified expected IDs/counts.

None observed in the bounded case.

- [workflow conversation](test-proof/v0.3.0/workflow/conversation.json) · [audit](test-proof/v0.3.0/workflow/audit.md) · [results](test-proof/v0.3.0/workflow/results.json) · [provenance](test-proof/v0.3.0/workflow/provenance.json)

[Separate actual helper CLI results](test-proof/v0.3.0/helper/results.json). The workflow executor did not run that helper. The unchanged helper SHA-256 is 47388bd9b5cb02a1eea4bc8c3e7da40c65fb03f54c3eccb1699704ef7c480dde.

## Not established

Native retest unavailable: desktop helper failed before UI with "The directory name is invalid. (os error 267)". No new native provider pass or screenshot obtained. No fresh native Gemini/Claude/ChatGPT activation, first-time buyer usability, repeated reliability, changed-source/file branches, or live integrations are established. Historical failures remain in history/v0.2.0; the original buyer guide remains unchanged. Manual observation groups overlap and must not be added to helper/structure checks as one pass total.

Starter SHA-256: 40b7ec05e3084f5e020a437fd59a3521177740e634899f96742e8e4b65833909. [Release status](RELEASE%20STATUS.json).
