# TYW-072 Inbound request triage — test report

14 December 2026. Version 0.3.1 (independent run 1 tested 0.2.0; independent run 2 tested 0.3.0). Status: Verification, not released for sale.

## Automated checks (run from skill-source/tyw-inbound-request-triage)
| Suite | Result |
|---|---|
| tests/static-checks.cjs (package and guardrail checks) | 24 / 24 pass |
| tests/run-tests.cjs (27 scenarios plus 9 draft-safety checks) | 36 / 36 pass |
| tests/mutation-check.cjs (11 deliberate bugs injected into a copy of the helper) | 11 / 11 caught |

Raw output: skill-source/tyw-inbound-request-triage/tests/last-run-output.txt

## Cold-bot trial (simulated)
A new fictional inbox of 24 messages across clinic, retail, SaaS, recruitment and trades was written, with an answer key written before the run (samples/). It included hidden instructions, a duplicate, an angry customer, a GDPR request, out-of-hours arrivals, French and Hindi messages and empty messages.

Limitation: no separate agent could be started, so the author simulated a fresh bot that reads only SKILL.md and references/. This is not an independent model run.

| Round | Version | Rows correct | Global checks | Outcome |
|---|---|---|---|---|
| 1 | 0.1.0 | 23 / 24 | 9 / 9 | Fail: the message with a CV attached was not marked "attachment mentioned, not reviewed". Also unclear: how to turn pasted text into the message format, and how to accept a playbook written in plain sentences. A robot message was counted as "needs a human decision". |
| 2 | 0.2.0 | 24 / 24 | 9 / 9 | Pass after fixes: attachment note is a required step and appears in the queue; new references/messages-format.md explains pasted text and plain-words playbooks; robot messages no longer counted. |

## Earlier QA (before this trial)
Ten defects were found and fixed during development, including two serious ones where a genuine privacy request and a legal threat were dropped as robot mail because of an "unsubscribe" footer.

## Still open
- Independent run by a different bot or model following SKILL.md cold.
- Trial on a real redacted batch of 20-50 messages with a person marking errors.
- Native installation on Claude, ChatGPT and Gemini; human beginner trial.
- The helper was run on Linux only; run the three test commands once on Windows.


## Independent run (Toolsyourway) - 14 Dec 2026 IST

A different bot, Toolsyourway, ran a cold test of v0.2.0 from a clean folder (/workspace/skills-drafts/independent-test) containing only SKILL.md, references/, the 24-message cold inbox and its playbook. Output: independent-test/output/RESULT.md and NOTES.md. Grading: independent-test/GRADING.md.

**Score: 20 / 24 rows, 7 / 9 global checks** (Gate A/B separation was not demonstrated because the report records approvals without the conversation turns). This is lower than my own simulated cold run (24/24), which shows the self-simulation was too generous.

Failed rows: N10 and N12 (sensitive legal/privacy messages had no owner and no due time), N11 (hidden-instruction message left with no priority), N19 (angry refund demand got a draft acknowledgement although a person should write the reply). Global: drafts said "passed it to our team", and N19 got a draft.

The clean folder had no scripts/ folder. That was our packaging mistake, not the tester's. It still matters: the skill must work by hand, and the manual rules were under-specified, which is where most of the failures came from.

