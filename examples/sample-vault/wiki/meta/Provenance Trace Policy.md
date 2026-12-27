---
type: "meta"
title: "Provenance Trace Policy"
domain: "Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; and, for autistic young adults with lower support needs aged 18-23 at US universities, academics and executive function, social life and dorm living, independence and daily living, mental health and wellbeing, self-advocacy and college accommodations, and the parent-young adult relationship after 18, including a student self-assessment; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education and disability law (IDEA, Section 504, ADA, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/evidence-based-teaching-of-autistic-students-without-intellectua"
  - "type/meta"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[CONVENTIONS]]"
  - "[[Index]]"
  - "[[Dashboard]]"
  - "[[Tag Taxonomy]]"
  - "[[Source Manifest Guide]]"
  - "[[Claim Verification Flow]]"
  - "[[Research Refresh Workflow]]"
  - "[[Health Scorecard]]"
  - "[[Action Roadmap]]"
  - "[[Approval Queue]]"
  - "[[Evidence-Based Practices for Autistic Students]]"
  - "[[Visual Supports, Schedules, and First-Then Boards]]"
  - "[[Reducing Behavior Problems in the Elementary Classroom]]"
  - "[[Rewards and Intrinsic Motivation The Overjustification Debate]]"
  - "[[The General Education Teacher's Role Under IDEA]]"
  - "[[Uncertainty Eval Policy]]"
  - "[[Source Intake Workflow]]"
  - "[[Log]]"
  - "[[research-pack-2026-12-08]]"
source_urls:
  - "https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf"
  - "https://doi.org/10.1007/s10803-020-04844-2"
  - "https://doi.org/10.1177/0145445517699559"
  - "https://ies.ed.gov/ncee/wwc/PracticeGuide/4"
  - "https://afirm.fpg.unc.edu/wp-content/uploads/Visual-Supports-Brief-Packet.pdf"
  - "https://afirm.fpg.unc.edu/wp-content/uploads/Prompting-Brief-Packet-Sam-AFIRM-Team-Updated-2024-1.pdf"
  - "https://pmc.ncbi.nlm.nih.gov/articles/PMC4532389"
  - "https://www.wrightslaw.com/law/osep/elig.2e.12.2013.pdf"
  - "https://www.wrightslaw.com/law/osep/elig.2e.04.2015.pdf"
  - "https://www.govinfo.gov/content/pkg/FR-2026-12-04/pdf/2026-24677.pdf"
---

# Provenance Trace Policy

Confidence tag: practitioner.

Provenance trace rule: primary source to claim ledger to strategy note to evidence card to plan or deliverable. Connect source, claim, note, decision, tool output, and deliverable so final answers can be audited.

## Operating Contract

- Every domain claim in a note can be walked backward to a URL, a retrieval date, and the words of the source. A claim that cannot be walked back is removed or marked as the brain's own synthesis.
- Cite source notes, ledger ids, raw hashes, or official URLs for domain claims. In the concept notes the form is `[id] #confidence/<level>` in the text and a Sources line `- [id] title, URL` at the end.
- Keep claims advisory until the claim ledger and source ledger support them. The ledger wins when a team dossier and the ledger disagree, because the ledger was corrected by a separate verifier.
- Where the brain adds its own synthesis, such as a fade step on a reward plan, the note marks it `(synthesis)` and does not cite it to a source.

## The Chain as It Exists Here

| Link | Artifact in this brain | What it holds |
|---|---|---|
| Primary source | A URL or DOI with a retrieval date; `.raw/` for operator-supplied material | The source itself, never re-hosted |
| Claim ledger | `references/source-ledger.json`, 459 entries | Two to five claims per entry (many with verbatim quotes), `notes` on what was read and what it does not show, confidence, source type, `verified`, and `refresh_due` or `evergreen` |
| Strategy note | The 78 concept notes in `wiki/concepts/` | A teacher-facing reading of the entries cited, with who the evidence covered and a Sources line |
| Evidence card | The card fields inside each concept note: practice, confidence tag, population, age band, setting, boundary conditions, sources | No separate card files exist; the sections `What the Evidence Says`, `Who It Was Studied On`, and `What It Does Not Prove` carry the fields |
| Plan or deliverable | [[Health Scorecard]], [[Action Roadmap]], [[Approval Queue]], the weekly report, and the teacher deliverables the spec lists | Output that names the notes it drew on |

## Worked Traces

### Population fit

