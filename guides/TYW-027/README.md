# Pipeline hygiene

[Step-by-step setup](SETUP%20CHECKLIST.md) · [Fictional practice input](PRACTICE%20EXAMPLE.md) · [Start here](../../docs/START%20HERE.md) · [Manual connection guide](../../docs/CONNECTING%20SKILLS.md)

**TYW-027 · v0.1.0 · Verification · Not released for sale**

## Purpose in one sentence
Checks a sales pipeline snapshot for missing or stale information.

## What you provide
Deal records, approved stages, dates and staleness rules.

## What you receive
A pipeline cleanup report; the live CRM is not updated.

## Check the result immediately
Trace each missing-field or stale-deal flag to the approved rule and supplied date. Confirm that the live CRM remains unchanged.

This is a first inspection, not proof of factual accuracy, repeatability or business results. Escalate checks requiring domain or language expertise to an appropriate human reviewer.

## Setup
1. Read the [original buyer guide](BUYER%20GUIDE.md). It explains the package format and product-specific installation limits.
2. Use the supported format and keep supporting resources together. A chat upload alone is not a native installation.
3. Some candidates include code helpers; a universal one-click installation route has not been established. This repository holds guides, not every complete install package.

## First walkthrough
1. Ask: “Use Pipeline hygiene. Help me practise with the included fictional demo.”
2. Supply a small fictional example; leave unknown facts unknown.
3. Review the assistant’s interpretation and rules. Give each requested permission separately.
4. Compare the preview against your original information using the quick check above.
5. Ask for corrections and give final approval separately. Stop and retain the conversation if facts are invented or approval steps are skipped.

## Current limits
Scope: Supplied pipeline snapshot only. 5 occurrences in controlled trials. Flags missing fields, stale activity and overdue dates; retains duplicates/raw data; all need human review. No CRM write, messages or forecasting. Native test could not start.

Claude: Pending native test

ChatGPT / Codex: Actual local Codex install; 5 cached files match; ChatGPT pending

Gemini: Native testing unavailable; browser runtime failed before trial

Remaining checks: Native/human/repeated fresh-context trials; source accuracy; live CRM/n8n not implemented; commercial review

Source: existing ToolsYourWay catalogue and versioned buyer guide. Original text is retained without rewriting its historical installation references; account interfaces may change. Nothing in this guide sends messages, grants access, updates records or changes the product’s release status.
