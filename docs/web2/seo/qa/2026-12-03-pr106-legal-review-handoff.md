# PR #106 — Legal/editorial reviewer handoff (2026-12-03)

**Status: HUMAN_REVIEW 0/50; LEGAL_REVIEW PENDING; PUBLICATION NO-GO.**
Use this as a routing sheet; it is not a legal opinion, human review completion record, or public release approval.

## Immutable review target and existing evidence
- PR: https://github.com/ateliestatea-bot/omochix/pull/106
- Base: `integrate/web2`, `f95b6c5189f0b50dfea6f79b6766f0b9ac07a8bc`
- Candidate HEAD: `d380346ad928cf1394e4a2b1bb4bcc60078fb7e0`
- Five amended entries: `eu-ai-act`, `ai-governance`, `ai-literacy`, `deepfake`, `ai-copyright`.
- Claim-by-claim AI audit: `docs/web2/seo/research/2026-12-01-wave1-content-fixes.md` (43 rows; 37 supported, 3 partially supported, 3 editorial suggestions not supported by a dedicated source). This is AI evidence only.
- Full post-edit source text, per-term source URLs, and uncompleted reviewer fields: `docs/web2/seo/qa/2026-12-01-wave1-content-fixes.md`. Do not review stale extracts from the 2026-11-30 general checklist.
- Follow-up PR #109 changes four of these terms and sits on PR #106, so its eventual contribution must be reviewed separately before combined release.

## Legal-review assignments
| Term | Primary legal/editorial questions for human review | Suggested primary sources | Status |
| --- | --- | --- | --- |
| `eu-ai-act` | Amendments and entry/application dates; banned practice scope and conditions; Annex I vs Annex III dates; Article 50 transitional obligation; extraterritorial reach under Article 2 | EUR-Lex consolidated: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02024R1689-20260727 ; amending regulation: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=OJ:L_202601744 ; EC timeline: https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act | PENDING |
| `ai-governance` | Check NIST/OECD descriptive claims vs Japan's nonbinding AI business guidelines; 2026-03-31 version 1.2 and definition; check examples are editorial advice rather than mandatory law | METI: https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/20260331_report.html ; NIST: https://www.nist.gov/itl/ai-risk-management-framework | PENDING |
| `ai-literacy` | Distinguish providers/deployers from consumer users; revised Article 4 wording vs original 2025-02-02 applicability date; avoid turning guidance into an unqualified universal mandate | EC Article 3: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3 ; Article 4: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-4 ; EUR-Lex consolidated act | PENDING |
| `deepfake` | Article 3 definition, deployer disclosure under Article 50 and exceptions, modified prohibition conditions/effective date, scope of examples/risks | EC Article 50: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50 ; Article 3; 2026/1744 amendment | PENDING |
| `ai-copyright` | Japanese Copyright Act Article 30-4 non-enjoyment use and exception, coexistence of enjoyment purpose, similarity/dependence test, whether Agency guidance's nonbinding status is stated correctly | e-Gov: https://laws.e-gov.go.jp/law/345AC0000000048 ; Agency: https://www.bunka.go.jp/seisaku/chosakuken/aiandcopyright.html ; committee paper: https://www.bunka.go.jp/seisaku/bunkashingikai/chosakuken/pdf/94037901_01.pdf | PENDING |

## Additional reviewer attention
- Some general examples/advice in `ai-governance`, `deepfake`, and `ai-copyright` do not have a dedicated source; human reviewer must classify as reasonable advice, request a source, or revise.
- The original AI audit records uncertainties and inference for some cross-border and general legal claims. Independently confirm these; do not change an AI status to a human decision.
- The general Wave 1 checklist is historically stale for these five entries. The 2026-12-01 post-edit QA is the proper baseline.
- PR #109's removal of overbroad aliases and the revised EU AI Act summary has **not** been incorporated into PR #106. Review the combined final state only after the PRs are properly reconciled and revalidated.
- Verify current effective law on the actual review date, not only `checked_on` from December 1.

## Checklist — actual human/legal reviewer only
- [ ] Confirm reviewer identity, role, review date, and precise reviewed SHA
- [ ] Open each primary source; map every legal statement to a provision and an applicable date
- [ ] Distinguish law from nonbinding guidelines, editorial tips, and predictions
- [ ] Confirm no legal characterization exceeds the cited text; request edits if necessary
- [ ] Confirm Wave 1's five JSON documents remain the reviewed revision
- [ ] Identify any additional review needed when incorporating PR #109
- [ ] Record a legal verdict (approve / revise / hold), evidence, and reviewer signature
- [ ] Record separate editor verdict and do not treat it as a legal verdict
- [ ] Leave public release NO-GO pending explicit separate authorization

| Sign-off | Human to complete |
| --- | --- |
| Legal reviewer / qualification | |
| Reviewer date (JST) | |
| Reviewed PR HEAD / file versions | |
| Legal decision (approve / revise / hold) | |
| Required changes / specific provisions | |
| Editorial reviewer / date / verdict | |
| Owner release approval (separate later step) | |

## Current guardrails
PR #106 remains Draft and unmerged. PR #109 remains Draft and depends on PR #106. No changes to the WordPress site, public switch, `approval/` markers, CI workflow, or deployment are authorized by this handoff.