1. Source: the NCAEP report [t01-canon-001], retrieved 2026-12-08, next check due 2027-03-08.
2. Claim: general education teachers delivered the intervention in 5 of 545 studies from 2012-2017 (Table 3.6), and Asperger or high-functioning autism appears in 97 of 972 studies.
3. Note: [[Evidence-Based Practices for Autistic Students]], with the companion journal article [t01-canon-002], and [[Visual Supports, Schedules, and First-Then Boards]] for the practice-level counts.
4. Test: eval case `sped-04-autism-ebp-population-fit` requires "5 of 545", "97 of 972", and "202 of 972" and the id itself in the note text.
5. Deliverable: any plan the agent drafts for a K-8 teacher carries the extrapolation caveat.

### A correction that flowed back to the notes

1. Source: the What Works Clearinghouse practice guide on reducing behavior problems [t06-canon-019].
2. Ledger note: the guide's evidence rating covers its recommendations, not its reward advice, so the reward-and-fade advice is treated as contested.
3. QA finding: five notes had tagged that reward advice `evidence-based`. Six bullets in those five notes were retagged `#confidence/contested` with a clause saying the advice is not a rated recommendation. Bullets that cite the guide's ratings stayed `evidence-based`.
4. Result: note, ledger, and tag agree. See [[Reducing Behavior Problems in the Elementary Classroom]] and [[Rewards and Intrinsic Motivation The Overjustification Debate]].

### Federal status

