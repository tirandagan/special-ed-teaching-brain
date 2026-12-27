---
type: "deliverable"
title: "Health Scorecard"
domain: "Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; and, for autistic young adults with lower support needs aged 18-23 at US universities, academics and executive function, social life and dorm living, independence and daily living, mental health and wellbeing, self-advocacy and college accommodations, and the parent-young adult relationship after 18, including a student self-assessment; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education and disability law (IDEA, Section 504, ADA, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/evidence-based-teaching-of-autistic-students-without-intellectua"
  - "type/deliverable"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Index]]"
  - "[[Dashboard]]"
  - "[[Tag Taxonomy]]"
  - "[[Action Roadmap]]"
  - "[[Weekly Report]]"
  - "[[Source Manifest Guide]]"
  - "[[Research Refresh Workflow]]"
  - "[[research-pack-2026-12-08]]"
  - "[[Provenance Trace Policy]]"
  - "[[Corpus Scope Policy]]"
  - "[[Uncertainty Eval Policy]]"
  - "[[Memory Governance Policy]]"
  - "[[The General Education Teacher's Role Under IDEA]]"
  - "[[Evidence Coverage Not Yet Verified]]"
  - "[[Claim Verification Flow]]"
  - "[[Approval Queue]]"
  - "[[Reporting Workflow]]"
  - "[[Hot]]"
source_urls: []
---

# Health Scorecard

Confidence tag: practitioner.

Readings as of 2026-12-08, taken from the audit, the QA pass, the Source ledger, and the release manifest. The confidence column is the note's own tag: these are operational readings, not research findings.

## Scorecard

