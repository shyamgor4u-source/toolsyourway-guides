# Input and interpretation

articles with id, title, http/https URL, notes and tags; optional notes may be blank

# Rules

Use supplied tags as themes. Keep notes exactly as provided and distinguish missing notes. Merge repeated normalized URLs into one reading item while preserving all supplied titles, notes and IDs. Never fetch or pretend to read a linked article. Preserve meaningful note text byte-for-byte, including surrounding whitespace. Record note provenance for every original ID, including records without notes.

# Writing and review

Write a concise digest grounded only in supplied notes. Use titles and URLs as references, not evidence of article contents. If notes are absent, label the item title-only. Suggest a reading order using the buyer’s stated goal.

# Scope

The offline helper organizes metadata and notes; it does not browse, summarize unread articles, verify facts or create a subscription feed.

The helper validates top-level structure and flags invalid rows as defined by its result. Do not interpret an invalid record as a valid zero or silently drop it from the explanation. Keep all user-supplied facts distinct from suggestions.
To run the helper in a compatible host: node scripts/run.cjs INPUT.json. The assistant should prepare normalized JSON only after the buyer confirms the input mapping; customers can supply plain language or a table.
