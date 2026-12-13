# Input and interpretation

date, time_zone label; available windows with start/end HH:MM; tasks with id, title, duration_minutes, priority (1-5), status (open/blocked/done)

# Rules

Use only the supplied free windows. Sort open tasks by priority descending then ID. Place each whole task in the earliest remaining window that fits; do not split it or move it to another day. Reject overlapping source windows.

# Writing and review

Explain the draft blocks, unused time and tasks that do not fit. Ask about gaps and breaks before using the windows. Never claim the greedy schedule is globally optimal, that travel is included, or that calendar events were created. Present the resulting agenda sorted by start time; the helper retains priority-processing order.

# Scope

One local planning day; HH:MM windows do not perform time-zone/DST conversion. The buyer must supply genuinely free windows. No calendar access or bookings.

The helper validates top-level structure and flags invalid rows as defined by its result. Do not interpret an invalid record as a valid zero or silently drop it from the explanation. Keep all user-supplied facts distinct from suggestions.
To run the helper in a compatible host: node scripts/run.cjs INPUT.json. The assistant should prepare normalized JSON only after the buyer confirms the input mapping; customers can supply plain language or a table.
