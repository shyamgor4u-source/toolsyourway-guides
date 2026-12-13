# Fictional demo
Use only when chosen. No URLs are opened.
Row U-1: base_url=https://example.com/landing?ref=guide#offer; utm_source=newsletter; utm_medium=email; utm_campaign=spring launch; utm_content=button A; source_ref=brief-row1.
Expected:
https://example.com/landing?ref=guide&utm_source=newsletter&utm_medium=email&utm_campaign=spring%20launch&utm_content=button%20A#offer
Row U-2: base_url=https://example.com/landing?utm_source=old; same required labels; source_ref=brief-row2.
Expected: retain U-2 privately but withhold generated URL because existing query contains a UTM key. Do not remove old, duplicate it or open the page.
After separate interpretation and preview permissions, preserve both originals and label output draft. Corrections followed by separate final approval. These checks do not establish destination behavior or analytics measurement.
