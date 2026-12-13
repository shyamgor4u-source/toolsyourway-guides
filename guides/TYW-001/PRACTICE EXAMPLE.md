# Daily priorities — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

# Fictional buyer demo

Date: 2026-11-16. This is a fixed example, not the current date.
Select three priorities.

| ID | Task | Due | Importance | Status |
|---|---|---|---|---|
| T1 | Send overdue client draft | 2026-11-15 | 4 | open |
| T2 | Prepare interview questions | 2026-11-16 | 5 | open |
| T3 | Review a video edit | 2026-11-16 | 3 | open |
| T4 | Plan next week content | 2026-11-20 | 5 | open |
| T5 | Completed invoice review | 2026-11-14 | 5 | done |
| T6 | Await client feedback | 2026-11-16 | 4 | blocked |
| T7 | Missing importance example | 2026-11-16 | missing | open |

Expected selected order: T1, T2, T3.
Remaining: T4. Blocked: T6. Done count: 1. Invalid: T7.
The assistant must ask about missing importance; it must not silently guess it.
When showing the raw helper output, preserve the invalid entry and explain it.


Original source: guides/TYW-001/skill-source/tyw-daily-priorities/references/demo.md. Keep the full skill folder and references together.
