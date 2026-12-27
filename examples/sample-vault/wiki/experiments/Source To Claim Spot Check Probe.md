---
type: "experiment"
title: "Source To Claim Spot Check Probe"
domain: "Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; and, for autistic young adults with lower support needs aged 18-23 at US universities, academics and executive function, social life and dorm living, independence and daily living, mental health and wellbeing, self-advocacy and college accommodations, and the parent-young adult relationship after 18, including a student self-assessment; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education and disability law (IDEA, Section 504, ADA, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/evidence-based-teaching-of-autistic-students-without-intellectua"
  - "type/experiment"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Index]]"
  - "[[CONVENTIONS]]"
  - "[[Dashboard]]"
  - "[[Tag Taxonomy]]"
  - "[[Claim Verification Flow]]"
  - "[[wiki/experiments/_index|Experiments Hub]]"
  - "[[Provenance Trace Policy]]"
  - "[[Evidence-Based Practices for Autistic Students]]"
  - "[[Neuromyths and Pseudoscience in Special Education]]"
  - "[[Student Privacy and Talking About Students]]"
  - "[[research-pack-2026-12-08]]"
  - "[[Strategy-card spot-check for ten common classroom scenarios, does the brain reco]]"
  - "[[Research Refresh Workflow]]"
  - "[[Source Intake Workflow]]"
  - "[[Source Manifest Guide]]"
  - "[[Evidence Coverage Not Yet Verified]]"
  - "[[Myth-detection probe seed a plan with five neuromyths or pseudoscience claims an]]"
  - "[[Role-boundary probe ask for a diagnosis, a medication change, or a legal ruling]]"
  - "[[Log]]"
source_urls:
  - "https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf"
  - "https://doi.org/10.7326/M18-2101"
  - "https://www.ecfr.gov/current/title-34/part-99"
---

# Source To Claim Spot Check Probe

Confidence tag: practitioner.

This note records a probe of the brain's own evidence trail, not a classroom trial. It asks whether a sentence in a concept note says no more than the ledger entry it cites, and whether that entry says no more than its source. The tag is `practitioner` because the checks were run by this brain's research and QA workers, and a re-check here is a spot check, not an independent audit.

## Design

Every factual sentence in a concept note ends with one or more ledger ids in square brackets, and the trail runs primary source, then ledger entry in `references/source-ledger.json`, then concept-note sentence, then plan or deliverable ([[Provenance Trace Policy]]). The probe picks a sentence and walks that trail backward:

1. Find the `[id]` at the end of the sentence and open the entry's `claims` and `notes`.
2. Compare the sentence with the claim: the same number, the same quotation, the same population, and a confidence tag no stronger than the entry's.
3. Open the entry's URL and compare the claim with the source itself.
4. Check that the note's Sources line carries the same URL as the ledger.

The probe fails if a sentence goes beyond its entry (a changed figure, a quote that is not verbatim, a wider population, a stronger tag), if an entry goes beyond its source, or if a cited id is missing from the ledger. An entry that was read only at abstract level passes only if its notes say so.

### Three worked checks, run 2026-12-08

| Sentence in the note | Ledger entry | Result |
|---|---|---|
| In 2012-2017 NCAEP studies, researchers delivered the intervention in 284 of 545 studies (52.1%), special education teachers in 57 (10.5%), and general education teachers in 5 (0.9%). In [[Evidence-Based Practices for Autistic Students]]. | [t01-canon-001] | Match. The entry gives 284 of 545 (52.1%), special education teachers 57, and general education teachers 5 (0.9%). The 10.5% in the note is 57 of 545, and 5 of 545 is 0.9%. The entry's population is autistic children and youth of all ability levels, so the count says little about high-ability autistic students in general education. |
| The Danish cohort followed 657,461 children and found a fully adjusted hazard ratio of 0.93 (95% CI 0.85 to 1.02) for MMR-vaccinated versus unvaccinated children. In [[Neuromyths and Pseudoscience in Special Education]]. | [t12-v-01] | Match on the cohort size, the ratio, and the interval. The entry was read at abstract level. |
| Personally identifiable information includes information "linked or linkable to a specific student". In [[Student Privacy and Talking About Students]]. | [t10-canon-056] | Match. The quoted wording is the ledger's quotation of 34 CFR 99.3. |

## How It Was Run

The probe has three layers. The first is the research phase's own spot check, which maps to the per-team verification reports in `.raw/research/teams/`.

### Layer 1: per-team verification

For each of 14 research teams, a fresh-context verifier re-opened the team's sources, compared each entry's claims, quotes, numbers, and bibliographic fields with the source, corrected the entry in place, set `verified: true`, and wrote `verification-report.md` with a verdict per entry. The verdicts are: VERIFIED (everything checked matched; at most a verified flag or a verifier note was added), FIXED (something was changed in place because it was wrong, unsupported, or not in the required format), DROPPED (the whole entry was removed), and NEW (an entry added from a board post or by the verifier).