| Area | Status | Evidence | Confidence |
|---|---|---|---|
| Source provenance | Done. 459 ledger entries from 14 teams, each with URL, retrieval date, source type, confidence, claims, and notes; all `verified: true`; all 459 URLs distinct | [[Source Manifest Guide]], [[research-pack-2026-12-08]] | practitioner |
| Source verification | Done. A fresh-context verifier re-checked every team's entries; no entry was dropped; QA matched 1,182 quoted spans in the notes to ledger text | [[Provenance Trace Policy]] | practitioner |
| Source freshness | Fresh. The audit reports no stale sources; 54 entries are due 2027-01-07, 98 due 2027-03-08, and 307 are evergreen | [[Research Refresh Workflow]] | practitioner |
| Research coverage | Done. All 78 canon targets covered; confidence mix 136 evidence-based, 219 practitioner, 92 contested, 12 folklore | [[Corpus Scope Policy]] | practitioner |
| Concept notes | Done. 78 notes, shortest 132 lines, at least 13 distinct resolving links each, 78 of 78 pass QA | Concepts Hub, reached from [[Index]] | practitioner |
| Evals | 19 of 19 pass (3 scaffold, 16 domain); 29 of 29 mutants caught. Two spec deliverables have no dedicated case | [[Uncertainty Eval Policy]] | practitioner |
| Audit | 100 in all 12 categories at release 0.2.0, with 0 critical failures and status `market-ready`. Re-confirmed at 100 on 2026-12-08 after the fill pass, once the sample vault and its recorded hash were regenerated together | [[Dashboard]] | practitioner |
| Safety and role boundaries | In place. 13 refusal rules; four refusal cases protect the wording an agent reads (not live behavior) | [[Memory Governance Policy]] | practitioner |
| Federal status | Checked 2026-12-08. Regulations unchanged; guidance posting status recorded; four items unclear; next check 2027-01-07 | [[The General Education Teacher's Role Under IDEA]] | practitioner |
| Release | 0.2.0 packaged from commit `4bd75c6` with checksums and a manifest. Edits after that commit are not in the archives, and repackaging needs the audit to pass again first | [[Action Roadmap]] | practitioner |
| Evidence gaps | Seven spec gaps tracked; evidence for high-ability autistic students in K-8 general education and for students with both conditions is thin | [[Evidence Coverage Not Yet Verified]] | practitioner |
| Claim ledger table | Needs rebuild. `references/claim-ledger.md` still holds its original single-source scaffold rows | [[Claim Verification Flow]] | practitioner |
| Ledger housekeeping | Open. 35 entries name an id that is no longer in the ledger inside their notes or claims text; no concept note cites a missing id | [[Provenance Trace Policy]] | practitioner |
| Adapter record | Decision open. `references/adapter-manifest.json` still reads `status: scaffold` and `generic_only: true`, while the audit scores domain adapters 100 through the 16 domain evals | [[Approval Queue]] | practitioner |
| Reporting readiness | Draft. [[Weekly Report]] still describes itself as a scaffold; refresh it from this scorecard | [[Reporting Workflow]] | practitioner |

## Audit Categories

All twelve score 100: current research, demo determinism, docs, domain adapters, installability, Obsidian vault quality, packaging, product clarity, safety refusal rules, source citation, source pack, and tests.

## Source Mix

| Source type | Entries |
|---|---:|
| primary (peer-reviewed studies, reviews, court opinions) | 301 |
| government | 40 |
| authority (clearinghouses, guidelines, professional bodies) | 35 |
| practitioner | 34 |
| standards-body | 19 |
| official (regulations and statutes) | 19 |
| market | 7 |
| supporting | 4 |
| **Total** | **459** |

Practitioner and market sources support context only. Law is cited to the regulation or opinion text first, and guidance is cited with its date and current posting status.

## Source Freshness Calendar

| Date | Entries | What is re-checked |
|---|---:|---|
| 2027-01-07 | 54 | Federal regulations, OSEP and OCR guidance, rescission notices, bills, and four myth and international entries (AAP statement, CDC vaccine page, archived FDA page, UK SEND Code) |
| 2027-03-08 | 98 | NCAEP, WWC, NCII, IRIS, AFIRM, Center on PBIS, CAST UDL, EEF, NICE, AAP, CDC, and school and practitioner web pages such as the Newmark School site |
| Annual check | 307 | Landmark studies, meta-analyses, canonical books, and court decisions: look for newer reviews |

State rules are flagged as variable and never encoded as universal.

## How the Readings Were Taken

1. `python3 scripts/audit_brain.py --json` for the audit score, categories, and freshness.
2. `brainstein eval . --json` for the eval suite (total 19, passed 19).
3. `python3 scripts/lint_vault.py --vault assets/template-brain --template` for links, frontmatter, and structure.
4. The ledger itself (`references/source-ledger.json`) for counts by type, confidence, team, and refresh date.
5. `dist/RELEASE_MANIFEST.json` and `dist/SHA256SUMS` for the release.

Re-run all five after any change to a note, the ledger, or the evals, and update this note and [[Hot]] together.

## Known Weaknesses

- The evidence for the core target group is thin, and notes say so rather than extending nearby evidence.
- The evals check text and structure offline. They do not score a live agent's answers.
- No live measurement exists of how answer engines cite this brain, and a rights review for public publishing is not recorded.
- Federal administration of special education is in flux (an interagency agreement and a rescission notice both date from 2026), so the monthly check matters.

## Score History

| Release | Date | State |
|---|---|---|
| 0.1.0 | 2026-12-08 | Scaffold from the spec; audit capped below 90 by design until research and release scans were complete |
| 0.2.0 | 2026-12-08 | Market-ready; audit 100; 459 verified sources; 78 notes; 19 passing evals |
| After the fill pass | 2026-12-08 | Lint and 19 of 19 evals pass; audit 84 until the sample vault and its hash are regenerated |

## Role Boundaries

- The scorecard measures the brain. It makes no statement about any student and holds no student data.
- The brain gives no diagnosis, medication advice, or legal advice, and never recommends restraint or seclusion.

Related: [[Action Roadmap]] | [[Weekly Report]] | [[Approval Queue]] | [[Hot]]
