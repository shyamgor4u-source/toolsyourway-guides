# Fictional practice
Illustrative reference arithmetic, not runtime proof.
S1: As-of 2026-12-09T10:00+05:30. All timestamps have explicit +05:30 offset. Duration30 minutes, pre-buffer5, post-buffer5. Count exact identical record-ID repeats once with all locators; no precedence for conflicts.
C1: Case CASE-A, role ROLE-1, candidate CAND-A. Required participants CAND-A and INT-X. Role ready and current candidate scheduling permission for this role explicitly confirmed.
C2: Case CASE-B, role ROLE-1, candidate CAND-B. Required participants CAND-B and INT-X. Role ready and current candidate scheduling permission for this role explicitly confirmed.
W1: CASE-A CAND-A window2026-12-10T09:55+05:30 to2026-12-10T11:00+05:30.
W2: CASE-A INT-X window2026-12-10T09:55+05:30 to2026-12-10T11:00+05:30.
W3: CASE-B CAND-B window2026-12-10T09:55+05:30 to2026-12-10T11:00+05:30.
W4: CASE-B INT-X window2026-12-10T09:55+05:30 to2026-12-10T11:00+05:30.
P1: CASE-A interview2026-12-10T10:00+05:30 to2026-12-10T10:30+05:30.
P2: CASE-B interview2026-12-10T10:20+05:30 to2026-12-10T10:50+05:30.
After Planner/Checker permissions, both proposals fit individually: P1 occupied09:55-10:35, P2 occupied10:15-10:55, same date/offset. P1/P2 share INT-X and overlap from10:15 to10:35, so they cannot both be used simultaneously. Keep both unreserved alternatives and the conflict. No automated choice or booking. Reviewer permission and final approval are still separate.