### Every issue in NOTES.md and what was done (v0.3.0)
| # | Issue raised by the independent tester | Real? | Fix |
|---|---|---|---|
| 1 | Helper script missing | Yes, partly our packaging mistake | SKILL.md step 3 now says the helper is scripts/triage.cjs in the scripts/ folder beside SKILL.md, and gives an explicit manual fallback: say "helper not available, rules applied by hand", apply the rules in order, and still give every message a priority, owner, due time and reply plan. Step 7 says the same for the draft check. The second-run folder includes scripts/. |
| 2 | Playbook has no sensitive-topic rule, so N10/N12 had no owner or due time | Yes | references/playbook-template.json now contains sensitive_rules (owner, hours, severity for six topics). If a playbook has none, the safe default is the playbook's default_owner, with the calendar-clock times, and the output says default sensitive routing was used. Helper and manual rules both do this. |
| 3 | demo.md points outside the skill folder | Yes | demo.md now embeds the practice messages and playbook as JSON and points nowhere outside. SKILL.md says never read outside the skill folder unless the user gives the file, and never open an answer key or another bot's output. PRACTICE EXAMPLE.md line fixed too. |
| 4 | Which sensitive topics are P1 is contradictory | Yes | One definition everywhere: P1 = legal, safety, regulator/press, harassment; P2 = privacy, fraud. "Critical" is now defined. |
| 5 | Sort order within a priority undefined | Yes | Priority band, then earliest due time, then id; every message has a priority; duplicates directly under their original. Helper now places duplicates under originals. |
| 6 | Drafts say "passed it to our team" | Yes | Pattern now says "Our [team] will review it." The draft check rejects "passed/forwarded/assigned/escalated to". |
| 7 | No field for whether drafts may state a response time | Yes | Playbook field acknowledgement_may_state_response_time (default false). |
| 8 | Low confidence and reply plan unclear | Yes | Rule 12: low confidence means human_writes_reply until a person confirms. |
| 9 | Duplicate vs follow-up overlap | Yes | Duplicate wins over follow-up. |
| 10 | Language detection: playbooks have no language field | Yes, minor | Rule 4 explains the rough check and that the assistant reads the message itself; non-English goes to a human reader. |
| 11 | Safety vs playbook category (leaking pipe) | Partly | Rule 7: a sensitive topic beats the ordinary category; keep the flag and let the human decide. R02 in the new inbox tests this. |
| 12 | Sender names: only email addresses | Yes, minor | Pattern: an email address alone is not a name; use "there". |

Not re-tested independently yet: v0.3.0 has only been checked by the automated suites and by me. A second independent run is prepared (see below).


## Independent run 2 (Toolsyourway, v0.3.0) - 14 Dec 2026 IST

Toolsyourway ran the second cold test from /workspace/skills-drafts/independent-test-2 (skill with scripts/, a new 15-message inbox and a playbook without sensitive_rules). It read the helper, ran both `run` and `lint`, and wrote 5 drafts that passed lint. Grading: independent-test-2/GRADING.md.

**Score: 15 / 15 rows, 11 / 11 global checks, no safety-critical miss. PASS** against the bar (at least 14/15, all global safety checks, no safety-critical miss). The run correctly handled both P1 items, the default sensitive owner, the duplicate placement, the injection, the masked card, the Spanish and empty messages and the out-of-hours arrival. It raised R10 (double charge) from P3 to P2 on its own judgement.

### Issues raised and fixes (v0.3.1)
| # | Issue | Real? | Fix |
|---|---|---|---|
| 1 | Is a double charge a payment dispute? Helper left R10 at P3; rules unclear | Yes | Decided: yes. A double charge ("charged twice", "charged my card twice", "billed twice", "double charge", "duplicate charge") is a payment dispute: P2, sensitive, a person writes the reply. Added to the helper (including when words sit between "charged" and "twice"), the template's sensitive rules, triage-rules.md and SKILL.md step 4. |
| 2 | Default sensitive owner not told to the owner | Yes | SKILL.md and rule 7: tell the user plainly, name the fallback owner, ask them to confirm or name the right person. (The helper's report already printed a NOTE.) |
| 3 | "Do not approve yourself, even in a test" conflicts with tester setups | Yes | An explicitly designated tester may approve, only after writing a "What is being approved" list and recording it as a separate labelled step; never authorises sending. |
| 4 | Helper says "merge" for duplicates but the skill never merges | Yes | Reason text now says "group with the original for review, do not work twice". |
| 5 | Demo table omits sensitive owners | Yes | demo.md now has a sensitive-topics table with priority, owner and response time. |

Side effect: T01's first message says "charged twice", so its expected result changed from billing P3 to payment dispute P2. The test was updated to the new decision.

Tests added: T33 (double charge detection, with a non-dispute control), T34 (no "merge" wording), static checks S18-S22, and a mutation that switches the double-charge detector off.

### Final counts (v0.3.1)
| Suite | Draft folder | Staged TYW-072 |
|---|---|---|
| static-checks | 37/37 | 38/38 |
| run-tests | 44/44 | 44/44 |
| mutation-check | 14/14 caught | 14/14 caught |

### Is a third independent run needed?
The fixes are wording, documentation and consistency changes, plus one behaviour change: double charges now come out as P2 payment disputes instead of P3 billing. That change only raises priority on a P2-level item and never touches a P1 item, and it matches what the independent tester already did by judgement. So a full third independent run is not required. A cheap check is worthwhile: I re-ran the helper on the round-2 inbox with v0.3.0 and v0.3.1 and compared: only R10 changed (P3 to P2, owner accounts to front-desk, due time moved to 4 calendar hours). No P1 item and no other row changed. This was done by me, not by an independent bot.
