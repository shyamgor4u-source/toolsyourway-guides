# Routing rules and editable preview

Record the exact roster (unique text ID, display name, recorded availability true/false/null and nonblank source) and the owner's rules. Keep all rule and availability sources as supplied snapshots, not independently verified current facts. Do not invent owner access rights, consent, capacity or working hours.

The optional helper supports one explicit precedence policy: smaller numeric priority wins; each rule uses all of its exact-equality conditions; any ambiguity or potentially decisive Unknown needs review. This policy must be confirmed by the owner. Other models, nested groups, weighted scores, fuzzy territory matching, rotation, live workload, geography inference and external lookups are not implemented.

Rules have unique unpadded text id, nonnegative safe-integer priority, owner_id referencing the roster, and 1–10 conditions. A condition uses an exact unpadded field name and a text or boolean value. At most one condition per field per rule. All conditions participate equally. A supplied fact is {value,source,conflict?}; source must be nonblank text. A known value must have the same type as the condition. Strings are case-sensitive with whitespace retained. False and the empty string are present values, not missing. Null, missing source, numeric or complex values, unresolved conflict or an invalid conflict flag yield Unknown. Do not coerce the text false to boolean false or normalize a value silently.

For one rule: any False makes it False, otherwise any Unknown makes it Unknown, otherwise True. Keep individual Unknowns visible even when another condition makes the rule False.

Across rules: find the smallest priority among True rules. If any Unknown rule has that priority or a smaller number, keep Needs review because it could affect the winner. If multiple True rules share the best priority, keep Needs review even if they name the same owner; ask the owner to clarify precedence rather than silently breaking ties. Lower-priority Unknowns do not block a unique known winner but stay visible in its trace. If the decisive owner is unavailable or availability Unknown, keep Needs review with no proposed owner; do not silently skip to another rule or fallback.

Fallback is optional and must be explicitly approved. Use it only when every rule is False, no rule is Unknown and the fallback owner is recorded available. With no matching rule and any Unknown, keep Needs review. If every rule is False and no fallback is configured, leave Unrouted. If fallback is unavailable/Unknown, keep Needs review. An empty rule list is rejected to avoid accidental blanket fallback.

Every input row remains separate, including duplicate, missing or malformed lead IDs. Helper flags do not create identifiers. In manual mode propose local position labels and get confirmation when needed. A proposed owner on a duplicate-ID row is a preview only; reconcile identity before any future write. No preview reserves capacity or confirms access.

Editable output:

| Original position / lead ID | Exact supplied facts and sources | Rule conditions / True-False-Unknown evidence | Decisive priority or gap | Owner snapshot | Proposed owner or Needs review / Unrouted | Questions |
|---|---|---|---|---|---|---|

Optional structured envelope: purpose sales-owner-preview; approved true after real conversational approval; owners (1–100), rules (1–100), leads (0–1000), and optional fallback_owner_id. Owner keys are id,name,available,source. Rule keys are id,priority,owner_id,conditions. Condition keys are field,value. Unknown configuration keys are rejected, not silently ignored. Lead/source extras are preserved in raw output. Configuration errors stop with an actionable error; malformed lead/fact rows are preserved for review. The CLI reads one approved JSON file and prints a preview without saving or making network calls. The approved flag is a precondition, not proof that consent happened.
