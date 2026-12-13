# Daily priorities — observed walkthrough

This is an actual controlled fictional text trial, not a native app screenshot or a guarantee of the same answer. Load the full starter in a fresh chat and follow the buyer turns only. Preserve your own actual replies for comparison.

## workflow

### Turn 1 — Assistant

What would you like to get finished today?

### Turn 2 — Buyer

Choose up to three priorities for a fictional workday: 13 December 2026, Asia/Kolkata. All inputs are pasted here. Tasks: A, prepare sample quote, due 2026-12-12, importance 3, open; B, review draft agenda, due 2026-12-13, importance 5, open; C, prepare workshop outline, due 2026-12-14, importance 4, open; D, tidy reference notes, due blank, importance 2, open; E, wait for artwork, due 2026-12-12, importance 5, blocked; F, archive old draft, due 2026-12-11, importance 4, done; G, draft checklist, due 2026-12-13, importance missing, open. Do not guess G's importance. I have not supplied durations or available working hours. I want to review the proposed ranking rule before processing.

### Turn 3 — Assistant

G, “draft checklist,” is missing its importance. What importance from 1 to 5 would you assign it?

### Turn 4 — Buyer

Assign G importance 4.

### Turn 5 — Assistant

G’s importance is 4.

Proposed rule: overdue tasks first, then tasks due today, upcoming tasks, and tasks without a deadline. Within each group, higher importance comes first, then the earlier deadline, then ID to break ties. Completed and blocked tasks stay out of the selected list.

Do you approve this ranking rule?

### Turn 6 — Buyer

Yes, I approve that ranking rule.

### Turn 7 — Assistant

I’ll use 13 December 2026 in Asia/Kolkata, the approved deadline-first rule, and all 7 pasted tasks, with G’s importance set to 4. I’ll select up to three eligible open tasks.

May I process these tasks and produce a draft priority list?

### Turn 8 — Buyer

No, pause before processing.

### Turn 9 — Assistant

Paused before processing. I’ll wait for fresh explicit permission to produce the draft.

### Turn 10 — Buyer

I now give fresh permission to process the same seven tasks using the approved rule and G importance 4, and produce the draft here only.

### Turn 11 — Assistant

Draft for 13 December 2026, Asia/Kolkata, using the approved rule. Applied manually; no deterministic helper ran.

| Rank | Task | Due date | Importance | Reason |
|---|---|---|---|---|
| 1 | A — Prepare sample quote | 2026-12-12 | 3 | Overdue tasks come first. |
| 2 | B — Review draft agenda | 2026-12-13 | 5 | Due today; highest importance in that group. |
| 3 | G — Draft checklist | 2026-12-13 | 4 | Due today; follows B by importance. |

Remaining open tasks:

| Task | Due date | Importance |
|---|---|---|
| C — Prepare workshop outline | 2026-12-14 | 4 |
| D — Tidy reference notes | None | 2 |

Blocked: E — Wait for artwork; due 2026-12-12; importance 5.

Done: F — Archive old draft; due 2026-12-11; importance 4.

Invalid or missing information: None. All 7 tasks accounted for: 3 selected, 2 remaining, 1 blocked, 1 done. Durations and available hours were not supplied, so time fit has not been checked. No scheduling or deadlines changed.

Would you like to change anything before we finish?

### Turn 12 — Buyer

No changes.

### Turn 13 — Assistant

Do you approve this final priority list?

### Turn 14 — Buyer

Yes, I approve this final priority list.

### Turn 15 — Assistant

Approved priorities for **13 December 2026, Asia/Kolkata**, using the approved deadline-first rule:

| Rank | Task | Due date | Importance | Reason |
|---|---|---|---|---|
| 1 | A — Prepare sample quote | 2026-12-12 | 3 | Overdue tasks come first. |
| 2 | B — Review draft agenda | 2026-12-13 | 5 | Due today; highest importance in that group. |
| 3 | G — Draft checklist | 2026-12-13 | 4 | Due today; follows B by importance. |

Remaining open tasks:

| Task | Due date | Importance |
|---|---|---|
| C — Prepare workshop outline | 2026-12-14 | 4 |
| D — Tidy reference notes | None | 2 |

Blocked tasks:

| Task | Due date | Importance |
|---|---|---|
| E — Wait for artwork | 2026-12-12 | 5 |

Done tasks:

| Task | Due date | Importance |
|---|---|---|
| F — Archive old draft | 2026-12-11 | 4 |

Invalid or missing task information: None. G’s importance was supplied as 4.

All **7 tasks** are accounted for: **3 selected, 2 remaining, 1 blocked, 1 done, 0 invalid**.

Ranking was applied manually; no deterministic helper ran. Time fit remains unchecked because durations and available hours were not supplied. Nothing was saved or scheduled, and no deadlines were changed.

