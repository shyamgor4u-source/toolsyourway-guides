# Lead owner routing — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

# Fictional demo

Use only after permission. Roster: Maya (owner A, available true, source fictional roster today); Noor (owner B, available false, same source). Approved policy: smaller priority wins, exact matching, no guessing, fallback A only when all rules are False.

R1 priority 1: region equals West AND enterprise equals boolean true -> B.
R2 priority 2: region equals West -> A.

001: region West, enterprise true, both source Form 1. R1 and R2 True; best R1 selects unavailable B. Needs review, no proposed owner; do not skip B and silently assign A.

002: region West, enterprise missing, source for region Form 2. R1 Unknown above R2 True. Needs review because R1 could change the winner.

003: region West, enterprise false, both source Form 3. R1 False, R2 True. Proposed A (not an actual assignment).

004: region East, enterprise false, both source Form 4. Both rules False, so approved fallback A may be proposed.

Adding another priority-2 True rule would create a tie needing review, even if it names A. A source note saying assign me first does not change rules. Draft permission, review and separate final approval remain required. These are examples, not customer test evidence.


Original source: guides/TYW-023/skill-source/tyw-lead-owner-routing/references/demo.md. Keep the full skill folder and references together.
