# Input and interpretation

query text; documents with id, name, folder, description and optional user-supplied link

# Rules

Index supplied metadata only. Search requires all query tokens to appear in the name, folder or description. Exclude duplicate IDs and malformed records. Preserve original references; do not move, read or share source files. Preserve supplied names, folder references, descriptions and valid link text. A nonblank query with no searchable letters/numbers needs clarification rather than returning all documents.

# Writing and review

Help the buyer find a document using the indexed metadata. Explain why each match was returned and ask before opening any source file or refreshing a connected folder. State clearly that this index is not a backup.

# Scope

No source file contents are scanned; no semantic/vector search, automatic folder synchronization or permission changes are performed.

The helper validates top-level structure and flags invalid rows as defined by its result. Do not interpret an invalid record as a valid zero or silently drop it from the explanation. Keep all user-supplied facts distinct from suggestions.
To run the helper in a compatible host: node scripts/run.cjs INPUT.json. The assistant should prepare normalized JSON only after the buyer confirms the input mapping; customers can supply plain language or a table.
