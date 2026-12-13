# Input and interpretation

week_start, week_end; tasks with id, title, status (done/open/blocked), optional completed_on, next_action and blocker

# Rules

Count wins only when a done task has a valid completed_on date inside the selected week. Keep undated or outside-period completions separate. Open and blocked tasks are current-state carryovers, not reconstructed historical states.

# Writing and review

Write a source-grounded review of wins, blockers and next actions. Quote or reference task IDs. Ask the buyer about missing next actions; do not turn suggestions into commitments or invent reasons for unfinished work.

# Scope

This is a review of supplied snapshots. It cannot reconstruct historical status, discover work, update a task app or notify an owner.

The helper validates top-level structure and flags invalid rows as defined by its result. Do not interpret an invalid record as a valid zero or silently drop it from the explanation. Keep all user-supplied facts distinct from suggestions.
To run the helper in a compatible host: node scripts/run.cjs INPUT.json. The assistant should prepare normalized JSON only after the buyer confirms the input mapping; customers can supply plain language or a table.
