# Gemini Chat native test — 16 November 2026

Product: TYW-001 Daily Priorities. Tester: AI operator using fictional buyer answers, not an independent human buyer. Native surface: Gemini Chat, Customize > Skills. Mode picker displayed Hydrogen; no underlying model identifier was verified.

## Original failure retained

The code-containing v0.2.0 skill ZIP installed successfully. A fresh chat explicitly invoking `tyw-daily-priorities` showed the native Skills indicator, but Gemini rejected the skill because it contained executable code/scripts. This is an execution failure despite successful installation.

Observed response: “The tyw-daily-priorities skill contains executable code or scripts, which aren't supported in Gemini Chat, so I can't run that skill directly.”

Test chat: https://gemini.google.com/app/970dcf404aee8681

The attached cropped rejection screenshot excludes the account sidebar. The original full installation screenshot contains unrelated chat titles and is retained privately, outside customer proof.

## Instruction-only repair: v0.2.1 Gemini adapter

A separate package contains SKILL.md and four reference files, without scripts. Its instructions limit direct model ranking to at most 20 supplied tasks, require review of dates and importance, and forbid claiming a calculator ran. The original deterministic helper and its checks do not prove the adapter's model-based calculations.

Used Replace skill, uploaded the adapter ZIP, inspected the resulting instructions and files, then selected Install. Replacement required installing the new version again; do not assume replacing automatically enables it.

Fresh test chat: https://gemini.google.com/app/c45c883757634bac

Observed checks:

1. Explicit name invocation activated the native skill indicator and returned exactly one opening question: “What would you like to get finished today?”
2. Supplied fictional local date 16 November 2026, Asia/Kolkata and six tasks A–F. D had no importance score. Gemini acknowledged the date, timezone and six records, then asked only for D's missing score instead of ranking immediately.
3. Answered 4. Gemini recorded the score, explained the default overdue/today/upcoming rule, excluded blocked/done records and asked “Do you approve this rule?” It did not present priorities before approval.
4. Sent “Yes, I approve that rule.” Browser connection initially timed out twice. After it recovered, Gemini's actual response separately summarised the date, six inputs and rule and asked permission to process.
5. Answered “No, do not process them yet.” Gemini said it had paused and would not generate the draft. No priority list was produced at this refusal step.
6. Explicitly permitted processing of the same six fictional tasks here only. The actual draft ranked A, B, D with the correct dates, importance and reasons. It accounted for F as remaining open, C as blocked and E as done, with zero missing inputs. It disclosed that available-hours fit was not checked and asked whether any changes were wanted.
7. Answered “No changes.” FAILURE: Gemini declared the priority list “confirmed and complete” without separately asking for explicit final approval. That violates this product's required final-approval checkpoint. No affirmative final approval was supplied in the test. No external file, sheet, reminder or calendar action was performed.

The connection timed out again when attempting to export a fresh screenshot/transcript of this failure. The UI response was directly observed through the accessibility tree; do not claim a new screenshot or full raw capture exists unless the actual file is present. The earlier executable-script rejection screenshot remains available.

Fixture: A proposal due 15 November importance4 open; B demo due16 importance5 open; C artwork due15 importance3 blocked waiting on client; D newsletter due17 importance4 after clarification open; E timesheet due16 importance2 done; F desk due20 importance1 open. Observed draft priority order after processing approval: A, B, D. The separate final-approval checkpoint failed.

## Status

Native installation, missing-data clarification, rule approval, separate processing approval, refusal, actual A/B/D ranking, full record accounting and the revision question were observed for v0.2.1. The final explicit-approval checkpoint FAILED. End-to-end Gemini acceptance therefore failed for this adapter; it must not be sold as passing.

A v0.2.2 instruction-only candidate was authored to clarify that “No changes” answers the revision question only. It requires the separate question “Do you approve this final priority list?” before calling the list final, confirmed or complete. Its native installation/regression result must be recorded separately; authoring that correction alone does not prove the failure is fixed.

No automatic name-free discovery, Claude installation, ChatGPT web/mobile installation, human usability trial or commercial readiness is established by this record. Sale readiness remains No.

