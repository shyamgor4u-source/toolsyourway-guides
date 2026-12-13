# Contact cleanup — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

# Fictional contact-cleanup demo

Ask permission before using. These are supplied text records only; no mailbox, phone or real person is available for verification.

| ID | Name | Email | Phone | Company |
|---|---|---|---|---|
| 007 | Asha Rao | Asha@EXAMPLE.invalid | 020 555 0100 ext 12 | Example Studio |
| 008 | Asha Rao | asha@example.invalid | Unknown | Example Studio Ltd |
| 009 | Team East | sales+east@example.invalid | Unknown | Example Studio |
| 010 | Team Sales | sales@example.invalid | Unknown | Example Studio |
| 011 | Jordan | shared@EXAMPLE.invalid | Unknown | Example Unit |
| 012 | Noor | shared@example.invalid | Unknown | Example Unit |

Proposed policy for buyer confirmation: preserve originals; create comparison keys by lowercasing an unambiguous email domain only; no phone reformatting, plus/dot stripping, company renaming, merges or account changes.

Expected boundaries: 007 remains 007 and keeps Asha local-part case; 007/008 can be flagged as similar-looking, not assumed equivalent; 009/010 remain distinct keys; 011/012 can be a same-address candidate but not a proven same person; the phone extension and unknown country remain visible. All six originals remain accounted for. No address validity or deliverability claim is established by this example.


Original source: guides/TYW-019/skill-source/tyw-contact-cleanup/references/demo.md. Keep the full skill folder and references together.
