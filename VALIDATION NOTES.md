# Validation notes

13 December 2026

- All 48 original guide folders are present, each with a one-sentence purpose and quick result check.
- The 60 copied source files (48 original buyer guides and 12 existing full starters) match their source SHA256 fingerprints in SOURCE MANIFEST.json.
- All ten new Everyday Skills passed the unmodified skill-creator structural validator using the existing project-local PyYAML dependency. An initial restricted-environment attempt could not import that dependency; rerunning with access to its existing E-drive location passed without installing a new dependency.
- Each new full starter is byte-identical to its corresponding SKILL.md. These checks establish structure and copy integrity, not behavior.
- A high-confidence token/private-key pattern scan found no matches in the prepared export. The only email/path review flag before tests was an explicitly fictional Demo.A@example.invalid address in the existing TYW-063 example. That reserved-domain example is retained as source text.
- This is not a comprehensive security scan or certification. Check functional evidence under each new skill's test-proof directory separately. Native assistant installation, human beginner acceptance and repeated reliability remain unverified unless a specific report supplies actual evidence.
- The original 48 product status values are retained. This GitHub export neither makes candidates ready for sale nor increments the original 360-recipe completion count.
- Ten new skills each completed a fictional workflow trial, with exact observed conversations and separate source fingerprints. See everyday-skills/TEST SUMMARY.md for per-skill counts and limitations. Nine current observation sets passed; Explain This Simply v0.1.1 retains one partial check and is marked Needs revision. Its initial source-fidelity issue remains in the historical proof.
- Final privacy-review flags also include provenance files containing the local author's source-file paths. These are intentional private-repository audit metadata; no credentials or actual customer/employee records were found in the reviewed export. Pattern checks do not constitute a comprehensive security audit.
- The full staged whitespace check reported existing blank lines/CRLF in copied buyer guides/starters and audit documents. Those source/evidence files are deliberately preserved, including their original fingerprints. The whitespace check for newly authored documentation excludes those copied source/evidence paths; no source text or observed transcript was normalized to silence a warning.
