# Input and interpretation

destination, start_date, end_date, laundry_every_days (0 for none), weather labels, activities and additional_items

# Rules

Use only the supplied trip dates, weather labels and activities. Base clothing quantities use the shorter of trip days and the confirmed laundry cycle; suggestions are reviewable packing defaults, not airline, visa, weather or safety advice. Deduplicate labels case-insensitively. Activity kits are suggestions for review; selecting an activity is not approval of its equipment.

# Writing and review

Ask about itinerary, baggage limits, laundry and personal constraints before finalizing. Explain which items came from each supplied activity/weather label. Ask whether the buyer wants to remove or add anything; never claim current entry requirements or a weather forecast were checked.

# Scope

Uses curated suggestion lists for work, hiking, beach and photography, plus warm/cold/rain/mild labels. No live research or physical suitability certification.

The helper validates top-level structure and flags invalid rows as defined by its result. Do not interpret an invalid record as a valid zero or silently drop it from the explanation. Keep all user-supplied facts distinct from suggestions.
To run the helper in a compatible host: node scripts/run.cjs INPUT.json. The assistant should prepare normalized JSON only after the buyer confirms the input mapping; customers can supply plain language or a table.