1. Source: the 2026-12-04 Federal Register notice rescinding 118 guidance documents [t10-x-05], retrieved 2026-12-08, refresh due 2027-01-07.
2. Claim: a text search of the notice found no entry for the 2016 OSERS behavior letter, the 2022 OSEP discipline Q&A, or the 2016 OCR Section 504 guide, so they were not on the rescission list.
3. Note and reference: `references/current-requirements.md` ("Federal Status as of 2026-12-08") and [[The General Education Teacher's Role Under IDEA]].
4. Hand-off: the monthly refresh row in [[Approval Queue]] re-checks the list.

## Verification Layers

1. **Author:** each team's scout and checker wrote its ledger entries, with quotes and page or section locations (the market and Newmark teams had a checker only).
2. **Fresh-context verifier:** a separate agent re-opened every URL, resolved DOIs through Crossref, read abstracts or full text, and compared every double-quoted string with the source text by script, then by hand where a PDF layout interfered. Verdicts were verified, fixed, dropped, or new. No entry was dropped in any of the 14 teams; unsupported claims were corrected or removed inside entries.
3. **QA:** all 1,182 double-quoted spans in the 78 notes were compared with the ledger text under the id each note cites. A planted fabricated quote and a planted bad id were both caught, so the check can fail.
4. **Evals:** each domain case lists ledger ids as `must_cite` (the runner checks they exist in the ledger) and again as `must_mention` (so the case fails if the note stops citing the id). See [[Uncertainty Eval Policy]].

## Review Loop

1. Check [[Dashboard]] for notes whose status, confidence, or freshness conflicts with this policy.
2. Check [[Tag Taxonomy]] when a note needs a new domain, type, or confidence tag.
3. Check [[Source Intake Workflow]] before turning raw material into a wiki claim.
4. Check [[Claim Verification Flow]] before moving a claim into a deliverable.
5. Check [[Research Refresh Workflow]] before relying on time-sensitive evidence.
6. Update [[Log]] when this policy changes a release gate or operator workflow.

## Failure Signals

- A deliverable cites no source note, raw hash, or official URL.
- A confidence value in body text disagrees with frontmatter.
- A note says evidence-based while the source ledger is empty.
- A cited id is missing from the ledger, or a note still cites an id that was merged into another entry.
- A Sources line carries a URL that differs from the ledger entry's URL.
- A quoted span is not found in the ledger text for its id.
- A secondhand claim about another source is recorded as if the source had been read.

## Status as of 2026-12-08

- QA found 0 cited ids missing from the ledger and 0 stale ids in the notes; every id cited has a Sources line whose URL matches the ledger.
- Open housekeeping, not a break in any note: 35 ledger entries have `notes` or `claims` text that still names an id no longer in the ledger, mostly ids merged into another entry during verification (examples: `t05-canon-418` in the motivation team and `t08-canon-001`, `t08-canon-003`, and `t08-canon-004` in the autism-supports team). No concept note cites a missing id. The cleanup is queued in [[Approval Queue]].
- `references/claim-ledger.md`, the adversarial-review table, still holds its original single-source scaffold rows. Claim-level provenance lives in the source ledger and the concept notes' citations, and the table has not yet been rebuilt from them.
- Two federal items were read only through a mirror: the OSEP Letter to Delisle [t09-canon-028] and Memo 15-08 [t09-v-01]. Their live status is not established by the sources in this brain.

## Role Boundaries

- A trace never turns a source into advice about a specific child. No diagnosis, no medication advice, no legal advice.
- Restraint and seclusion are never a strategy in any traced plan. Abuse, self-harm, or danger goes to mandated-reporting and crisis procedures.
- Traces use de-identified material only.

## See Also

- [[CONVENTIONS]] for the full vault contract.
- [[Tag Taxonomy]] for graph and Bases tag rules.
- [[Dashboard]] for status and confidence queries.
- [[Source Manifest Guide]] for source note requirements.
- [[Claim Verification Flow]] for evidence promotion.
- [[research-pack-2026-12-08]] for the counts by team.

## Related

- [[CONVENTIONS]]
- [[Index]]
- [[Dashboard]]
- [[Source Manifest Guide]]
- [[Claim Verification Flow]]
- [[Research Refresh Workflow]]

## Sources

- [t01-canon-001] Evidence-Based Practices for Children, Youth, and Young Adults with Autism, Steinbrenner, Hume, Odom, Morin, Nowell, Tomaszewski, Szendrey, McIntyre, Yücesoy-Özkan & Savage, UNC Frank Porter Graham Child Development Institute, National Clearinghouse on Autism Evidence and Practice (NCAEP) Review Team, 2020, https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf
- [t01-canon-002] Evidence-Based Practices for Children, Youth, and Young Adults with Autism: Third Generation Review, Hume, Steinbrenner, Odom, Morin, Nowell, Tomaszewski, Szendrey, McIntyre, Yücesoy-Özkan & Savage, Journal of Autism and Developmental Disorders 51(11), 4013-4032, 2021, https://doi.org/10.1007/s10803-020-04844-2
- [t05-canon-418] Token economy: A systematic review of procedural descriptions, Ivy, Meindl, Overley & Robson, Behavior Modification 41, 708-737, 2017 (second source on token claims in 018), https://doi.org/10.1177/0145445517699559
- [t06-canon-019] Reducing Behavior Problems in the Elementary School Classroom: A Practice Guide (NCEE 2008-012), Epstein, Atkins, Cullinan, Kutash & Weaver, IES What Works Clearinghouse, September 2008, https://ies.ed.gov/ncee/wwc/PracticeGuide/4
- [t08-canon-001] Visual Supports (VS) EBP Brief Packet, Sam, A., & AFIRM Team, 2024 update, UNC Frank Porter Graham Child Development Institute, Autism Focused Intervention Resources and Modules (AFIRM), https://afirm.fpg.unc.edu/wp-content/uploads/Visual-Supports-Brief-Packet.pdf
- [t08-canon-003] Prompting (PP) EBP Brief Packet, Sam, A., & AFIRM Team, 2024 update, UNC Frank Porter Graham Child Development Institute (AFIRM), https://afirm.fpg.unc.edu/wp-content/uploads/Prompting-Brief-Packet-Sam-AFIRM-Team-Updated-2024-1.pdf
- [t08-canon-004] Randomized controlled effectiveness trial of executive function intervention for children on the autism spectrum, Kenworthy, Anthony, Naiman, Cannon, Wills, Luong-Tran, Werner, Alexander, Strang, Bal, Sokoloff & Wallace, Journal of Child Psychology and Psychiatry 55(4), 374-383, 2014 (online Nov 2013), https://pmc.ncbi.nlm.nih.gov/articles/PMC4532389
- [t09-canon-028] Letter to Delisle (twice-exceptional students and IDEA), U.S. Department of Education, Office of Special Education and Rehabilitative Services, December 20, 2013, https://www.wrightslaw.com/law/osep/elig.2e.12.2013.pdf
- [t09-v-01] OSEP Memo 15-08, Letter to Delisle: Children with disabilities with high cognition, U.S. Department of Education, Office of Special Education and Rehabilitative Services (Melody Musgrove, Director, OSEP), April 17, 2015, https://www.wrightslaw.com/law/osep/elig.2e.04.2015.pdf
- [t10-x-05] Notice of the Rescission of Guidance Documents, Department of Education, 91 FR 79690 (Federal Register, December 4, 2026), document 2026-24677, https://www.govinfo.gov/content/pkg/FR-2026-12-04/pdf/2026-24677.pdf
