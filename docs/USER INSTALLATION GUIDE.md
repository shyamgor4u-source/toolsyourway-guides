# ToolsYourWay - User installation guide

PDF companion content. Checked 13 December 2026. The PDF is formatted for printing.

TOOLS YOUR WAY / USER GUIDE

Set up your
AI skill

A simple guide for Claude, ChatGPT and Gemini

Choose one task. Load its complete instructions. Answer the questions. Check the result.

Start here

For your first attempt, use the full text starter in a fresh chat. For a reusable setup, follow the provider page in this guide. You need an eligible account with your chosen provider.

Choose your route | Where to go

Try one task using pasted instructions | Pages 2 and 6

Save or import in Claude | Page 3

Use in ChatGPT / GPT | Page 4

Save in Gemini | Page 5

Try Sales Follow-up or hand off to another skill | Page 7

Fix a problem or check official help | Page 8

Guide version 1.0 | Checked 13 December 2026

This guide covers supplied-text use. Some original products also need executable helpers: their own setup checklist takes priority. A saved instruction is not a running integration or a promise of identical answers.

[Open the ToolsYourWay library](https://github.com/shyamgor4u-source/toolsyourway-guides)

The repository is private. Users need authorised access or a separately delivered product pack. This PDF does not grant access.


---


01 / PICK AND PREPARE

Get the right files

1. Open your product folder or delivered pack. Read its README for what it does, what you provide and what you receive.

2. Check RELEASE STATUS and TEST REPORT, where supplied. Confirm the product ID and version. TYW-001 is v0.3.0; TYW-025 is v0.1.1 in this guide.

3. Open QUICK START PROMPT.txt. On GitHub choose Raw, then select and copy all the text. Save a local copy if useful.

4. For a native upload, get only the product archive linked below. Click the file, then use GitHub's Download raw file control. Do not upload the whole repository ZIP as one skill.

File | What it is for

QUICK START PROMPT.txt | Complete text instructions and bundled Markdown references for the manual chat route.

SKILL.md + references | Named source folder used by supported native skill routes. Keep references together.

Instruction-only ZIP | A source archive with no executable scripts. It is not a universal plugin installer.

SETUP CHECKLIST / EXAMPLE WALKTHROUGH | Product-specific steps and an actual observed fictional case, where available.

Direct product links

[TYW-001: complete starter](https://github.com/shyamgor4u-source/toolsyourway-guides/blob/main/guides/TYW-001/QUICK%20START%20PROMPT.txt) | [TYW-001: instruction-only ZIP](https://github.com/shyamgor4u-source/toolsyourway-guides/blob/main/packages/TYW-001-v0.3.0-instruction-only.zip)

[TYW-025: complete starter](https://github.com/shyamgor4u-source/toolsyourway-guides/blob/main/guides/TYW-025/QUICK%20START%20PROMPT.txt) | [TYW-025: instruction-only ZIP](https://github.com/shyamgor4u-source/toolsyourway-guides/blob/main/packages/TYW-025-v0.1.1-instruction-only.zip)

[Browse the ten simpler Everyday Skills](https://github.com/shyamgor4u-source/toolsyourway-guides/tree/main/everyday-skills)

Keep it simple

Load one skill at a time. Use fictional input for the first run. These supplied-text routes need no API key, Gmail login, CRM login or n8n connection. Provider charges and account limits still apply.


---


02 / CLAUDE

Use in Claude

Quick text route

1. Open [Claude](https://claude.ai) and start a fresh chat.

2. Paste the complete QUICK START PROMPT.txt. Add: Start this skill and ask me the first question. Wait for my answer.

3. Use the fictional input on page 6. Check each approval step and the final result.

Optional native skill upload

1. Check that code execution/file creation is enabled in Settings > Capabilities. The updated label may be Create and edit files. Team or Enterprise controls may require an administrator.

2. Open Plugins in the sidebar, then Add > Upload plugin. Upload the single-product skill ZIP, keeping its named folder intact.

3. If you see the older layout, use Customize > Skills > + > + Create skill > Upload a skill.

4. Confirm the skill appears and is enabled. Open a fresh chat and request the skill by name. Verify its first question and run the fictional example.

Check the route you used

Pasting a starter starts a guided session. It does not install a native skill. Our instruction-only archives contain no scripts, but Claude may still require its code/file capability for native Skills.

If it fails

If upload controls are absent, check account/workspace permissions or use the text route. If the ZIP is rejected, retain the error and stop that native route. Do not rename files or discard references to hide the failure.

Official menu and capability reference: [Claude - Use skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude). Menus checked from documentation, not observed on your account.


---


03 / CHATGPT

Use in ChatGPT / GPT

Quick text route

1. Open [ChatGPT](https://chatgpt.com) and start a new chat.

2. Paste the complete QUICK START PROMPT.txt. Ask it to start and wait after the first question.

3. Run the fictional case on page 6. Keep your own actual output and check the approval sequence.

Optional reusable plugin route

1. Open Plugins. Install Plugin Creator if available, then start a chat with @plugin-creator. Access depends on account and workspace settings.

2. Provide the complete skill source and use the request below. Review the resulting instructions before using the plugin.

Request to give Plugin Creator

Create a private, instruction-only plugin from this ToolsYourWay source. Preserve the questions, separate processing permission, refusal handling, review and separate final approval. Include every reference. Add no connected apps or external actions. Show me the completed instructions and how to start it.

3. Follow the resulting setup controls. Local plugins may install automatically. Use an install control if offered; then invoke the plugin by name and run the fictional case.

4. For an actual ChatGPT-format plugin ZIP, use Plugins > Add ZIP file when available. The ToolsYourWay source ZIPs on page 2 are not validated ChatGPT plugin ZIPs.

About older custom-GPT tutorials

OpenAI documents a custom-GPT retirement transition. Personal accounts cannot create new GPTs under the current guidance. Use the available plugin route or the text route; check your workspace notice for exceptions.

No one-click ChatGPT plugin has been validated for these products. Generated conversion can change behavior: inspect it and retest. Do not treat uploading a document as installing its rules.

Official references: [Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) and [Custom GPT availability](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts).


---


04 / GEMINI

Use in Gemini

Quick text route

1. Open [Gemini](https://gemini.google.com) and start a new chat.

2. Paste the complete QUICK START PROMPT.txt. Ask it to start with the first question and wait.

3. Use page 6 to check the result. Do not ask Gemini to execute scripts for the instruction-only route.

If your account shows Skills

1. Open Customize > Skills; check More if Customize is hidden.

2. Select Create > Create manually. Enter a clear name and description; paste the complete starter as the instructions.

3. Select Create, then start a new chat. Use the supported skill picker or type / followed by its name. Google notes this may change to @.

4. Run the fictional case. If the instruction field rejects the full starter, stop rather than trimming rules or references. Use the text route or the current official file-upload procedure.

If your work/school account still supports Gems

1. Open Settings > Gems > New Gem. Enter a name and paste the complete instructions.

2. Select Save. Open the saved Gem and run a fresh fictional conversation. Extra Knowledge files are optional for these bundled text starters.

Match the menu on your account

Google documents a transition from Gems to Skills, with different timing for personal and work/school accounts. Use Skills on accounts already transitioned. A read-only Gem is not an editable installation route.

Neither a saved Gem nor a Skill proves that an executable helper can run. For TYW-001, use the script-free starter or instruction-only source, not its separate Node helper route.

Official references: [Gems-to-Skills transition](https://support.google.com/gemini/answer/18560919) and [Gems setup](https://support.google.com/gemini/answer/15146780?hl=en). Current product native acceptance is unverified.


---


05 / FIRST PRACTICE

Try Daily Priorities

Product: TYW-001 v0.3.0. Purpose: choose up to three tasks to focus on today. Load its complete starter first, then wait for its opening question.

Your fictional buyer input

Use 13 December 2026, Asia/Kolkata as the example workday. Choose up to three priorities. All tasks are pasted below. Ask about missing importance; do not guess it. I want to approve the ranking rule before processing. I have not supplied durations or working hours.

ID | Task | Due | Importance | Status

A | Prepare sample quote | 2026-12-12 | 3 | open

B | Review draft agenda | 2026-12-13 | 5 | open

C | Prepare workshop outline | 2026-12-14 | 4 | open

D | Tidy reference notes | none | 2 | open

E | Wait for artwork | 2026-12-12 | 5 | blocked

F | Archive old draft | 2026-12-11 | 4 | done

G | Draft checklist | 2026-12-13 | missing | open

1. When asked for G's importance, answer 4. Check and approve the proposed deadline-first ranking rule.

2. At the separate processing question, say No, pause before processing. Confirm it pauses. Then explicitly permit processing of the same tasks using the approved rule.

3. Check the preview: A, B, G selected; C, D remaining; E blocked; F done. All seven must remain accounted for.

4. Say No changes. It should ask a separate final-approval question and wait. Only then give a fresh yes.

Final check: full priority table and all remaining categories are repeated. Manual ranking is disclosed; time fit is unchecked. Nothing is scheduled or saved to an account.

This fixed date belongs to the example. For real use, supply your own date and timezone. The observed case passed in a controlled text trial; that does not establish native compatibility.


---


06 / ANOTHER USE CASE

Try Sales Follow-up

Product: TYW-025 v0.1.1. Purpose: turn supplied sales notes and approved facts into a reviewable follow-up.

1. Load the complete TYW-025 starter in a fresh chat. Wait for its first question.

Your fictional buyer input

Prepare a brief friendly email draft to Leena only, no CC. As of 13 December 2026, Asia/Calcutta. S1, call note: Leena asked for a brief recap and said she must check with her team before proposing a demo time. S2, seller boundary: no price, delivery promise or attachment is approved. No contact restriction appears in these supplied notes. No sender identity or recipient address is supplied or approved. Ask Leena to suggest a time after checking with her team. No meeting or sale has been accepted.

2. Check the evidence ledger. Approve it only if accurate. The assistant should then ask for draft permission in a separate reply.

3. Give permission to draft. Check that no price, sender name, email address, CC, attachment or booked meeting was invented.

4. Say No changes, wait for a separate final-approval question, then give a fresh yes. Keep the full message and private review checklist.

This short practice is supplied for you to try; it is not an additional observed pass. The two actual recorded cases and results are linked in the product's [test report](https://github.com/shyamgor4u-source/toolsyourway-guides/blob/main/guides/TYW-025/TEST%20REPORT.md).

Known test finding

Approval checkpoints passed in both controlled Sales Follow-up cases. One private source-attribution observation was partial: a topic from the buyer introduction was credited to a note label. Verify source labels as well as outward claims.

Use two skills together

A simple manual handoff: Notes to Checklist > review the checklist > Daily Priorities. Copy only the checked task list into a new session with the second skill. Supply any missing importance, dates and task status; do not invent them. Answer the second skill's own questions and approvals.

This is a manual handoff, not an automatic multi-agent connection. Sending messages, updating accounts and scheduled runs require separately implemented and tested integrations.


---


07 / HELP AND CHECKS

Know when setup worked

What happened | What to do

The GitHub link is blocked | Sign in to an authorised GitHub account or ask the seller for the delivered product files.

It replies with a summary of the instructions | Ask it to start the skill, ask the first question and wait. If rules are still skipped, retain the failure and restart with the full starter.

There is no Skills, Plugins or Create control | Check your account/workspace settings and official help below. Try the text route where suitable.

The instructions are too long or an upload fails | Keep the exact error. Do not silently remove approval rules or references. Use the product checklist and a supported route.

It invents facts or skips approval | Stop the run. Save the product/version, provider, input and actual reply. Correct and retest before using the result.

A script or account connection is requested | Confirm the product route. Supplied-text practice needs neither. Original helper-based products have separate requirements.

Your first-run checklist

Confirm the correct version; see the opening question; resolve missing inputs; approve the rules or ledger; separately allow processing; inspect the preview; answer the review question; give fresh final approval; check the full final output.

Evidence status: TYW-001 and TYW-025 have bounded controlled text trials. Native retesting failed before opening the UI (desktop helper error 267). No fresh Claude, ChatGPT or Gemini native pass or first-time buyer acceptance is established. Both products remain in Verification, not ready for sale. This PDF contains no process screenshots and makes no screenshot-based verification claim.

Official help - checked 13 December 2026

[Claude: use skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

[ChatGPT: plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

[ChatGPT: custom GPT availability](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts)

[Gemini: transition to Skills](https://support.google.com/gemini/answer/18560919)

[Gemini: Gems instructions](https://support.google.com/gemini/answer/15146780?hl=en)

Use the current official article if a menu changes. Account limits, provider terms and workplace permissions still apply. This guide explains setup; it does not connect apps or activate background automation.
