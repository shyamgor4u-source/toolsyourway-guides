# Connect skills step by step — a manual handoff

The current collection does not include an automatic multi-agent runtime. A skill is a set of instructions used by an assistant. Connecting two here means copying an approved result from one guided chat to the next. It does not link accounts, start background workers or transfer data automatically.

## Example: notes → checklist → work update → polished email

This is an illustrative manual sequence, not a newly tested end-to-end integration. The individual Everyday Skill cases have separate test reports.

| Step | Full starter | Observed individual example |
|---|---|---|
| Notes to Checklist | [Open starter](../everyday-skills/notes-to-checklist/QUICK%20START%20PROMPT.txt) | [Walkthrough](../everyday-skills/notes-to-checklist/EXAMPLE%20WALKTHROUGH.md) |
| Write My Work Update | [Open starter](../everyday-skills/write-my-work-update/QUICK%20START%20PROMPT.txt) | [Walkthrough](../everyday-skills/write-my-work-update/EXAMPLE%20WALKTHROUGH.md) |
| Polish My Email | [Open starter](../everyday-skills/polish-my-email/QUICK%20START%20PROMPT.txt) | [Walkthrough](../everyday-skills/polish-my-email/EXAMPLE%20WALKTHROUGH.md) |

### 1. Start Notes to Checklist

Load its complete starter in a new chat. When asked, supply this fictional input:

> N1: Draft guide completed on 9 December 2026. N2: Review is still pending. N3: Ask for a sample delivery estimate; owner undecided and no date agreed.

Give preview permission separately. Review the source links, missing owner and lack of agreed date. Give final approval only after the result is correct.

### 2. Prepare the handoff yourself

Choose only information the next task needs. Do not transfer private review notes or an unapproved draft by accident. Keep uncertainties and source labels with the content. For example:

```text
Approved handoff for a fictional work update:
Reporting period: 7–11 December 2026.
N1: Draft guide completed on 9 December.
N2: Review is pending.
N3: Asking for a sample delivery estimate is a proposed next step.
Owner and delivery date are unknown. Do not invent them.
Nothing has been sent or scheduled.
```

This is a suggested handoff format, not evidence that the previous skill produced or approved these exact words. Check it against your actual approved result.

### 3. Start Write My Work Update

Open a fresh chat, load its full starter and answer its outcome question. Paste your checked handoff. Separately permit the preview. Confirm that completed, pending and proposed items remain distinct. Give final approval only after checking the output.

### 4. Start Polish My Email

In another fresh chat, load that starter. Give it the approved update and ask for an internal email draft. Confirm audience/tone, then permit its preview. The draft must retain pending status and unknown dates, without inventing promises. Approve its final separately.

### 5. Stop before an external action

These skills do not send the email. Copy a checked draft to your mail app yourself if you choose. Sending, publishing, calendar booking and CRM changes need separate authorization and a genuinely implemented integration.

```mermaid
flowchart LR
    A[Notes to Checklist] --> B[Human checks and approves handoff]
    B --> C[Write My Work Update]
    C --> D[Human checks and approves handoff]
    D --> E[Polish My Email]
    E --> F[Human reviews final draft]
```

*Process illustration, not a screenshot or claim of independently running agents.*

## Before every handoff

- Is the result final and explicitly approved?
- Does the next task need every field you plan to copy?
- Are source labels, caveats, missing owners and unknown dates retained?
- Have you removed unnecessary personal data, credentials and internal notes?
- Does the receiving skill ask for its own permission before processing?

If a previous result changes, reconfirm the handoff and obtain fresh permission before redrafting affected work. Do not claim the skills share memory or can retrieve another chat unless that functionality is actually implemented and verified.
