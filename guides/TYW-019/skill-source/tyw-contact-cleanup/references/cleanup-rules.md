# Conservative cleanup rules and editable preview

## Preserve before comparing

Keep exact original ID, name, email, phone, company and source notes. Proposed display cleanup is a separate field and needs an approved policy. Do not overwrite spelling, accents, initials, leading zeroes, legal company suffixes or name order. If the buyer approves trimming ordinary surrounding whitespace, show the proposed value and reason; do not call the original corrupted or silently normalise other Unicode characters.

Missing fields stay Unknown or blank as supplied. Two conflicting originals with the same ID remain separate, traceable records until the buyer resolves them. A source position can distinguish them for review without pretending to be a newly assigned contact ID. An ID such as 007 must not be silently converted to 7.

## Email comparison policy

For an unambiguous simple address, an approved comparison key may lowercase the domain while preserving the local-part exactly. Keep the original address in all cases. This conservative distinction is informed by [RFC 5321 section 2.4](https://www.rfc-editor.org/info/rfc5321/): local-part case has mailbox-specific meaning, whereas domain comparison is case-insensitive. This policy is not a deliverability test.

Do not strip plus tags or dots, fold local-part case, transliterate characters or infer provider-specific alias equivalence by default. Alex@example.invalid and alex@example.invalid keep different keys; sales+east@example.invalid is not collapsed into sales@example.invalid. Quoted local-parts, display-name wrappers, international forms or multiple-looking separators require review rather than a guessed parse or a blanket invalid label. A basic shape concern is not proof that mail cannot be delivered.

## Candidate groups

- Matching approved comparison keys: Same-address candidate, not Same person. Different names may share an inbox.
- Similar names or companies: Possible related records; exact differences and uncertainty remain visible. Do not select a canonical legal entity or person without buyer confirmation.
- Local-part case, plus-tag or dot variants: Similar-looking addresses requiring provider/context confirmation; no automatic equivalence.
- Phone similarity: a review hint only. Preserve full source text, country-code uncertainty, leading zeroes and extensions. Do not strip an extension to force a match or assume a country from the buyer's location.

Do not delete a sparse record or merge inconsistent values to make a cleaner-looking table. Surface conflicts with their sources. No identity, ownership, address validity, reachability or permission to contact is verified.

## Editable outputs

| Original ID/source position | Exact original fields | Proposed display change / comparison key | Reason | Unresolved issue |
|---|---|---|---|---|
| preserved value | name, email, phone, company | separate proposal or None | approved rule | exact question |

| Candidate group | Original IDs/positions | Evidence | Why equivalence is not established | Buyer decision needed |
|---|---|---|---|---|
| local review label | original references | observed similarity | shared inbox / conflicting fields / unknown provider or locale | review only |

Reconcile every original once in the preview/clarification inventory. Candidate-group memberships do not increase input count. Approved preview means the proposal is reviewed; it does not mean any address book was changed.

For a requested CSV export, quote/escape fields correctly and agree destination-specific text handling for formula-like values. Preserve a traceable original and document any transformation. Do not claim a saved or imported file unless an actual approved tool result supports it.
