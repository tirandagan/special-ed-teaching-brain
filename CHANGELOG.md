# Changelog

## Unreleased - university extension (2026-12-26)

- Widened the scope to autistic young adults with lower support needs aged 18-23 at US universities, for parents, educators and campus staff, and students. The spec, `docs/PRODUCT_BOUNDARIES.md`, `references/safety-gates.md`, `references/product-spec.md`, `SKILL.md`, the secretary agent, the README, and every note's `domain` now carry the wider scope.
- Added 20 topic notes in six themes: the legal shift at 18, academics, social life and dorm living, independence and mental health, when the answer is always no, and wellbeing. They are listed in the Index section "Transition to University (Ages 18-23)" and in the Concepts Hub.
- Added the Student Self-Assessment Flow, its Self-Assessment Question Bank, and the Student Self-Assessment Results and Self-Help Plan deliverable: a guided check-in for students aged 18-23 that adapts to their living situation, gives no diagnosis or score, saves nothing, and stops to give 988 and campus emergency contacts when an answer suggests risk.
- Added three refusal rules (an adult student is the decision-maker; no covert monitoring of an adult; the self-assessment's limits) and five safety risks to the spec and boundary documents.
- Research: six teams (t15 to t20) captured 137 sources. Three fresh-context verifiers re-opened every source: none was dropped, 30 were corrected, 6 confidence tags were lowered, and 11 duplicates were merged, leaving 126 new ledger entries (585 in total). Verified claims from 34 CFR 300.320, Part 104 Subpart E, and Part 99 were added to the existing entries t10-canon-050, t10-canon-051, and t10-canon-056.
- Tested the self-assessment with an independent dry run (a fresh Claude worker playing three made-up students) and a literal re-test on Codex. Fixes from those tests: the exact safety questions and two fixed messages (Crisis Message and Contact Lines Message) now live in one section of the safety note; one safety-sign list that includes indirect statements, where any sign stops the check-in; an "idk" rule; a repeat safety check after high tiredness or sadness answers; honest privacy wording (the brain saves nothing, but the app may keep the chat); a runbook with exact text; five core parts per living situation with fallbacks; and question wording fixes. A final scripted Codex re-test resolved all three safety cases without guessing.
- Added 30 eval cases (49 in total, all passing), including one for indirect safety signs and "idk" answers.
- `scripts/package_release.py`: the OpenAI and Anthropic key patterns now require a token boundary, so slugs such as "risk-of-assessing-..." no longer trigger a false positive. Real keys are still caught.
- Owner decisions (2026-12-26): the WHO-5 is linked, not embedded (non-commercial license; not validated with autistic adults); "I'd rather not say" to a safety question shows crisis contacts and lets the student choose whether to continue; after a safety stop, a student who asks may get up to two practical steps that route through counseling or campus health, and no self-help plan.
- Rebuilt the sample vault and updated `tests/fixtures/sample-vault.sha256`.

## 0.2.0 - 2026-12-08

- Rewrote all 78 concept notes in `assets/template-brain/wiki/concepts/` from the verified ledger: teacher-facing guidance, evidence with ledger ids and confidence tags, who each finding was studied on, classroom moves by grade band, motivation balance, limits, contested points, and role boundaries. The concepts hub now groups them by the 12 curator themes.
- Added 16 domain-authored declarative eval cases to `tests/eval_suite.json` (motivation balance, ADHD reinforcement, attention, population fit, the vaccine myth, role boundaries, the legal floor, privacy, and more); all pass.
- Added Newmark School (Scotch Plains, NJ) as a labeled practitioner case example in 10 concept notes. No published founder framework and no outcome study of the school's model were found; the notes say so.
- Research phase complete: `references/source-ledger.json` now holds 459 verified sources across 14 teams (12 topic teams, a market team, and the Newmark case-example team). Every entry records a URL, retrieval date, source type, confidence tag, claims, and notes, and each team's entries were re-checked by a fresh-context verifier. All 78 canon targets are covered.
- Added `references/current-requirements.md`: the US federal floor for general education teachers under IDEA, Section 504, and FERPA, the federal status as of 2026-12-08, and a watch list for the 2027-01-07 refresh.
- Added `references/market-research.md`: buyer and market evidence, with a section listing what was not verified or left out.
- Added the no-credentials refusal rule (no credentials, tokens, cookies, or account secrets in repo artifacts, fixtures, or reports) to the spec, `SKILL.md`, `references/safety-gates.md`, and `docs/PRODUCT_BOUNDARIES.md`.
- Retitled one ledger entry to avoid a secret-scanner false positive.
- Added a dated research pack under `assets/template-brain/wiki/sources/`, a workflow and coverage-matrix section in each curator agent, and a complete `THIRD_PARTY_NOTICES.md`.

## 0.1.0 - 2026-12-08

- Initial Special Ed Teaching Brain scaffold generated by Brainstein. The spec was written and the scaffold generated the same day as the research phase.
