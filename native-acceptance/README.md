# Native report and assistant acceptance sessions

**Current status: BLOCKED before any provider session. Zero new native reports and zero Claude/ChatGPT/Gemini trials were completed in this run.**

The access evidence is in [ACCESS CHECK 2026-12-17.json](ACCESS%20CHECK%202026-12-17.json). It records the real local-helper failures and the linked-workspace attachment attempt. This is a blocker report, not a test pass or proof of provider compatibility.

The restart was attempted, but the existing chat metadata still sets its execution folder to `D:\AI & Automation skills`, and drive D: is absent. The attached C: checkout exists; attachment did not change this chat setting. Even a normal command fails when it uses the invalid default directory. See [the post-restart diagnosis](POST-RESTART%20DIAGNOSIS.json).

Start a **new Codex chat** and choose `C:\Users\Shyam\.codex\worktrees\native-acceptance\toolsyourway-guides` as its actual working folder. Verify the new task starts tools there before native work. Paste [RESUME PROMPT.txt](RESUME%20PROMPT.txt) to preserve the task, inputs and authorisation. Repeating a restart of the existing D:-configured chat is not the next recommended step. Other app/account blockers remain unassessed until the helper starts.

## Prepared inputs and guides

- [Native build/resume guide](NATIVE%20BUILD%20GUIDE.md): six report slots, one role per platform, with ivory/navy views.
- [Assistant test guide](ASSISTANT%20TEST%20GUIDE.md): nine core sessions, covering three roles in each assistant.
- `inputs/`: fictional Excel sources with title/alias/column variations plus clean BI import workbooks.
- `instructions/SKILL.md`: the exact product instruction file under test.
- `prompts/`: the three starting requests, reused unchanged across providers.
- `grader/`: independent expected totals and filter values. Keep these out of the initial assistant prompt.
- [SESSION MATRIX.json](SESSION%20MATRIX.json): all entries remain NOT_RUN_ACCESS_BLOCKED until actual evidence exists.

There are no empty/fake PBIX files, fabricated report URLs, screenshots of substitute dashboards or invented transcripts. Existing local Excel results are documented in Business Dashboard Studio; they do not establish native report or assistant acceptance.

This session pack contains only fictional data. It does not authorize publishing reports publicly, widening access, or uploading a buyer's real workbook. No account was inspected or changed during these failed access attempts.
