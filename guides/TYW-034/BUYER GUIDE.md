# ToolsYourWay Campaign KPI Digest
TYW-034 / v0.1.0 / private review candidate — not ready to sell

Turn a small supplied campaign report into four explained rates and a list of records needing correction. This is a calculation and review assistant, not an analytics connection.

1. Open a fresh assistant chat. Paste SKILL.md, calculation-rules.md and demo.md from the Instruction-only Skill ZIP. Say: "Use ToolsYourWay Campaign KPI Digest. Try the fictional demo first." This is a manual prompt route; native installation is not verified.
2. Answer one question at a time. Confirm the purpose and definitions. The demo uses impressions, clicks, leads and spend; lead rate means leads divided by clicks.
3. Check the interpretation before approving it. Then separately approve calculation. Refusing a step must pause it.
4. Compare the demo: D1 has2.50% CTR,20.00% lead rate, INR4.80 per click and INR24.00 per lead. D2 has four undefined metrics because each denominator is0. Both rows need review.
5. Try your own permitted data, up to10 rows. Include an ID, campaign, channel, start/end dates, currency label, definition/source, spend and counts. Type spend as plain decimal text such as120.00; a capable helper user can use the JSON example. Do not share passwords or data you are not allowed to share.
6. Check each numerator, denominator, currency and date. Held rows remain private with questions. Do not combine rows or judge profitability from these rates.
7. Ask for corrections. "No changes" must produce a separate final-approval question. Keep the complete private originals ledger private; sharing needs a new permission.

## What the numbers mean
CTR=clicks/impressions*100; click-to-lead rate=leads/clicks*100; CPC=spend/clicks; CPL=spend/leads. Results round half up to2 decimals. A zero denominator is undefined, even0/0. High rates can signal different definitions: review the source before judging. No cross-row totals, currency conversions, ROI or account changes.
Amounts use a two-decimal reporting convention, not every currency's actual denomination rules. Use a different reviewed workflow if your data requires other precision. Source links and labels are not verified.

## Optional offline calculator
The complete review ZIP includes Optional tools with an input example, actual output and a calculator. Only this route needs Node.js and JSON; basic chat use needs neither. Ask for separate execution permission. It accepts up to1000 records, retains private originals and makes no network calls. The script-free skill/plugin do not install scripts or Node.js.

## Recovery, cost and setup
Blank/malformed fields hold the whole row. Correct the source; approve interpretation and calculation again. Duplicated IDs hold every occurrence; never silently merge. No account is needed beyond your existing assistant for the manual route; your assistant's limits/data terms apply. Universal free access and one-click installation are not promised.
Discard a preview to undo. No background job exists. No n8n workflow or live analytics integration is supplied by this candidate. Native Claude/Gemini/ChatGPT installation, human beginner use, repeat/failure trials and commercial value/licence/price/support/refund acceptance remain pending.