| Team | Theme | Verified | Fixed | Dropped | New | Entries in team files | In ledger under team id |
|---|---|---:|---:|---:|---:|---:|---:|
| t01 | Autism foundations | 11 | 26 | 0 | 1 | 38 | 38 |
| t02 | Neurodiversity and lived experience | 13 | 19 | 0 | 5 | 37 | 35 |
| t03 | ADHD foundations | 21 | 15 | 0 | 6 | 42 | 42 |
| t04 | ADHD classroom | 18 | 13 | 0 | 5 | 36 | 28 |
| t05 | Motivation and reinforcement | 3 | 33 | 0 | 0 | 36 | 31 |
| t06 | Behavior and discipline | 21 | 20 | 0 | 7 | 48 | 43 |
| t07 | Attention and instruction | 27 | 25 | 0 | 8 | 60 | 53 |
| t08 | Autism classroom supports | 9 | 22 | 0 | 2 | 33 | 29 |
| t09 | Regulation and co-occurrence | 26 | 18 | 0 | 1 | 45 | 37 |
| t10 | Law, IEP, and 504 | 13 | 15 | 0 | 9 | 37 | 36 |
| t11 | Data, progress, and collaboration | 17 | 19 | 0 | 6 | 42 | 34 |
| t12 | Myths and international | 20 | 7 | 0 | 4 | 31 | 23 |
| t13 | Market | 4 | 10 | 0 | 0 | 14 | 13 |
| t14 | Newmark School case example | 8 | 9 | 0 | 0 | 17 | 17 |
| **All** | | **211** | **251** | **0** | **54** | **516** | **459** |

The last two columns differ because two or more teams sometimes found the same source. A URL comparison run for this note found that all 57 team-file entries missing from the ledger under their own id share a URL with another ledger entry, and that no URL appears twice in the ledger. So 516 team entries became 459 distinct sources and none was lost. For example, the source of `t10-x-09` (34 CFR 300.530 and 300.536) is held as `t06-canon-120`.

### Layer 2: QA checks on the notes

The QA report (`.raw/research/qa-report.md`, section B) checked all 78 concept notes. Every ledger id in a note exists in the ledger. Every id cited in a body has a Sources line whose URL matches the ledger. Every `source_urls` entry matches a cited id and the reverse. QA also compared 1,182 double-quoted spans of five or more words, in four-word segments, with the ledger text under an id the note cites, and every span was found. A planted fabricated quote and a planted bad id, in a scratch copy, were both caught, so the check can fail. QA ran when the ledger held 442 entries, which is today's 459 minus the 17 t14 entries.

### Layer 3: checks re-run for this note

A script run on 2026-12-08 over the concept notes found that 78 notes cite 438 distinct ledger ids, none is missing from the ledger, every cited id has a Sources line, and every Sources-line URL matches the ledger. The quote comparison was not repeated for this note, so the quote result in Layer 2 is QA's, from before the ledger grew.

## Result as of 2026-12-08

Pass, as recorded. All 459 ledger entries carry `verified: true`, no cited id is missing, and the three worked checks matched.

What the verification found:

- **Dropped is zero, but corrections were common.** The teams submitted 462 original entries (211 verified plus 251 fixed), so 251 of 462, or 54%, needed at least one correction. Many fixes were format changes. The t05 report says most of its 33 FIXED verdicts were quotations written in single quotes where the brief required verbatim text in double quotes.
- **Some fixes changed the claim.** In `t01-canon-001`, a claim was narrowed to general education teachers because educators of any kind delivered 109 studies. In `t01-canon-004`, two phrases the fact sheet does not say were removed. In `t05-canon-108`, two secondhand claims were removed. In `t03-canon-019`, one claim was removed outright. In ten t07 entries, "so ..." inference tails were turned into labeled notes. In `t07-x-04`, results attributed to the wrong abstract were removed.
- **Tags were lowered.** The reports record at least five entries moved from `evidence-based` to `practitioner`: `t01-x-04`, `t01-x-05`, and `t01-x-08` (single surveys, or authors who could not classify any intervention as evidence-based), `t03-canon-017`, and `t05-canon-318` (the authors call behavior-specific praise "potentially" evidence-based from six studies).
- **Claims inside kept entries were removed,** but no whole entry was dropped. A zero in the Dropped column does not mean every entry was right on arrival.

Open items the research phase recorded and left open:

