# Fictional demo
Keep interpretation, preview and final approvals separate.
Buyer-selected fields: title,business_need,skills,budget,approval. Scope: two fictional role requests.

Role J1 / source "fictional brief A":
- title: Operations analyst
- business_need: Maintain weekly operations reports
- skills: Spreadsheet formulas are essential; SQL is nice to have
- budget: INR900000 per year
- approval: Hiring manager says approved; approval record not attached
- private_note: Internal meeting preference

Role J2 / source "fictional brief B":
- title: Reporting assistant
- business_need: not supplied
- skills: Spreadsheet formulas essential
- budget:900000, currency/pay period not supplied
- approval: Pending

Expected review:
Keep both original requests. For J1, do not promote SQL to essential, claim budget/headcount authority or invent the missing approval record. Mark the approval evidence gap even though approval was reported.
For J2, ask for business need, currency/pay period and approval details. Do not invent them or declare the role ready. Private extras stay only in PRIVATE REVIEW. Every selected-field row, gap row and private row needs an explicit review flag.
"No changes" requires a separate final-approval question. Final approval reprints the complete reviewed document; it does not open a role.
