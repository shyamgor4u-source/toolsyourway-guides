# ToolsYourWay Excel Dashboard Studio
## Installation and first dashboard guide

[Download the illustrated PDF and first-run walkthrough](dashboard-studio/user-guide/README.md).

Use the dashboard skill with an Excel workbook to design a report for your business. Start with a fictional or anonymised workbook. The skill first shows two or three visual references for you to choose from. It then asks about your goals and definitions, inspects the authorised workbook and builds through the tools available in your session.

**What to expect**  The skill can adapt its questions to any domain. The documented mapping tests cover HR, finance, marketing and sales. Other domains need their own field definitions and checks. A real editable dashboard requires a capable file-building tool or a native Power BI/Looker session. Installation alone does not connect accounts or guarantee that every workbook can be converted automatically.

## 1. Get the files

1. Open the [ToolsYourWay repository](https://github.com/shyamgor4u-source/toolsyourway-guides/tree/codex/native-dashboard-acceptance). Sign in to GitHub if access is required.
2. Check the branch selector says `codex/native-dashboard-acceptance`. Choose **Code > Download ZIP**. Extract the downloaded archive with **Extract All**.
3. Open the extracted folder and find `packages/tyw-excel-dashboard-studio-portable.zip`. This is the individual skill package. Keep it zipped for Claude. For an upload that asks for a folder, extract it and select the `tyw-excel-dashboard-studio` folder containing `SKILL.md` and `references`.
4. Keep a working copy of your Excel file outside the skill. Review the instructions and images before installing. This portable package contains instructions and design references, with no executable scripts.

The full repository also includes sample Excel files under `business-dashboard-studio/outputs/release-010/` and `hr-dashboard-studio/outputs/hr-release-010/`. These are ready-made fictional examples. The skill ZIP is separate from the full product ZIP.

## 2. Install in your assistant

### ChatGPT

1. Open ChatGPT on the web and select **Plugins** in the sidebar.
2. Select **Skills**, then **Add > Upload from your computer**.
3. Choose the individual skill ZIP. If the uploader requests a folder, use the extracted skill folder.
4. Review the scan result. If it says **Needs Review**, inspect the details before enabling. A blocked skill cannot be used.
5. Check that **tyw-excel-dashboard-studio** appears in the skills list. Start a new chat and ask it to use the skill.

Skills depend on eligible workspace access and administrator settings. If you cannot see Skills or Upload, ask your workspace administrator about permissions. You can still attach or paste `SKILL.md` and its references into a chat where uploads are supported. That route applies to the conversation and does not install a persistent skill.

[OpenAI's current skill instructions](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Claude

1. Open Claude on the web or desktop. Check **Settings > Capabilities** for code execution and file creation. Team and Enterprise owners can check **Organization settings > Plugins & skills > Policy**.
2. The current Claude Skills help directs you to **Plugins > Add > Upload plugin**. Select the individual ZIP and review the result.
3. If Claude shows the older **Customize** menu, or the plugin uploader does not accept the skill ZIP, use **Customize > Skills > + > Create skill > Upload a skill**. Select the same ZIP.
4. Check the skill is enabled in your list. Start a new chat and ask Claude to use it. If your organisation restricts uploads, ask its administrator or use the chat-only route.
5. Review any permission or scanning prompts. The package contains instructions and reference images. It does not connect external services.

[Claude skills instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Claude plugins help](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)

### Gemini

1. Open [Gemini](https://gemini.google.com/) in a browser. Look under **Customize > Skills**. Availability varies by account type and rollout.
2. Choose **Create > Upload**. Select the skill ZIP or the extracted named skill folder.
3. Review the imported instructions and references, then select **Create**. Check the skill appears in Skills.
4. Start a chat and select the skill using the available skill picker or name it in your prompt.

Google is transitioning personal accounts from Gems to skills. Work and school availability follows a separate rollout. If you only see Gems, use **New Gem**, paste the contents of `SKILL.md` into Instructions and add the reference files as Knowledge where supported. Save it and test it. This is a fallback and may handle references differently.

[Gemini skill import](https://support.google.com/gemini/answer/18977944) · [Gem transition](https://support.google.com/gemini/answer/18560919) · [Gems setup](https://support.google.com/gemini/answer/15146780)

### Chat-only fallback

Extract the skill ZIP. In a new chat, attach `SKILL.md`, the files in `references` and the authorised workbook. If Markdown attachments are unsupported, paste the instruction text. If Excel cannot be read, provide a values-only CSV or a table. Ask the assistant to explain which files it can actually read.

## 3. Prepare your workbook

1. Save a copy of the source. Remove sensitive fields that are unnecessary for the dashboard. Obtain permission before uploading business data to any AI or BI service.
2. Identify the sheet containing records. Keep one header per column and one record per row where possible. Include dates and units. Keep totals and notes outside the data table.
3. Decide what a row means. For example, one row might be a sale, a campaign per day, a monthly account total or a person at a snapshot date.
4. Make a note of the reporting period, currency, business definitions and the person who will use the dashboard. Keep the original workbook unchanged.

The skill can inspect multiple sheets and flag missing values, duplicate keys, ambiguous dates and formulas when the reader supports them. Some formula results or hidden sheets may be unavailable. Ask for a values-only export if needed.

## 4. Choose the look and upload the workbook

1. Start a new chat with the installed skill enabled.
2. Paste the prompt below. The assistant should show two or three actual design references, then ask which you prefer. Images in the skill are illustrative concepts.
3. Select a reference or describe a combination. The assistant should ask only the remaining setup questions.
4. Attach your approved Excel file when requested. Name the sheet or tables it may inspect. If uploading to Power BI or Looker is needed, confirm the destination and access separately.
5. Review the field mapping, date range, metrics, filters, branding and proposed output before approving the preview.

```text
Use ToolsYourWay Excel Dashboard Studio. I want a dashboard from my Excel workbook.
Show me 2–3 relevant visual references first and let me choose.
Then ask only the setup questions you still need. Offer my company name and an optional logo.
Before building, explain which workbook sheets you will inspect, what each row means,
which metrics are supported, and what you can create in this session.
```

### Example design references

![Concept PB-01 Executive Cobalt](dashboard-studio/design-gallery/previews/PB-01.png)

PB-01 uses compact executive cards and a broad trend area.

![Concept PB-02 Finance Atelier](dashboard-studio/design-gallery/previews/PB-02.png)

PB-02 places summary measures beside a larger analysis area.

![Concept PB-03](dashboard-studio/design-gallery/previews/PB-03.png)

PB-03 is another layout study. These images illustrate design options and sample values. They are not working Power BI reports. The assistant should choose references relevant to your actual data and destination.

### Worked first conversation

This example uses fictional sales data and shows the decisions you may encounter. The assistant should adapt its questions to your workbook.

1. **You**  “Use ToolsYourWay Excel Dashboard Studio.”
2. **Assistant**  Shows two or three reference images. “A has compact cards and a trend. B places the summary beside the analysis. Which direction do you prefer?”
3. **You**  “B, with a dark navy background.”
4. **Assistant**  “Which output do you need, and who will use it?” **You**  “An Excel dashboard for our sales manager.”
5. **Assistant**  “Which workbook may I inspect?” **You**  Attach the fictional file and identify the Sales sheet.
6. **Assistant**  “I found one row per deal. Does Amount mean the full deal value, and which stages count as won?” **You**  Confirm the definitions and reporting period.
7. **Assistant**  “Would you like your company name and an optional logo?” **You**  Give the name, and attach a logo only if authorised.
8. **Assistant**  Shows the mapping and proposed cards, charts, filters and checks. **You**  Approve the preview or request corrections.
9. **Assistant**  Builds an editable file if its tools support that route. **You**  Download it, check totals and filters, request changes and review the final output.

If the workbook has several tables or unfamiliar columns, the assistant should ask which meanings apply. For a native BI report, confirm the account and workspace before any upload. The assistant must report whether it actually created a native report, an editable file or only a build guide.

## 5. Review the proposed dashboard

Ask the assistant to show:

- Source sheet and row grain, coverage, date range and missing-data findings.
- A mapping from original columns to business meanings.
- Each KPI's formula and units. For a rate, confirm the numerator and denominator.
- Charts, filters, date behaviour and the selected brand treatment.
- The actual output file or native workspace to be used and the checks planned.

For an unfamiliar domain, explain your own definitions. For example, inventory may need stock on hand and reorder level, while service operations may need tickets opened and resolved. If the source lacks a target, the report should show it as unavailable. Avoid summing repeated monthly budgets or adding the same stock snapshot across dates.

Approve the concrete brief when it matches your needs. Ask for corrections if the mapping or design is wrong. The assistant should preserve the source file.

## 6. Build in your chosen destination

### Excel

1. Ask for an editable `.xlsx` with a dashboard sheet, source sheet and calculation sheet. Use an assistant with spreadsheet creation tools.
2. Download the produced file and open it in Excel. Check for repair warnings. Keep the original source and the generated workbook separately.
3. Change the date or category control. Check that cards, charts and the detail table agree.
4. Save a copy, close it and reopen it. Check the numbers and controls again. Use **Formulas > Calculate Now** if calculation is manual.

The example below is a render from the supplied finance workbook's authoring engine. It shows the intended workbook layout. Native Excel rendering and printing still require your own check.

![Finance workbook authoring render](business-dashboard-studio/outputs/release-010/finance-ivory-Dashboard.png)

Open [the finance sample workbook](business-dashboard-studio/outputs/release-010/finance-ivory.xlsx) to practise. With the sample's starting dates and All selected, revenue is 261,000 and expenses are 91,800. Select Operations in P5 and revenue becomes 81,000. Restore All afterward.

### Power BI

1. Open [Power BI Desktop](https://learn.microsoft.com/power-bi/fundamentals/desktop-get-the-desktop) on Windows, or sign in to the [Power BI service](https://app.powerbi.com/) with an authorised work account.
2. In Desktop choose **Home > Get data > Excel workbook**. Select the approved file, choose the actual data table in Navigator and select **Transform Data** to check types. Then select **Close & Apply**. In the service, use **My workspace > New item > Semantic model** or the available create-data flow.
3. Create the approved measures and format dates, currency and percentages. Add cards, a suitable chart, a detail table and a slicer. Bind each visual to the intended fields.
4. Save the report in the agreed private workspace. Reopen it and test a category, date and clear selection. For a linked source, change a disposable test copy and verify refresh before restoring it. An uploaded copy may require replacement or reconnection.
5. Check sharing settings. Avoid **Publish to web** for private business data.

The image below is an actual saved HR Power BI report from the 18 December test. Its background was rejected and a dark redesign is awaiting selection between Midnight Navy and Graphite Charcoal. The sample used manually entered data and its external refresh was not verified.

![Saved native Power BI HR report](native-acceptance/evidence/powerbi-hr-teal-2026-12-18/powerbi-hr-teal-final.jpg)

[Open the report if you have access](https://app.powerbi.com/groups/755a2225-2c0b-4730-9b8d-a9bb78911846/reports/443e8aac-dbdc-4729-975d-c270c21caf6f/357b6a1275612ac4a530?experience=power-bi) · [Observed tests](native-acceptance/evidence/powerbi-hr-teal-2026-12-18/TEST-REPORT.md)

### Looker Studio

1. Open [Looker Studio](https://lookerstudio.google.com/) and confirm the Google account.
2. Create a report and add a data source. Choose Microsoft Excel and upload the authorised workbook, or use an approved Google Sheets source. Select the intended worksheet.
3. Check field types and aggregations. Create the approved calculated fields. Add scorecards, charts, a table and controls using the same data source.
4. Name and save the report with restricted access. Reopen it and check each filter and reset. For an uploaded Excel file, replace or reconnect the source when it changes. A browser reload alone does not update the uploaded file.

The HR ivory draft has initial visuals. Its Teal C redesign and full native acceptance remain unfinished. See [the detailed Looker guide](hr-dashboard-studio/guides/LOOKER-STUDIO.md).

### PowerPoint

Ask for an editable presentation only if the assistant has presentation-authoring tools. Check the slide values against the approved source and period. Charts pasted as images are static. Update them from the source when values change.

## 7. Test before using the dashboard

1. Calculate the total independently from the source. Compare it with the dashboard.
2. Choose one category and date. Check the resulting values and clear the filters.
3. Test a missing value and a zero denominator. An unavailable rate should remain unavailable.
4. Change one value in a disposable copy. Refresh or rebuild using the appropriate source method and confirm the expected change. Restore the test data.
5. Save, reopen and inspect labels, units, dates, company name and controls. Review actual sharing permissions.
6. Tell the assistant what to change. Approve the final version after reviewing the real output.

## 8. Troubleshooting

| What you see | What to do |
|---|---|
| Skill is missing | Check the active account, workspace permissions and skill list. Use the chat-only fallback if installation is unavailable. |
| Upload fails | Extract the ZIP and select the single named skill folder containing `SKILL.md`. Check that references are present. |
| Assistant cannot read Excel | Request a supported spreadsheet reader or provide a values-only CSV. |
| Totals look wrong | Check row grain, duplicate keys, date filters, currency and whether a total is repeated across rows. |
| A rate is blank | Check its denominator and missing values. A blank rate can be correct. |
| Only a picture is returned | Ask which editable file or native report was actually created. Use the platform steps if native authoring is unavailable. |
| Refresh shows old numbers | Check the source connection or re-upload the new copy, then verify the change and restore the test. |
| Design is hard to read | Request larger labels, clearer contrast and a screenshot at normal viewing size. |

## What has been verified

The repository contains locally tested Excel examples for HR, finance, marketing and sales. Mapping tests cover documented schema variations. One Power BI HR report has recorded native filter and save/reopen checks. Its background revision is pending a dark design choice and its manual source has no verified external refresh. The new portable skill package has been structurally checked. Installation and end-to-end behaviour of this package in Claude, ChatGPT and Gemini remain to be independently tested. Other domains require source-specific verification.

Keep real buyer workbooks and private reports out of GitHub. A skill does not grant access to accounts or permission to share data.
