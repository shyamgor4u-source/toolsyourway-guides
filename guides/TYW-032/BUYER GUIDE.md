# ToolsYourWay UTM Link Builder
TYW-032 / v0.1.0 / private review candidate — not ready to sell

Prepare campaign-tagged URL strings from labels you supply. Keep an existing page's non-UTM query and fragment intact, and stop for conflicting tracking parameters. Link construction is not proof that clicks or analytics reports will work.

1. Start a fresh assistant chat. For manual use, paste SKILL.md and its two reference files, then say "Use ToolsYourWay UTM Link Builder. Try the fictional demo first." This is a prompt fallback, not native installation. Basic use needs no code or JSON.
2. Answer one question at a time. Supply ordinary landing-page URLs you may tag, exact source/medium/campaign labels and a source reference. Choose optional term/content only if needed. Confirm naming case; do not pre-encode labels.
3. Review all original fields and conflicts. Approve the interpretation first; then separately approve building a preview. Existing UTM or gclid/dclid query keys must lead to a clarification, not an overwrite.
4. Compare the fictional demo with its printed expected link. For your own manual run use at most ten rows. Check that space becomes %20, plus becomes %2B and the original query/fragment remain intact.
5. Request changes if needed. "No changes" must lead to a separate final-approval question. Approval of a preview is not permission to publish/send links, launch ads or connect analytics.

The original-to-output ledger includes source notes and may be private. Share only separately reviewed link strings through a later authorized action. URLs are visible to people and systems receiving them: keep secrets and personal details out of labels and base URLs. Signed, one-time, payment, login and password-reset links are outside this builder's scope.

The Instruction-only Skill ZIP contains three Markdown files for hosts accepting that format; native acceptance/behavior remain unverified. The Codex plugin is a separate local format. No universal install-once claim is made.

## Optional offline checker
The full review bundle has Optional tools/check-utm.cjs, run-utm.cjs, READ ME.md and fictional actual input/output. Requires Node.js only for this optional route; the script-free skill installs neither scripts nor Node.js.
A capable reviewer can map approved data, request separate execution approval and run up to1000 rows offline. No destination is opened. Full JSON retains private originals; only reviewed link strings are candidates for later sharing. Basic manual use needs no commands.

## Troubleshooting and limits
Missing labels, duplicate record IDs, invalid URLs, padded labels or existing tracking keys need clarification. Do not silently trim/lowercase, choose a duplicate or remove parameters. Some servers/signatures/routes can break when parameters are added even if existing bytes stay unchanged; destination and tracking tests remain necessary.
If consent is refused, pause. Keep any checker error, correct input and approve retries. Discard unwanted output to undo it; uninstall native packages through host controls. No background job or shortener exists.
This basic version supports five UTM fields, not every analytics/ad-platform option. It does not configure Analytics, consent, redirects or reporting. Official guidance: [Google campaign URLs](https://support.google.com/analytics/answer/10917952?hl=en).
Supplied-text construction needs no paid API, hosting or analytics login. Your assistant plan, quotas and data terms apply; universal free availability is not guaranteed.
Native Claude/Gemini/ChatGPT, beginner, repeated-run, file-permission, destination/tracking and live integration tests remain open. Buyer value, licence, price, support/refund terms and release require owner review.
