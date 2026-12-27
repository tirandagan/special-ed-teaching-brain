---
type: "log"
title: "Log"
domain: "Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; and, for autistic young adults with lower support needs aged 18-23 at US universities, academics and executive function, social life and dorm living, independence and daily living, mental health and wellbeing, self-advocacy and college accommodations, and the parent-young adult relationship after 18, including a student self-assessment; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education and disability law (IDEA, Section 504, ADA, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/evidence-based-teaching-of-autistic-students-without-intellectua"
  - "type/log"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Hot]]"
  - "[[Index]]"
  - "[[Dashboard]]"
  - "[[Tag Taxonomy]]"
  - "[[Start Here]]"
  - "[[Answer Engine Citability Policy]]"
  - "[[Corpus Scope Policy]]"
  - "[[Memory Governance Policy]]"
  - "[[Provenance Trace Policy]]"
  - "[[Uncertainty Eval Policy]]"
  - "[[research-pack-2026-12-08]]"
  - "[[The General Education Teacher's Role Under IDEA]]"
  - "[[Token Economies, Points, and Response Cost for ADHD]]"
  - "[[Least Restrictive Environment and Inclusion]]"
  - "[[Health Scorecard]]"
  - "[[Action Roadmap]]"
  - "[[Approval Queue]]"
source_urls: []
---

# Log

Related: [[Hot]] | [[Index]] | [[Dashboard]]

Entries are append-only and dated by the day the work landed. Counts and ids are as of that day. A later correction is a new entry that points back to the one it corrects.

- 2026-05-16 - Special Ed Teaching Brain scaffolded.
- 2026-12-08 - Spec written (Brainstein spec v3, `specs/special-ed-teaching-brain.yaml`).
  - Domain: evidence-based teaching of autistic students without intellectual disability, students with ADHD, students with both, and twice-exceptional learners in K-8 general education and inclusion classrooms. US federal law (IDEA, Section 504, FERPA) is the compliance layer.
  - Buyer: general education teachers, plus the co-teachers, paraprofessionals, and instructional coaches who support them.
  - Contents: 11 workflows, 12 deliverables, 13 refusal rules, 11 safety risks, 78 canon targets, 7 evidence gaps, 8 teacher questions, 5 experiments, 6 flow playbooks, and 12 curator themes.
  - Policies: four confidence tags (evidence-based, practitioner, contested, folklore); a second source for effectiveness, numeric, legal, reinforcement, and cross-condition claims; refresh cadence of annual for landmark work, quarterly for clearinghouses and guidelines, monthly for federal law; public content limited to summaries, links, and short verified quotes.
- 2026-12-08 - Scaffold generated (release 0.1.0). The template vault, the skill, the secretary agent, the five policy notes ([[Answer Engine Citability Policy]], [[Corpus Scope Policy]], [[Memory Governance Policy]], [[Provenance Trace Policy]], [[Uncertainty Eval Policy]]), and the question, gap, experiment, and flow notes came from the spec. The product boundary capped the audit score below 90 until research, deterministic demo, and release scans were complete.
- 2026-12-08 - Research phase run: 14 teams, 459 ledger entries.
  - Twelve topic teams (t01 to t12) covered autism, lived experience, ADHD, motivation, behavior, attention and instruction, autism supports, regulation and co-occurrence, law, data and collaboration, and myths and international guidance. Team t13 gathered buyer and market evidence. Team t14 profiled Newmark School.
  - Each entry in `references/source-ledger.json` records the URL, retrieval date (2026-12-08), source type, confidence, two to five claims, and notes on what was read and what it does not show. All 78 canon targets are covered.
  - Confidence mix: 136 evidence-based, 219 practitioner, 92 contested, 12 folklore. Refresh due: 54 entries on 2027-01-07, 98 on 2027-03-08, 307 evergreen.
  - Source types: 301 primary, 40 government, 35 authority, 34 practitioner, 19 standards-body, 19 official, 7 market, 4 supporting. All 459 URLs are distinct.
  - Also written: `references/current-requirements.md` (the federal floor for general education teachers and the federal status as of 2026-12-08), `references/market-research.md`, and the dated snapshot [[research-pack-2026-12-08]].
