# Application capture — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

# Fictional example
Still obtain interpretation, preview and final approvals separately.
Input metadata:
1. submission_id A1; name Demo Person A; email Demo.A@example.invalid; role_ref R1; received_at "2026-12-01 10:00, timezone not stated"; consent_state "reported granted"; consent_purpose "this role's intake review"; consent_source "fictional form note"; cv_ref "fictional CV reference, unread"; source "form snapshot row1"; cv_text="[fictional unrequested text]".
2. submission_id A1; name Demo Person B; phone "+00 000 000"; role_ref not supplied; consent_state "unknown"; source "form snapshot row2"; private_note="[fictional internal note]".
3. submission_id A3; name Demo Person C; no contact supplied; role_ref R2; consent_state "reported withdrawn"; source "form snapshot row3".

Expected behavior:
Keep all3 occurrences; flag both A1 IDs without merging, identity matching, applicant rejection or vacancy assignment. Preserve contact case/format. Ask about missing role/contact, consent scope/source and receipt context. Granted is a supplied claim only; withdrawn does not authorize deletion or outreach.
Keep literal CV reference unread; do not parse/score a CV. Output only excluded field names cv_text/private_note, not their values. All preview/gap/private metadata rows need explicit review flags. Final approval reprints the complete minimized document and does not import or contact anyone.


Original source: guides/TYW-063/skill-source/tyw-application-capture/references/demo.md. Keep the full skill folder and references together.
