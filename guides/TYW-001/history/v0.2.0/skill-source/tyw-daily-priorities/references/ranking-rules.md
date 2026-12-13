# Default ranking contract

Input: today as YYYY-MM-DD, limit as an integer from 1 to 10, and tasks.
Each task: unique nonempty id, nonempty title, importance as integer 1 to 5,
status open/done/blocked, and due as a real YYYY-MM-DD date or blank.

Reject an invalid top-level input or today date. Flag invalid rows individually.
Exclude both records when trimmed IDs collide; ask the buyer to resolve them.
Normalize status case and surrounding whitespace. Do not coerce importance strings
or infer deadlines inside the helper. Normalize conversational data only with the
buyer's confirmation before execution.

Order eligible open tasks by:
1. Deadline group: overdue, today, upcoming, undated.
2. Descending importance inside that group.
3. Ascending due date.
4. Ascending ID, for a deterministic tie break.

Return selected (up to limit), remaining, blocked, invalid and counts.
Completed tasks contribute to the done count. Counts reconcile to input count.
Keep invalid data visible; do not produce an apparently successful zero when
required top-level inputs are unavailable.

The helper uses an explicit date and performs no network calls or account writes.
It reads a provided JSON input file and prints its result. It does not edit that file.
