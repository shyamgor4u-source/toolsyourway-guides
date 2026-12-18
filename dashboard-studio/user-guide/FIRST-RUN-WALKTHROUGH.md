# Your first run: an exact practice conversation

This is a practice script, not a transcript of a new assistant trial. Use fictional data before a real company workbook.

## 1. Choose a safe practice file
Use business-dashboard-studio/outputs/release-010/finance-Import.xlsx as input. This contains the source records. The finance-ivory.xlsx file is a ready-made output example, not the raw import. Keep your original file unchanged.

## 2. Start the skill and choose a design
Say: "Use ToolsYourWay Excel Dashboard Studio. I work in finance. Show two or three relevant reference images first. Wait for my choice, then ask the remaining questions one at a time."
You should see actual images or accessible image links with clear IDs. Choose one. If you want a dark shade, say so now. A design image is a preview; it does not prove a working dashboard exists.

## 3. Answer the setup questions
| Question | Example answer |
| --- | --- |
| Where should the output work? | An editable Excel workbook for this first test. |
| Which file may I inspect? | I will attach finance-Import.xlsx. You may inspect its data worksheet; tell me its actual name. |
| What does one row mean? | A month, account and department combination. Confirm the detected keys with me. |
| Who uses it and what matters? | A finance manager. Show revenue, expenses and profit. Profit is revenue minus expenses. Budget, if used, is expense budget. |
| Which period and filters? | October through December 2026, with Department and month controls where supported. |
| Company name and logo? | Northstar Demo; name only for now. Always offer an optional uploaded logo. |
| Refresh and destination? | Manual updates for this test. Save a separate file; no external account upload. |

If your source has no currency field, ask the assistant to use clearly labelled units until you confirm a currency. It should not guess one.

## 4. What should happen after you upload Excel?
1. The assistant confirms it can read the file, lists the real sheets and explains how much it inspected.
2. It checks headers, row meaning, dates, numeric types, duplicate keys and missing values.
3. It explains field mapping and formulas in ordinary language. It flags uncertain fields instead of inventing their meaning.
4. It shows the proposed cards, charts, table, controls, branding and output route.
5. You approve the specific brief. Only then does it build the supported output. If native authoring is unavailable, it says so and provides a labelled handoff rather than a fake report.

A useful reply is: "Yes, build this preview using the agreed data and design. Keep the original workbook unchanged. Check totals and filters before delivering."

## 5. Check these expected numbers
These are expected values calculated from the included source, not proof that your assistant has created or tested a file.
| Scope | Revenue | Expenses | Profit |
| --- | --- | --- | --- |
| All departments, all sample months | 261000 | 91800 | 169200 |
| Operations, all sample months | 81000 | 27600 | 53400 |

Check the source sums yourself. Choose Operations, compare the three numbers, then restore All. Save the actual workbook, close and reopen it, and repeat one filter. If anything disagrees, ask for a correction before approving.

## 6. What should you receive?
For Excel: an actual XLSX, a short usage note and a report stating expected and observed checks.
For Power BI or Looker Studio: a saved native report link in your authorised account, source/model instructions and observed tests when native authoring is available. Otherwise receive a clearly labelled setup kit, not a claim of an installed report.
A PNG, HTML study or theme file alone is not an interactive native dashboard.

## 7. Repeat next month
Start a fresh chat with the same skill selected. Say: "Use my approved design and company branding. I have a new authorised workbook. Confirm the new sheets, field mapping and reporting period before changing the report. Recheck totals, filters and refresh."
Re-upload session-only instructions when needed. The skill does not automatically remember your old chat or gain access to your computer, Drive or Power BI workspace.

# Screenshots and installation evidence
This guide includes original design concepts, a spreadsheet authoring-engine render and an actual saved Power BI screenshot. Each is labelled. No live installation screenshots or native installation pass for this new portable ZIP are claimed. Provider menu paths were checked against official documentation on 18 December 2026. Where your account differs, use the chat-only route or ask your workspace administrator.

# First-use checklist
- I can find the named skill and its references.
- The assistant shows design choices before setup and building.
- I choose a design, reporting period, metrics and optional company branding.
- The assistant identifies the real uploaded sheets and asks about ambiguity.
- I approve a concrete brief, then receive a supported file or native report.
- I independently check totals, a filter, reset and the saved output.
- I know whether the source is a manual copy or a tested live connection.
- My private workbook and account credentials are not included in GitHub.

# Small glossary
| Term | Meaning |
| --- | --- |
| Skill | Reusable instructions that guide an AI assistant. |
| KPI | A headline measure, such as total revenue or headcount. |
| Row grain | What one source row represents. |
| Field mapping | Matching source columns to their business meanings. |
| Slicer | A dashboard control that filters the displayed data. |
| Native report | A real report inside Excel, Power BI or Looker Studio. |
| Semantic model | Power BI's tables, relationships and measures. |
| Refresh | Updating from the actual source; reopening alone is different. |
