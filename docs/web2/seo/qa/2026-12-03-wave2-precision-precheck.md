# Knowledge Hub Phase 0 — Wave 2 terminology/accuracy precheck (2026-12-03)

## Source and scope
- Base: integrate/web2 `f95b6c5189f0b50dfea6f79b6766f0b9ac07a8bc`.
- This is intentionally independent of Draft PR #106 and Draft PR #109.
- Only six glossary JSON documents plus this note; no workflow or approval changes.
- AI precheck only. Human review remains 0/50, legal review pending, publication NO-GO.

## Changes
| slug | adjustment | rationale |
| --- | --- | --- |
| api | Remove alias `AI API` | AI APIs are a subset, not an exact synonym for API |
| vector-database | Remove `ベクトル検索` alias | Search technique vs database |
| ai-agent | Remove `エージェント` alias | Broad overloaded word; retain `LLMエージェント` |
| speech-recognition | Remove `文字起こし` alias | Transcription is an application/result, not always a synonym |
| chain-of-thought | Clarify a visible reasoning explanation is not necessarily a direct record of a model's internal processing | Avoid interpreting generated explanations as faithful access to model internals |
| human-in-the-loop | Add EU AI Act amended high-risk rule dates (2027-12-02 Annex III / 2028-08-02 Annex I); set review_days 90; add EUR-Lex source | Avoid implying high-risk obligations are already in application in Dec 2026 |

## Read-only checks / remaining gates
- Each changed JSON parsed successfully before write, with original file blob SHA as the write precondition.
- Exact six term paths changed by this PR are to be checked against the base; no source removal intended.
- A full content validation, glossary unit/theme tests, duplicate-alias scan, and CI are required on the final PR head; do not infer PASS from JSON parsing alone.
- Chain-of-thought explanation is editorial and still needs independent content review; human-in-the-loop legal interpretation needs professional legal review.
- Verify no accidental layout/markup changes, and that related terminology/SEO metadata continues to work.
- The existing 45-term AI scan is triage, not completed sentence-by-sentence source validation.
- No human approval checkbox may be ticked by automated checks.
- Do not merge, mark ready, release, or change production without separate authorization.

## Two deferred items
- `model-context-protocol`: current source references the 2026-07-28 specification; keep monitoring but do not change without a verified newer stable specification.
- `prompt-injection`: OWASP LLM01:2026 reference retained; do not change without verified authoritative updates.
