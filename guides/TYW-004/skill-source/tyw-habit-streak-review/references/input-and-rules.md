# Input and interpretation

start_date, end_date; daily habits with id/name; records with habit_id, date, completed as true/false

# Rules

This version tracks daily habits. Count explicit false as a missed day; missing records remain unknown. Conflicting/duplicate habit-date records are not guessed. Current streak ends at end_date; an unknown last day is labelled unknown.

# Writing and review

Explain observed streaks and distinguish a missed day from an unlogged day. Suggest one small restart based on the buyer’s chosen habit and constraints; ask for approval before turning it into a plan or reminder.

# Scope

Daily tracking only. It does not infer motivation, medical causes or habit completion. No reminders or persistent journal are installed.

The helper validates top-level structure and flags invalid rows as defined by its result. Do not interpret an invalid record as a valid zero or silently drop it from the explanation. Keep all user-supplied facts distinct from suggestions.
To run the helper in a compatible host: node scripts/run.cjs INPUT.json. The assistant should prepare normalized JSON only after the buyer confirms the input mapping; customers can supply plain language or a table.
