# Platform setup and account connections

Documentation checked **13 December 2026**. These are documented setup options, not observed native passes for these products. Account and workspace capabilities vary. Read the [readiness report](READINESS.md).

## The common manual route

Use the skill’s full QUICK START PROMPT.txt in a new chat, answer its opening question and use fictional practice data. No API key, app connector or extra tool login is required for the Everyday Skills’ supplied-text design. Provider account limits, charges and privacy terms still apply. The original 48 may include helper requirements; consult their setup checklists.

## Claude — optional native skill route

1. Find the named skill folder containing SKILL.md and all references/helpers.
2. Package that named folder as a ZIP, not the entire repository.
3. In Claude’s Plugins area, use Add and the upload option shown on your account.
4. If your account still shows Customize → Skills, use its create/upload control instead.
5. Enable the skill, open a fresh chat and request its fictional demo.
6. Verify questions, preview and final approval before using real work.

Code/file capabilities and organization permissions may be required. These steps follow [Claude’s official skills guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude); this repository has not established a native pass for every skill.

## ChatGPT — optional reusable plugin route

1. Open Plugins and review what your account/workspace supports.
2. For creating a reusable package, use the official Plugin Creator workflow.
3. Provide the full skill source and ask it to preserve the outcome question, preview permission and separate final approval. Do not add connected apps to a supplied-text skill.
4. Inspect the generated package and test it with fictional input before installation/use.
5. Complete account authorization only if a separately supported app genuinely requires it.

This repository does not yet provide a validated one-click ChatGPT plugin for each product. A pasted prompt or uploaded document is not native installation. See [OpenAI’s current plugin guide](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt); old custom-GPT instructions may be obsolete for your account.

## Gemini — optional saved skill route

Personal accounts are transitioning from Gems to skills; work/school timing differs. Use the menu your account actually provides.

For accounts showing Skills:

1. Open Customize → Skills, using More if necessary.
2. Select Create, then the manual creation option.
3. Enter the name, description and complete instructions from the skill source.
4. Create/save the skill, then start a new chat and select it using the supported control.
5. Run its fictional example and check approval behavior.

For accounts still supporting Gems, use Settings → Gems → New Gem, enter the name/instructions and save. Do not treat this text-only route as proof that executable helpers are supported.

Sources: [Google’s skills transition guide](https://support.google.com/gemini/answer/18560919), [Google’s Gems guide](https://support.google.com/gemini/answer/15146780?hl=en). No universal Gemini native pass is claimed.

## Do these skills need Gmail, Drive, calendar or CRM access?

The ten Everyday Skills do not: they work on text you supply. Many original guides similarly operate on supplied snapshots. Connecting an unrelated account does not create a missing integration. If a future version includes a live connector, its own guide must identify the account, permissions, data flow, approval boundary and a tested example before use. Do not paste access tokens or passwords into a chat to “connect” a skill.

## Screenshots

No new process screenshots are attached: the native/browser helper failed before opening (os error 267). We did not capture or verify the current account screens. Menus above are sourced from official documentation. Diagrams in these guides are labelled illustrations, not screenshots; none should be presented as installation proof.
