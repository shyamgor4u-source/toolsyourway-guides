# Set up Daily priorities

Version 0.3.0. Start with a fictional example in a fresh chat.

1. Open [QUICK START PROMPT.txt](QUICK%20START%20PROMPT.txt). In GitHub choose Raw, then copy the entire file.
2. Open your chosen assistant and paste those complete instructions into a new chat. This starts a guided text session; it does not establish native installation.
3. Wait for the first question. Supply the fictional buyer input from [the observed walkthrough](EXAMPLE%20WALKTHROUGH.md), rather than copying its assistant answers.
4. Answer questions about missing information. Approve the proposed ranking rules only when correct.
5. Wait for the separate permission question. Approve processing only when ready; a refusal must pause it.
6. Check the preview against your input. Ask for corrections or say “No changes”.
7. Wait for a separate final-approval question. Give a fresh yes only after checking. Save the full final result.
8. Stop if approvals are combined, missing facts are guessed or a refusal is ignored. Keep the failed conversation. To reset, open a fresh chat; remove any native import using that provider’s own controls if one was installed.

## Optional native route

The script-free folder is [manual-skill/tyw-daily-priorities](manual-skill/tyw-daily-priorities/). The code-capable source is [skill-source/tyw-daily-priorities](skill-source/tyw-daily-priorities/); its helper requires Node.js and a host that can execute local scripts. Do not claim it ran when using pasted instructions. Use only an import format your account currently supports; [provider setup](../../docs/PLATFORM%20SETUP.md) explains the routes and limits. Extract an archive if needed; a supplied ZIP is not proof that any provider accepts it. Keep the named folder and references together.

No app account connection is needed for this supplied-text route. Any later sending or live account update is a separate, unconfigured workflow. Native retest unavailable: desktop helper failed before UI with "The directory name is invalid. (os error 267)". No new native provider pass or screenshot obtained.

[Download the instruction-only source archive](../../packages/TYW-001-v0.3.0-instruction-only.zip). This contains the named source folder; native import remains unverified.
