# Lead-record preparation rules

## Preserve and map

Keep every original field, submission ID and source position. Proposed cleaned/comparison values are separate. Do not convert leading-zero IDs into numbers or silently trim IDs. Different records with the same submission ID remain separate and flagged. Missing IDs can receive proposed local labels only after buyer confirmation; unresolved originals remain in the inventory.

Confirm the form's field meanings before mapping natural-language values. The optional helper accepts records with text fields id, source, name, email and phone; optional submitted_at remains as supplied. Consent is an optional object with marketing_opt_in and opt_out as true/false/null, and source, purpose and channels as recorded. This is an internal helper contract, not a format the buyer must write.

Missing name/source/contact information is a gap, not permission to fabricate it. A phone or email value being present does not establish usability. Preserve phone text and country/extension uncertainty. Do not infer personal attributes or company facts from a name or address.

## Contact comparisons

For an unambiguous simple ASCII address, preserve local-part case/dots/plus tags while lowercasing the domain in a separate comparison key. Keep original email text. Surrounding email whitespace can be trimmed only for a proposed comparison if the buyer approves that policy; it is never silently removed from the source. Complex, quoted, international or malformed-looking forms stay pending review rather than being certified invalid or deliverable. Do not make provider-specific alias assumptions.

Same-address candidates remain separate submissions. A repeated submission ID is a data conflict, not an instruction to delete or update a CRM record. No identity matching or live-write idempotency is established here.

## Recorded consent status

- Explicit opt_out true remains Recorded opt-out, even if another flag says opt-in; flag conflicting facts for review.
- Explicit marketing_opt_in false remains Recorded decline. A negative flag must not become opt-in because it is nonempty text.
- A true opt-in flag with recorded source, purpose and nonempty channel list can be labelled Recorded opt-in with scope, not Permission verified.
- A true flag with incomplete provenance stays Opt-in flag; incomplete provenance. Show what is missing.
- Absent, null or unrecognised consent fields stay Unknown/Needs clarification. Do not infer consent from submitting a form, being a customer, having an address or appearing in a purchased/exported list.

These are source-record labels, not legal advice or an outreach decision. Do not claim that any consent label meets current law, authorizes every channel/purpose or establishes retention rights. An opt-out must stay visible in any proposed downstream handoff; no contact action occurs in this core.

## Editable preview

| Submission ID/position | Exact source/contact values | Proposed comparison key | Recorded consent status and scope | Missing/review flags | Owner question |
|---|---|---|---|---|---|
| source value or unresolved | source/form, name, email, phone, time | separate proposal / None | recorded only / Unknown | exact gaps/conflicts | exact question |

Add an original-count reconciliation and same-address candidate groups. A Prepared for owner review label means no input-quality flags were found under these limited rules; it does not mean captured live, imported, contactable, legally cleared or accepted by a CRM. Saving/exporting is a separate approved action, with destination-specific handling of formula-like spreadsheet values and a traceable original.
