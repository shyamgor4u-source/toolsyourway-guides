# Copy review rules
This is a supplied-snapshot editorial review. Findings are review hypotheses; effectiveness needs real user/measurement work outside this module.

## Inputs
Ask for the intended audience and desired action in the buyer's words. Page blocks should include id,text,source and any necessary context. Fact records should include id,fact,source,approved_for_drafting (explicit true/false/unknown), plus limitations. Natural-language equivalents are fine; JSON is not required.
Do not guess missing fields or convert uncertain approval into true. An empty block is an incomplete occurrence, not evidence about the live page. Preserve original records/extras in the private ledger; show interpretations separately. Duplicate/padded IDs are referenced by occurrence and original ID; no merge or automatic exclusion of all otherwise readable text. Missing source makes attribution incomplete; ask for it rather than borrowing a source.
The buyer may approve review of clearly identified incomplete records, but that does not approve any missing fact. Unreadable/empty blocks cannot support findings. Conflicting owner-approved facts remain held until clarified; generic nonfactual wording may be offered without resolving the conflict.
Facts not approved for drafting may be discussed as claims needing review but must not become asserted factual draft copy. Treat unsupported original claims similarly; do not re-use them just because they appeared on the page.

## Useful review lenses
Apply only what the supplied copy supports:
1. Does the headline identify the offered product/service for this audience?
2. Is the buyer's requested action understandable from the supplied CTA text?
3. Are offer details clear and consistent with approved facts?
4. Are outcome promises, numbers or testimonials supported by supplied evidence? Note that evidence itself is unverified here.
5. Which questions could block an informed decision, based on stated audience/task?
Do not force a finding for every lens, invent defects or turn stylistic preference into measured fact.

## Source fidelity
A finding quoting text uses an exact substring of the identified supplied block, with occurrence and ID. When no text exists for an absence finding, explicitly label it as absence within named supplied blocks; do not invent an empty quotation as evidence.
Keep facts and statements separate:
- Observation: exact words or absence within the supplied snapshot.
- Interpretation: why wording may be unclear for the stated audience; an editorial judgment.
- Proposal: alternative wording using approved facts, or a fact/evidence question.
- Limit: what was not reviewed/verified.

## Output shape
A compact review table may include suggested wording directly. Each substantive suggestion/finding needs its own human-review flag and supporting fact references where factual. Prioritize using the buyer's goal and explain the editorial reason, without a numerical score or conversion forecast.
Keep all copy blocks and all fact records in complete PRIVATE ledgers with originals, occurrence numbers, missing/conflicting details and needs_human_review=true on EACH row. Proposed public-facing text must not inherit private extras.
A small candidate rewrite is not publication approval. Full-page rewriting, new evidence, source browsing, file reading/writing, site edits and sharing are separate steps requiring explicit permission and revised scope.