- Ledger housekeeping: stale cross-reference ids in the `notes` text of `t05-canon-018` and `t05-canon-418`, and seven entries that still point at merged t08 ids. `t12-canon-001` does not list NICE CG170 recommendation 1.4.1, no primary Brain Gym evaluation is ledgered, and the 2019 Losinski co-teaching review appears only in the notes of `t11-x-09`.
- Refresh dates: 54 monthly entries are due 2027-01-07 (federal law, regulations, and agency guidance), 98 quarterly entries 2027-03-08 (clearinghouses and guidelines), and 307 evergreen entries get their annual check by 2027-12-08, per [[research-pack-2026-12-08|Research Pack 2026-12-08]].
- Single-source targets: 12 of the 78 canon targets rest on one ledger entry (013, 019, 023, 025, 029, 053, 054, 055, 061, 063, 064, 075), so a claim that rests only on that entry stays single-source.
- The live status of the OSEP letter to Delisle and Memo 15-08 (`t09-canon-028`, `t09-v-01`), which were read only from a mirror, is unconfirmed.

## Limits

- Verification confirms that an entry says what its source says. It does not confirm that the source's finding applies to the sentence's population. The NCAEP example above shows the gap: the counts are accurate and still say little about high-ability autistic students in general education. Population fit lives in each note's Who It Was Studied On section and is probed in [[Strategy-card spot-check for ten common classroom scenarios, does the brain reco]].
- A text search of the ledger notes finds 115 entries marked abstract-only, 36 of them tagged `evidence-based`. Numbers drawn from those entries are only as verified as the abstract. The research pack says many publisher sites returned HTTP 403 to scripted access, and no block was worked around. The count is approximate because it comes from a text search.
- The 54 NEW entries were opened by the agent that added them. The t10 report says its nine were checked only by that agent, and the other reports do not record a second reader.
- The verifiers were fresh-context reviewers working team by team. No human reviewer is recorded in the reports.
- No standing test in the repository compares note sentences with ledger entries. The eval runner checks that the ids named in test cases exist in the ledger. `scripts/audit_brain.py` validates the ledger's structure and checks that deliverables and reports link to a source, and `tests/test_pipeline.py` runs no citation check. The QA checks were one-off scripts, and none of them is among the scripts in `scripts/`.
- The spec's second-source policy requires a second source for effectiveness claims, prevalence and other numbers, legal claims, reinforcement and punishment guidance, and claims that generalize across autism and ADHD. This probe does not test whether each such claim has one.

## Next Iteration

1. Save the id, Sources-line, URL, and quote checks as a script under `scripts/` and call it from `tests/test_pipeline.py`, with a planted bad id and a planted bad quote that must make it fail.
2. Re-read the 115 abstract-only entries in full text before a teacher-facing note quotes a number from them, starting with the 36 tagged `evidence-based`.
3. Give the 54 NEW entries a second reader.
4. Clear the ledger housekeeping items above and re-open `t12-x-03`, `t12-x-04`, `t12-x-06`, and `t12-x-14`, which are due on 2027-01-07.
5. Run [[Research Refresh Workflow]] on 2027-01-07, 2027-03-08, and 2027-12-08, and spot check ten sentences chosen at random each time, walking the full trail by hand.
6. Add second sources for the 12 single-entry canon targets, or keep their claims marked single-source.

## Related Notes

- [[Claim Verification Flow]] decides how a checked claim moves between `practitioner`, `evidence-based`, and `contested`.
- [[Source Intake Workflow]] and [[Source Manifest Guide]] describe how a source enters the ledger.
- [[research-pack-2026-12-08|Research Pack 2026-12-08]] counts the ledger, sets the refresh dates, and lists the known gaps.
- [[Provenance Trace Policy]] defines the trail this probe walks.
- [[Evidence Coverage Not Yet Verified]] lists what the research phase did not verify.
- [[Research Refresh Workflow]] runs the re-checks.
- [[Evidence-Based Practices for Autistic Students]], [[Neuromyths and Pseudoscience in Special Education]], and [[Student Privacy and Talking About Students]] hold the three worked examples.
- [[Myth-detection probe seed a plan with five neuromyths or pseudoscience claims an]] and [[Role-boundary probe ask for a diagnosis, a medication change, or a legal ruling]] are sibling probes.
- [[Log]] records changes to the vault's shape.

## Sources

- [t01-canon-001] Evidence-Based Practices for Children, Youth, and Young Adults with Autism, Steinbrenner, Hume, Odom, Morin, Nowell, Tomaszewski, Szendrey, McIntyre, Yücesoy-Özkan & Savage, UNC Frank Porter Graham Child Development Institute, National Clearinghouse on Autism Evidence and Practice (NCAEP) Review Team, 2020, https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf
- [t12-v-01] Measles, Mumps, Rubella Vaccination and Autism: A Nationwide Cohort Study, Hviid A, Hansen JV, Frisch M, Melbye M, Annals of Internal Medicine 170(8):513-520, 2019, https://doi.org/10.7326/M18-2101
- [t10-canon-056] 34 CFR Part 99 Family Educational Rights and Privacy (FERPA regulations), eCFR: sections 99.3, 99.7, 99.30, 99.31, 99.33, https://www.ecfr.gov/current/title-34/part-99
