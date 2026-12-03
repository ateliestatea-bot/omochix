# Knowledge Hub / SEO-4 Wave 1 editorial follow-up (2026-12-03)

## Scope and safety
- Stacked on PR #106 HEAD `d380346ad928cf1394e4a2b1bb4bcc60078fb7e0`; this branch is **not** a replacement for PR #106.
- Four term JSON files only, plus this audit note. No CI, approval, main, WordPress, DB, release, or deployment changes.
- AI editorial precheck only; **human review 0/50** and legal review **PENDING** remain unchanged.

## Changes
1. `ai-copyright`: remove `著作権法第30条の4` from aliases (a related provision rather than an exact alternative term); retain discussion in the article.
2. `ai-governance`: remove `AIリスク管理` and `AIリスクマネジメント` from exact aliases because they are narrower concepts; set `review_days` from 180 to 90 to revisit the version-specific national guidance.
3. `deepfake`: remove `偽動画` as an imprecise alias (deepfakes also include image/audio); retain `ディープフェイク動画`.
4. `eu-ai-act`: replace oversimplified four-tier summary with a description of prohibitions, high-risk requirements, and transparency, and clarify that the risk grouping is illustrative, not exhaustive.

## QA required before any merge
- Run `validate-content.php --release` and glossary unit/theme tests on the final HEAD.
- Verify that empty `aliases: []` is supported by schema, frontend, and search; if not, revise before merge.
- Confirm all expected category, source, date, and cross-link fields are unchanged.
- Human/independent legal review remains required for legislative descriptions. Never mark a checklist box as reviewed by a person on the strength of AI review.
- Do **not** merge this stacked PR until PR #106 is independently approved and merged (or deliberately retargeted and independently audited).

## Not done
- Human checkboxes, approval files, production release, and PR #106 modifications.
