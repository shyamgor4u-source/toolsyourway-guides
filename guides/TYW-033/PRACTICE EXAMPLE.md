# Content calendar — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

# Fictional demo
Only when chosen.
Window2026-12-01 to2026-12-02; timezone Asia/Kolkata; available_assets: Logo.
Slots:
S-1 | 2026-12-01 | Mira | Email,Instagram | capacity_minutes30 | owner-note1
S-2 | 2026-12-02 | Mira | Email,Instagram | capacity_minutes20 | owner-note2
Content in approved order:
P-1 | Intro carousel | Mira | Instagram | effort20 | ready true | required_assets Logo | brief1
P-2 | Invite email | Mira | Email | effort10 | ready true | required_assets empty | brief2
P-3 | Product photo | Mira | Instagram | effort10 | ready true | required_assets Photo | brief3
Expected after interpretation AND separate preview permissions: P-1/P-2 proposed for S-1, consuming30 total across both channels, remaining0. P-3 retained unplaced because Photo is not supplied as available. S-2 remains20. No asset opened, post published, calendar event created or task assigned. All require human review; corrections followed by separate final approval.


Original source: guides/TYW-033/skill-source/tyw-content-calendar/references/demo.md. Keep the full skill folder and references together.
