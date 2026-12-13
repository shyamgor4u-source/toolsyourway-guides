# Input and interpretation

people with id, name and available_minutes; chores with id, title, minutes and allowed_person_ids

# Rules

Assign longer chores first. Among explicitly eligible people with remaining capacity, choose the smallest assigned/capacity ratio, then ID. Never exceed capacity or infer eligibility. Report unassigned chores. This is a reviewable greedy workload split, not a globally optimal timetable.

# Writing and review

Ask the buyer to confirm who can do each chore and each person’s available time. Explain workload totals and unassigned chores, and invite changes. Do not infer capability from age, gender or other personal traits, or send assignments to household members.

# Scope

Allocates workload minutes only; does not account for travel, overlapping appointments, equipment safety or legal/work suitability. Eligibility must be explicitly supplied.

The helper validates top-level structure and flags invalid rows as defined by its result. Do not interpret an invalid record as a valid zero or silently drop it from the explanation. Keep all user-supplied facts distinct from suggestions.
To run the helper in a compatible host: node scripts/run.cjs INPUT.json. The assistant should prepare normalized JSON only after the buyer confirms the input mapping; customers can supply plain language or a table.
