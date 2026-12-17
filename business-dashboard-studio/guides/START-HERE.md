# Use your dashboard

## Try a completed workbook first

1. Download and extract the ZIP linked in the package README.
2. Open the finance, marketing or sales workbook in `outputs/release-010/`. Choose ivory or navy. These are separate workbooks with the same model, not a theme-toggle button.
3. The fictional sample covers October–December 2026. Leave the starting dates in place and P5 at All. Check the role's sample totals in its guide.
4. Use P5 to select a department, channel or owner. The cards, charts and detail values should respond.
5. In a copy, change one numeric source value. Check the expected change and then restore it. Follow the role guide for exact cells and results.

The supplied files need no Node, Python, macros, account passwords or AI subscription to open in a compatible spreadsheet application. Native Excel-version acceptance remains pending; local calculations were tested with the authoring engine. If Excel asks to repair a file, stop and retain the repair log rather than accepting the output as passed.

## Ask Claude, ChatGPT or Gemini to guide you

1. Start a new chat in your chosen assistant.
2. Attach `skill/tyw-business-dashboard-studio/SKILL.md`, this guide, the matching role guide and the workbook. If Markdown attachments are unsupported, paste the instruction text instead.
3. Say: “Use Business Dashboard Studio. Start with the fictional [finance/marketing/sales] sample. Ask the unresolved setup questions one at a time. Always offer my company name and optional logo. Explain what your tools can actually build before changing or uploading files.”
4. Answer its questions about columns, dates, definitions, currency, destination and branding.
5. Review its field mapping and proposed output. Approve that concrete preview. After reviewing the result, request changes or give final acceptance.

This loads instructions into that conversation. It does not permanently install connectors, create a custom assistant or grant account access. These exact instructions have not been acceptance-tested inside native Claude, ChatGPT and Gemini sessions. File processing depends on their available tools. If the assistant cannot edit files, it can guide you through the completed workbook or native BI setup.

## Personalise and refresh

Company name: C5. Currency label: K5. Category selection: P5. Inclusive From/To dates: C6/I6. The currency label does not convert money.

Always offer an optional company logo in chat. If you want one, use an image you are authorised to use. In Excel, Insert > Pictures and position it in V2:Y6, keeping proportions and avoiding controls. Logo insertion/reopening remains a native acceptance step, not an already-tested feature.

The sample workbooks have three categories and a three-month chart window. A selected date range wider than that window is blocked. A new category is blocked until the model is rebuilt for it. The developer builder supports up to five categories, 12 months and 500 source rows, with boundary tests. The manual refresh workflow preserves the existing categories/window; use the rebuild route for different layouts. This prevents a full total from being displayed beside a partial chart.

See [REFRESH.md](REFRESH.md) before replacing source data. This is manual source replacement, not a live business-system connection.

## Choose an output platform

- Excel: completed workbooks are provided now, with locally tested formulas and editable charts.
- Power BI: use the typed import, measures, themes and [native setup guide](POWER-BI.md). A saved native report is not included.
- Looker Studio: use the typed import/CSV, field recipes and [native setup guide](LOOKER-STUDIO.md). A saved native report or one-click template link is not included.

All sample businesses, records and values are fictional. Full-quarter values illustrate the model and are not real results reported as of today's date.
