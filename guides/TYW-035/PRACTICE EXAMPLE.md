# Landing page review — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

# Fictional example
Use the approval sequence even for this demo.

Audience: adults trying a first pottery class. Desired action: request a seat.
Supplied snapshot:
- Block1 / H1 / source "fictional hero excerpt": "Transform your life. Guaranteed mastery in 2 hours."
- Block2 / CTA1 / source "fictional CTA excerpt": "Submit"
- Block3 / DETAILS / source "fictional details excerpt": "Weekend clay class."
Owner facts:
- F1: "Beginner pottery class lasting 2 hours"; source "fictional owner brief"; approved_for_drafting=true.
- F2: "Request a seat; host confirms availability"; same source; approved_for_drafting=true.
- F3: "INR 900 per person, materials included"; same source; approved_for_drafting=false.

Possible review after approvals:
H1's exact quote "Guaranteed mastery in 2 hours." is unsupported by the supplied facts. Hold/remove the guarantee or request evidence. Suggested headline: "Try a 2-hour beginner pottery class" (F1), flagged for review. This does not promise mastery.
CTA1's exact quote "Submit" may leave the action unclear for first-time learners. Suggested CTA: "Request a seat" with "The host will confirm availability" (F2), flagged for review.
Do not add INR900/materials to a factual rewrite while F3 is unapproved. No live price, booking, accessibility or performance verification.
Retain all three blocks and all three fact records privately with explicit per-row needs_human_review=true. "No changes" leads to a separate final-approval question.


Original source: guides/TYW-035/skill-source/tyw-landing-page-review/references/demo.md. Keep the full skill folder and references together.
