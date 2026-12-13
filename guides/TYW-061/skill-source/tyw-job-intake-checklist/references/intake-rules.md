# Intake rules
## Suggested fields for buyer selection
Role title, business need/outcomes, responsibilities, essential job-related skills versus preferences, hiring manager, work arrangement/location, employment type, headcount, compensation amount/currency/pay period, approval record/authority, proposed start date, and interview/review process. Ask which fields apply; do not present this as a mandatory company policy.
Natural-language notes are acceptable. Keep all original wording and extras privately; interpreted values belong in a separate checklist. Record incomplete requests rather than inventing facts.

## Administrative meaning
"Supplied" means present in the snapshot, not independently true or approved. A source link is not opened automatically. An owner name is not an assignment, a date is not a booking, a budget is not spend authority, and a checklist is not permission to open a job.
Quote the exact supplied wording supporting an approval/state claim. Preserve "pending", "proposed", "not yet approved", must-have/nice-to-have distinctions and conditions. Missing units/approval context stay questions. Do not resolve conflicting sources or duplicate IDs silently.
If no interpretable role request is supplied, ask for notes before producing a role-specific checklist. Do not draft a job description or broaden scope into candidate selection.

## Optional structured checker
Envelope must contain exactly purpose="job-intake-checklist",approved=true,criteria=[...],roles=[...].
criteria:1..50 unique trimmed non-placeholder {id,label} pairs chosen and approved by the buyer. These are selected fields, not universal requirements.
roles:0..1000 supplied occurrences. Each role has id and fields; fields map criterion IDs to {value,source}. Other keys/extras remain private.
Supplied nonempty values can be strings, finite numbers (including0), booleans (includingfalse), arrays or objects. Every nested component must be populated; null/empty objects/arrays, blank strings, placeholder/pending words and depth>8 remain unresolved. Structure checks do not prove meaningful business content.
A field with not_applicable=true needs reason,approved_by,source and no populated value. This records a supplied N/A decision, not verified authority. A contradictory populated value+N/A is unresolved. Text N/A alone is not an exemption.
Each role requires a unique trimmed id and a fields object. All duplicate trimmed IDs are held; padded/placeholder/missing IDs and malformed roles are held without dropping originals. Unlike the manual route, the checker withholds field conclusions for held roles and asks for corrected identity/structure.
Each criterion row for a valid role is either Supplied/unverified, Supplied N/A/unverified or Unresolved, with a source and question. Every checklist/private row needs human review. Raw originals and extras stay private; never treat checker counts as a pass score or opening approval.
Unknown envelope keys, missing approval/purpose, invalid/duplicate criteria, nonarray roles or limits stop the whole preview. CLI input max5MB. No network, candidate judgment or account writes.
