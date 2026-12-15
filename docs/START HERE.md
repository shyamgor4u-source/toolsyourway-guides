# Start here — one skill at a time

The [second role-skill batch](../role-skills/README.md#batch-2---15-december-2026) adds phased role planning, a text sales pitch and demo preparation. Open a product guide first; each has its own complete starter, practice and test evidence.

For the first Recruitment/HR/Sales build batch, open [the role-skill guides](../role-skills/README.md). Follow their extra evidence-ledger approval and separate preview-permission steps. Their test reports distinguish controlled text behavior from native installation.

Prefer a printable guide? [Open the installation PDF](../output/pdf/ToolsYourWay_User_Installation_Guide.pdf) for Claude, ChatGPT and Gemini. It includes practice examples and clearly separates documented setup from observed product testing.

**Start with skills whose purpose fits in one sentence and whose results you can check immediately.**

These files are development candidates. Read [READINESS.md](READINESS.md) before choosing a product. A structure check or one fictional case does not mean every assistant account has passed.

## Easiest first run: an Everyday Skill

1. Open [Everyday Skills](../everyday-skills/README.md). Pick **Polish My Email**, **Notes to Checklist** or **Explain This Simply** for a small fictional practice.
2. Open that skill’s README. Check its one-sentence purpose, required input and expected output.
3. Open **QUICK START PROMPT.txt**. In GitHub, use **Raw** to view the file without the surrounding page, then copy all the instructions. Do not copy only the description.
4. Sign in to your chosen assistant and open a fresh chat. Paste the complete instructions. This is a manual guided session, not a native installation or an app connection.
5. Wait for the first question. Answer it using the skill’s **PRACTICE EXAMPLE.md**, or follow its **EXAMPLE WALKTHROUGH.md** for an actual observed case.
6. Read the restatement and give permission for a preview. If something is wrong, correct it before permitting processing.
7. Compare the preview with your source using the README’s quick check. Ask for changes. Saying **No changes** should still lead to a separate final-approval question.
8. Give final approval only after checking the result. Save the complete final text. Stop if facts are invented, a refusal is ignored, or approvals are skipped.

## For one of the original 48 products

Open its **SETUP CHECKLIST.md** and **PRACTICE EXAMPLE.md**. The repository now includes its complete named skill-source folder, supporting references and the 14 original input templates that exist in the source packages. Thirty-nine original products have full text starters: twelve existing, twenty-six combined from source Markdown, and the new script-free TYW-001 starter. The first ten original products include helper code; follow their requirements and do not claim execution if a helper cannot run. Optional helpers mentioned in historical buyer guides outside these copied skill folders are not included unless present in the listed source manifest.

## What “connect” means here

- To **start a skill**, load its instructions using the route above or an account-supported native route.
- To **connect skills**, manually pass a checked output to the next skill. See [CONNECTING SKILLS.md](CONNECTING%20SKILLS.md).
- To **connect an app account**, the workflow needs a real supported connector and authorization. These text-only Everyday Skills have no such integration and need no Gmail, Drive, calendar, CRM or n8n account connection.

```mermaid
flowchart LR
    A[Choose one skill] --> B[Load complete instructions]
    B --> C[Give fictional input]
    C --> D[Approve preview]
    D --> E[Check result]
    E --> F[Give final approval]
    F --> G[Save text or approve a manual handoff]
```

*This diagram explains the process. It is not a screenshot or proof of a native app trial.*

## If it does not work

- Wrong behavior: start a new chat with only that skill and its complete instructions. Keep the failed conversation; do not silently count the retry as the original pass.
- Missing feature or upload control: check [PLATFORM SETUP.md](PLATFORM%20SETUP.md) and your account’s official documentation. Use the manual route for practice where suitable; do not call it installed.
- Missing helper or unsupported scripts: stop that execution route. A plausible explanation does not establish that code ran.
- Skipped approvals or invented facts: stop the trial and report the product ID, version, platform and a de-identified excerpt.
- Limit or charge: follow your account’s plan and provider terms. No universal free-use promise is made.

Keep real credentials and unnecessary employee/customer information out of practice inputs. Nothing in this guide authorizes sending, publishing, importing records or changing accounts.


## Gemini adaptations added 14 December 2026

[Browse the ten Gemini-oriented adaptations](../gemini-adapters/README.md). They preserve the uploaded source separately and include complete starters, single-skill archives and static checks. New adapter v0.2.0 behavior and native compatibility remain unverified; the original products and their test history remain separate.
