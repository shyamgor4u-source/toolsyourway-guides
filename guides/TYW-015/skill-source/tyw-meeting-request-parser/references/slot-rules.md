# Slot extraction rules and editable table

## Read the proposal in context

Use supplied message order and explicit corrections. Preserve superseded or withdrawn options with their status and source rather than silently deleting them. If order or current context is unclear, ask which message is current. A quoted earlier date is not automatically a fresh proposal. A statement that someone confirmed a time is only Confirmed by source; it is not an invitation accepted by this assistant.

"Monday at 10 or 11" describes two possible times, both unresolved if the actual date, AM/PM or timezone is missing. "I cannot do Tuesday at 10; Wednesday at 2 works" contains a rejected option and a proposed alternative. Retain both with the correct status. Do not treat cannot as can. A time range such as 14:00–15:00 is one interval unless the source explicitly gives multiple options.

## Dates, timezones and duration

- Preserve exact source wording and provenance before normalising anything.
- Anchor tomorrow, next Friday and similar language to a confirmed source-message date/timezone, not the current chat date. Ask about the intended convention for next Friday if it matters.
- Numeric dates, missing years, invalid calendar dates and date/weekday disagreement need clarification. Do not choose the interpretation that happens to fit today.
- IST, CST and similar abbreviations can have multiple meanings. Ask for the intended region or explicit offset. Do not infer from a person's name or the buyer's location.
- A timezone region can change offset by date. A local time during a daylight-saving transition may be repeated or nonexistent; leave conversion unresolved without reliable date-specific verification.
- Start time alone does not supply end time or duration. Keep missing duration Unknown; no default 30 minutes.
- An explicit duration plus a resolved start allows a proposed end calculation, but label the calculation and get permission before using a tool. Do not claim the source supplied that end time.
- If source clock times are sufficient for the requested extraction, do not demand irrelevant data or a calendar login.

## Editable output template

| Slot ID | Source date/time wording | Interpreted date/time | Source timezone | Duration | Source status | Participants | Evidence | Missing details |
|---|---|---|---|---|---|---|---|---|
| buyer-confirmed local label | exact source wording | resolved value or Unknown | explicit value or Unknown | supplied value or Unknown | Proposed / Withdrawn / Confirmed by source / Unresolved | supplied names only | message ID and short quote | exact question |

Use one row per option and retain source order unless the buyer approves a sort. Show counts for current proposals, withdrawn options and unresolved options. Do not count an unresolved option as ready to book. A name is not an email address; a participant list is not verified availability.

## Expected scope

The output is a review summary, not a calendar event, an RSVP, a timezone service or an authoritative reconstruction of missing thread history. Do not open a source link and then imply it was part of the original supplied evidence without a separate approved read and actual result.
