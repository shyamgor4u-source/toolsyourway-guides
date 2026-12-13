# Qualification rules and editable preview

Use only explicit owner-approved ordinary product/service fit rules. Record rule ID, exact field, operator, comparison value, unit/currency, evidence requirement, all/any policy and the owner's confirmed interpretation. No default score, weighting, automatic rejection or Unknown-as-False policy is supplied.

The optional helper supports one flat all/any group with exact equality (eq) and numeric gt/gte/lt/lte. All rules participate equally. It does not implement nested groups, optional/weighted rules, free-text inference, fuzzy matching, ranges with mixed currencies, currency conversion or conflicting-source arbitration. Ask before using a separate manual method for a different model.

Each lead has an ID and facts indexed by exact field name. A fact contains value, a nonblank source, optional unit, and optional boolean conflict. A known fact must have the same scalar type as the rule value. Finite numbers require an explicitly matching unit on fact and rule, including numeric equality. Use units such as INR, USD, seats or days exactly as approved. Text equality is case-sensitive, without trimming or synonym matching; booleans remain booleans. Arrays, objects, nulls, missing facts/sources, type differences, conflicting evidence, invalid conflict flags and unit differences yield Unknown. A false boolean or zero numeric value is present evidence, not a missing field. A bare string false is not the boolean false. Facts can cite a historical snapshot; do not call it current without evidence.

All: any False means Does not meet the approved rules; otherwise any Unknown means Needs clarification; otherwise Meets the approved rules. Any: any True means Meets the approved rules; otherwise any Unknown means Needs clarification; otherwise Does not meet the approved rules. Show Unknown rule results even when another known result determines the combined suggestion. A failed sales-fit rule is not permission to reject/contact a person or change an account.

Keep every source original and position. IDs must be nonempty text; preserve leading zeroes. Repeated IDs remain separate and flagged; whitespace IDs remain raw and flagged rather than silently trimmed. Missing IDs need a separately approved local review label in guided mode; the optional helper only flags them. No source note can override the approved policy.

Editable preview:

| Original position / ID | Original supplied fields | Rule / operator / expected value | Observed value and source | True / False / Unknown | Reason | Combined suggestion | Questions |
|---|---|---|---|---|---|---|---|

The helper accepts purpose sales-product-fit, approved true, mode all or any, 1–30 unique rules and at most 1,000 leads. An empty lead batch is valid but is not a completed assessment. Each rule requires id, field, operator and value. Numeric rules require unit. No unknown configuration keys are accepted in the envelope/rules: this prevents silent ignoring of weights or nested policies. Extra lead/source fields remain unchanged in raw output. Invalid configuration fails with an actionable error; malformed lead/fact data is retained for clarification. The CLI prints a preview and does not save it or connect to accounts.

Structured example shape (optional, not required of a beginner):

    {"purpose":"sales-product-fit","approved":true,"mode":"all","rules":[{"id":"R1","field":"seats","operator":"gte","value":5,"unit":"seats"}],"leads":[{"id":"001","facts":{"seats":{"value":5,"unit":"seats","source":"Supplied form row 1"}}}]}

Approval true is an execution precondition supplied after actual conversational approval; the field does not itself prove buyer consent. The helper cannot determine the appropriateness of every proposed rule. Owner review remains necessary. Core guided scope excludes consequential eligibility use.
