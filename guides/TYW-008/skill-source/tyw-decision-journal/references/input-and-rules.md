# Input and interpretation

today; decisions with id, question, options (two or more), assumptions, review_on and optional chosen_option

# Rules

Build structured decision records without choosing for the buyer. A chosen option must be in the supplied option list. Reviews on or before today enter the review queue; incomplete assumptions remain visible as a clarification request.

# Writing and review

Separate options, assumptions, known evidence and follow-up questions. Ask about the buyer’s decision criteria before offering comparisons. Treat any recommendation as a proposal and ask before recording a final choice or saving a journal.

# Scope

No autonomous decision, external research, persistent memory or future notification is performed. High-stakes decisions require appropriate human review.

The helper validates top-level structure and flags invalid rows as defined by its result. Do not interpret an invalid record as a valid zero or silently drop it from the explanation. Keep all user-supplied facts distinct from suggestions.
To run the helper in a compatible host: node scripts/run.cjs INPUT.json. The assistant should prepare normalized JSON only after the buyer confirms the input mapping; customers can supply plain language or a table.
