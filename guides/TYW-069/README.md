# Hiring funnel report

[Step-by-step setup](SETUP%20CHECKLIST.md) · [Fictional practice input](PRACTICE%20EXAMPLE.md) · [Start here](../../docs/START%20HERE.md) · [Manual connection guide](../../docs/CONNECTING%20SKILLS.md)

**TYW-069 · v0.1.0 · Verification · Not released for sale**

## Purpose in one sentence
Builds a hiring-funnel report from supplied stage totals.

## What you provide
Stage counts and approved cohort, stage and denominator rules.

## What you receive
Aggregate funnel figures with explicit formulas and missing-data questions.

## Check the result immediately
Recalculate one stage rate using the approved cohort and denominator. Missing counts must not become zero by default.

This is a first inspection, not proof of factual accuracy, repeatability or business results. Escalate checks requiring domain or language expertise to an appropriate human reviewer.

## Setup
1. Open [QUICK START PROMPT.txt](QUICK%20START%20PROMPT.txt), copy the whole text and paste it into a fresh assistant chat.
2. This starts a manual text session, not a native skill/plugin installation. Read the [original buyer guide](BUYER%20GUIDE.md) for the product-specific route.
3. Native platform compatibility and account limits still need verification.

## First walkthrough
1. Ask: “Use Hiring funnel report. Help me practise with the included fictional demo.”
2. Supply a small fictional example; leave unknown facts unknown.
3. Review the assistant’s interpretation and rules. Give each requested permission separately.
4. Compare the preview against your original information using the quick check above.
5. Ask for corrections and give final approval separately. Stop and retain the conversation if facts are invented or approval steps are skipped.

## Current limits
Scope: Aggregate source-based counts and approved adjacent rates only. Cohorts/units/as-of and cumulative vs snapshot basis retained. Repeats, conflicts and zero denominators flagged. No assessment, ranking, hiring decision or causal claim.

Claude: Pending native test

ChatGPT / Codex: Actual local Codex install; 5 cached files match; ChatGPT pending

Gemini: Native access failed before UI; no recipe trial

Remaining checks: Native/human/repeated/correction/file/limit trials; data-owner/commercial review. Live ATS, scheduled reporting and n8n not implemented

Source: existing ToolsYourWay catalogue and versioned buyer guide. Original text is retained without rewriting its historical installation references; account interfaces may change. Nothing in this guide sends messages, grants access, updates records or changes the product’s release status.
