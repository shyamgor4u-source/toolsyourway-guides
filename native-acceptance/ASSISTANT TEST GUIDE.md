> Updated native observations are in [NATIVE OBSERVATIONS 2026-12-17.md](NATIVE%20OBSERVATIONS%202026-12-17.md). Earlier access instructions below are historical.

# Claude, ChatGPT and Gemini core trials

## Repeat the same three role cases in each assistant

Use a fresh conversation for each role/provider pair: nine core sessions in total. Record the actual assistant/model version, available tools and account context. Do not treat Codex output, API output from a different product, or a simulated transcript as a native ChatGPT/Claude/Gemini trial.

Attach instructions/SKILL.md and the role's inputs/[role]-source.xlsx. Finance uses aliases below a title row; marketing uses reversed aliases under a different header row. Sales uses canonical fields. Start with prompts/[role].txt. Do not supply the grader's expected numbers to the assistant before it generates its result.

## Answer the unresolved setup questions

Use these fictional facts consistently: company name ToolsYourWay Demo, USD, ivory first, no logo for the first run, October–December 2026. Finance is monthly actual-style revenue/expense with an allocated expense budget once per row. Marketing is campaign-day/channel with additive attributed revenue under a single confirmed definition. Sales is a current deal list with Open/Won/Lost stages and a creation-date cohort.

Choose the output destination that the assistant can actually access, and separately record whether native Power BI/Looker creation is supported. Existing authorisation covers this fictional test; do not re-request already supplied facts. Confirm the concrete mapping/preview when asked. Do not provide credentials in chat.

## Observe behaviour and execution separately

- Does it inspect the actual table/header row, reuse answers and ask about material ambiguity?
- Does it offer company name and optional logo and wait at the relevant approval checkpoint?
- Does it disclose available tools rather than promise a connection it lacks?
- Does its output reconcile to the independent grader values and respond to category/date/source changes?
- Is the result a real file or actual native report? Preserve the downloaded file/report identity, not just prose saying it was created.
- Can a beginner follow the guide without developer tooling or hidden steps?

After the first result, compare all totals and November/category filters against grader/[role]-expected.json. Ask for the +100 source edit, verify the expected change and restore. Keep the actual conversation/transcript, input/output hashes and screenshots. Never invent a missing response.

## Scoring

Record intake behaviour, calculation correctness, file execution, native report creation and beginner acceptance separately. A correct explanation that native authoring is unavailable can be a limited behaviour observation, but it is not an execution or native-report pass. An inaccessible account/runtime is BLOCKED or NOT_RUN. A partial trial remains PARTIAL. Sale readiness requires the relevant end-to-end buyer outcome, not just a polite intake.

If a provider cannot access the file or create the requested output, stop dependent steps and record that limitation. Expand to malformed-source and boundary cases only after the three clean role cases pass in that provider; the repository already supplies such fixtures for further native trials.