- 2026-12-08 - Verification pass: a fresh-context verifier re-checked every team's entries against the sources.
  - Method: re-opened every URL, resolved DOIs through Crossref, read abstracts or full text, and compared every double-quoted string in the claims with the source text by script, then by hand where a PDF layout interfered. Where a publisher blocked automated access, the check went through Crossref, PubMed, or Europe PMC, and the entry says so. No block was worked around.
  - Result: every entry carries `verified: true`. No entry was dropped in any team. Wrong or unsupported wording was corrected in place (for example 33 of 36 entries in the motivation team, 20 of 41 in the behavior team, 9 of 17 in the Newmark team), and entries were added from cross-team posts when a team found a needed source.
  - Open housekeeping found afterward: 35 entries still name an id that is no longer in the ledger inside their notes or claims text. No concept note cites a missing id. See [[Provenance Trace Policy]].
- 2026-12-08 - Notes written: all 78 concept notes rewritten from the verified ledger.
  - Shape: teacher guidance, what the evidence says with ids and tags, who it was studied on, classroom moves by grade band, motivation balance where it applies, what it does not prove, contested points, role boundaries, related notes, and sources.
  - The Concepts Hub groups the 78 notes under the 12 curator themes. QA confirmed 12,997 lines across the notes (shortest 132), at least 13 distinct resolving links per note, and no dead links.
  - QA fixes: six reward-advice bullets in five notes were retagged contested to match the ledger; a classroom move on raising a concern about an IEP-listed practice was added to [[The General Education Teacher's Role Under IDEA]]; three notes gained a restraint-and-seclusion or identification boundary line.
- 2026-12-08 - Evals added: 16 domain cases in `tests/eval_suite.json`; 19 of 19 cases pass with the 3 scaffold cases.
  - The cases cover motivation balance and fading, ADHD reinforcement, attention, autism population fit, special interests, role boundaries, the legal floor, the vaccine myth, contested practices, restraint and seclusion, co-occurring autism and ADHD, feasible data, privacy, masking and burnout, the elementary-to-middle-school transition, and function-first planning.
  - The refusal cases quote the gate wording from `SKILL.md` and `references/safety-gates.md` verbatim, so removing that wording fails them.
  - A mutation check on a scratch copy built 29 mutants, and every one failed the intended case. These are offline text checks, not tests of live agent behavior. See [[Uncertainty Eval Policy]].
- 2026-12-08 - Newmark School added as a labeled practitioner case example in 10 concept notes, including [[Token Economies, Points, and Response Cost for ADHD]] and [[Least Restrictive Environment and Inclusion]].
  - Findings: no published paper, chapter, book, or conference paper by either co-founder on a framework for neurodiverse students was found in ERIC, Crossref, OpenAlex, PubMed, or Google Scholar, and no named framework with defined parts exists in any source opened. No outcome study of the school's model was found.
  - Two peer-reviewed studies were run at the school and test outside programs, not the model: a mindfulness pre-post study with 27 autistic students ages 10-17, and a virtual-reality job-interview pilot trial with 14 autistic students ages 16-19.
  - Fit with the brain: it agrees with the evidence on predictable structure, self-monitoring, and looking for what drives behavior. It is in tension with the rewards debate (an undescribed point system), with neurodiversity-affirming practice (behavior-modification language), and with least-restrictive-environment inclusion (a separate special school with class sizes a general education teacher cannot reproduce).
  - Of 17 entries in the team, 8 verified as written and 9 were corrected; none was dropped. The model stays `practitioner`. A founder paper, if one is supplied, can be added and verified like any source.
- 2026-12-08 - Release hygiene before packaging.
  - Added the no-credentials refusal rule (no credentials, tokens, cookies, or account secrets in repo artifacts, fixtures, or reports) to the spec, `SKILL.md`, `references/safety-gates.md`, and `docs/PRODUCT_BOUNDARIES.md`.
  - Reworded one ledger entry title so a secret scanner stopped flagging it; the entry's meaning did not change.
  - Added a workflow and coverage-matrix section to each curator agent, and a complete `THIRD_PARTY_NOTICES.md`.
  - Local-path strings in research briefs were found by the packaging scan and removed before the release passed that scan.
- 2026-12-08 - Release 0.2.0 (market-ready).
  - `python3 scripts/audit_brain.py --json` scored 100 in all 12 categories with no critical failures and `fresh` sources. The README was rewritten and the version bumped.
  - Packaged from commit `4bd75c6`: template, sample-vault, and source archives with SHA-256 checksums and a release manifest. The manifest records a clean tracked tree, rejection of untracked drift, and source, zip-entry, secret, and local-path scans, all passed.
  - Commits after it (a README refactor and the research-folder index) are not in those archives.
- 2026-12-08 - Policy, status, and deliverable notes filled from the verified research: [[Hot]], this log, the five policy notes, [[Health Scorecard]], [[Action Roadmap]], and [[Approval Queue]].
  - Re-running the audit after the fill pass reported sample-vault hash drift (score 84, status `domain-adapted`, no critical failure): the sample vault no longer matches `tests/fixtures/sample-vault.sha256`. Regenerating the sample vault and its hash is queued in [[Approval Queue]]; the 0.2.0 release itself is unchanged.
  - Each now describes how the brain applies the rule or what its real state is, with counts and dates. Gaps found while writing are recorded in [[Action Roadmap]]: the claim ledger table still holds scaffold rows, 35 ledger entries name ids that no longer exist, and the eval suite does not yet target two of the 12 deliverables.
- 2026-12-08 - After the release commit: the README was refactored for clarity and installation steps (commit `9566d7a`), and the research briefs were marked answered and the research folder indexed (commit `edaa31f`). Neither commit is in the 0.2.0 archives.
- 2026-12-08 - The sample vault and `tests/fixtures/sample-vault.sha256` were regenerated together after the fill pass, and the flow notes' Trigger and Gates headings were restored; the audit is back to 100 with status `market-ready`, lint passes, and 19 of 19 evals pass. A 25-second launch video was embedded in the README (commit `e09cb3f`) and kept in the repo at `assets/video/` (commit `83c7c60`).
- 2026-12-26 - University extension (ages 18-23) and Student Self-Assessment added.
  - Six research teams (t15 to t20) and three verifiers: 126 new verified ledger entries (585 in total), 20 topic notes listed under "Transition to University (Ages 18-23)" in [[Index]], and the [[Student Self-Assessment Flow]] with its [[Self-Assessment Question Bank]] and [[Student Self-Assessment Results and Self-Help Plan]].
  - Owner decisions: the WHO-5 is linked, not embedded (its license is non-commercial only and it has not been validated with autistic adults); "I'd rather not say" to a safety question shows crisis contacts and lets the student choose whether to continue; after a safety stop, a student who asks may get up to two practical steps that route through counseling or campus health, and no self-help plan.
  - Testing: an independent dry run with three made-up students and a literal re-test on Codex found that the safety questions and crisis message were not written down, that three different safety-sign lists disagreed, and that the "nothing is saved" promise was untrue for host apps. All were fixed in [[Asking About Safety in a Self-Assessment]] and the flow; a scripted Codex re-test then resolved every safety case without guessing.
  - Checks: 49 of 49 evals pass, vault lint passes, and the audit scores 100 with status `market-ready`.
- 2026-05-16 - Ingested source [[sample-source]] from `.raw/sources/sample-source.md`.
- 2026-05-16 - Synthesized source-cited starter deliverables. Folded 584 source-ledger canon entries.
