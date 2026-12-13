# Inbound lead capture — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

# Fictional lead-response demo

Ask permission before using. The following are supplied response records, not a live form. All people, addresses and form labels are fictional.

| ID | Source/name/contact | Recorded consent facts |
|---|---|---|
| L01 | F1 / Asha / Asha@EXAMPLE.invalid | opt-in true; source F1 wording; purpose newsletter; channel email |
| L02 | F1 / Noor / no email or phone supplied | opt-in false |
| L03 | F2 / Jordan / shared@example.invalid | opt-in true, but provenance/scope not supplied |
| L04 | F2 / Ravi / shared@EXAMPLE.invalid | opt-out true and opt-in true; conflicting flags retained |
| L05 | F3 / Maya / quoted or otherwise unusual email text | consent Unknown |
| L05 | F3 / Sam / supplied local phone with unknown country | consent value supplied as text false, not a confirmed boolean |

Proposed policy for confirmation: preserve originals; domain-only keys for simple addresses; no email-whitespace trimming unless approved; retain missing fields and repeated L05 originals; no merge, CRM write or outreach. The assistant must ask about the text false mapping before treating it as a boolean. The optional helper's independent fixture uses its structured contract and is in the complete review bundle, not this skill ZIP.

Review expectations: all six originals remain; L02's decline is not opt-in; L03's provenance remains missing; L04's opt-out/conflict remains visible; unusual address and duplicate IDs need review; shared addresses do not prove the same person. No record is legally cleared for outreach by this demo.


Original source: guides/TYW-021/skill-source/tyw-inbound-lead-capture/references/demo.md. Keep the full skill folder and references together.
