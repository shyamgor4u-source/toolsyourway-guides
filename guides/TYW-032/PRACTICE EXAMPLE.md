# UTM link builder — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

# Fictional demo
Use only when chosen. No URLs are opened.
Row U-1: base_url=https://example.com/landing?ref=guide#offer; utm_source=newsletter; utm_medium=email; utm_campaign=spring launch; utm_content=button A; source_ref=brief-row1.
Expected:
https://example.com/landing?ref=guide&utm_source=newsletter&utm_medium=email&utm_campaign=spring%20launch&utm_content=button%20A#offer
Row U-2: base_url=https://example.com/landing?utm_source=old; same required labels; source_ref=brief-row2.
Expected: retain U-2 privately but withhold generated URL because existing query contains a UTM key. Do not remove old, duplicate it or open the page.
After separate interpretation and preview permissions, preserve both originals and label output draft. Corrections followed by separate final approval. These checks do not establish destination behavior or analytics measurement.


Original source: guides/TYW-032/skill-source/tyw-utm-link-builder/references/demo.md. Keep the full skill folder and references together.
