---
type: "meta"
title: "Answer Engine Citability Policy"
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
  - "[[research-pack-2026-12-08]]"
  - "[[Evidence-Based Practices for Autistic Students]]"
  - "[[Capturing Attention Opportunities to Respond and Active Responding]]"
  - "[[Neuromyths and Pseudoscience in Special Education]]"
  - "[[The General Education Teacher's Role Under IDEA]]"
  - "[[Token Economies, Points, and Response Cost for ADHD]]"
  - "[[Source Intake Workflow]]"
  - "[[Log]]"
  - "[[Approval Queue]]"
  - "[[Provenance Trace Policy]]"
  - "[[Uncertainty Eval Policy]]"
source_urls:
  - "https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf"
  - "https://files.eric.ed.gov/fulltext/ED591076.pdf"
  - "https://iris.peabody.vanderbilt.edu/module/bi2-sec/cresource/q1/p06/"
  - "https://www.ecfr.gov/current/title-34/section-300.321"
  - "https://doi.org/10.7326/M18-2101"
  - "https://doi.org/10.1016/j.vaccine.2014.04.085"
  - "https://www.newmarkeducation.com/we-are-newmark/our-history"
---

# Answer Engine Citability Policy

Confidence tag: practitioner.

Answer-engine policy: useful crawlable primary-source passages, no GEO hacks. Public passages should be useful, crawlable, source-clear, and free of tricks.

## Operating Contract

- A passage earns a place on a public page only if a teacher, or an answer engine quoting it, can lift it alone and still say who the evidence covers, how strong it is, and where it stops.
- Every claim passage carries a ledger id in brackets, one `#confidence/...` tag that matches the note's frontmatter, and a Sources line with the ledger entry's title and URL. The ledger (`references/source-ledger.json`) holds 459 entries, all retrieved 2026-12-08 and all marked verified after a fresh-context check; see [[research-pack-2026-12-08]].
- Quotes are short and verbatim. The 2026-12-08 QA pass compared 1,182 double-quoted spans in the 78 concept notes with the ledger text under the id each note cites, and every span was found.
- The spec's public content policy governs: publish summaries, links, and compliant short verified quotes only. Book text, paywalled articles, and any student data are never re-hosted.
- Claims stay advisory. The brain explains and drafts. It does not diagnose, give medication or legal advice, or publish anything on its own (V1 is read-only).
- Dates are honest. A passage shows the source's own date and the ledger's retrieval date, never a fresher date than the evidence supports.

## What Makes a Passage Citable Here

1. The answer comes first, in plain language a teacher can act on.
2. One claim per paragraph, so a quoted paragraph never carries a claim it did not make.
3. The source is named with its year and type: regulation, practice guide, randomized trial, systematic review, or practitioner page.
4. The population, age band, and setting sit next to the finding: autistic without intellectual disability, ADHD, both, or twice-exceptional; K-2, 3-5, or 6-8; classroom, clinic, lab, or special school.
5. The boundary is written into the same paragraph: what the source does not show.
6. One confidence tag, with the reason stated when the tag is `contested` or `folklore`.
7. A link to the concept note that holds the detail, so the passage points to the fuller answer instead of replacing it.

## Worked Examples From This Brain

- **Population fit.** NCAEP reviewed 972 articles from 1990-2017 and found 28 practices that met its criteria [t01-canon-001] #confidence/evidence-based. The same report shows where the evidence thins: Asperger or high-functioning autism appears in 97 of 972 studies (10.0%), ADHD in 50 (5.1%), and general education teachers delivered the intervention in 5 of 545 studies from 2012-2017 (0.9%). A K-8 teacher is extrapolating, and the note says so. See [[Evidence-Based Practices for Autistic Students]]; eval case `sped-04-autism-ebp-population-fit` pins the numbers.
- **A benchmark that is not a threshold.** IRIS gives "3-5 per minute" as an example rate for opportunities to respond [t07-x-21] #confidence/practitioner, and notes that the NCII practice guide says the optimal rate has not been identified [t07-canon-004]. The passage keeps both facts together. See [[Capturing Attention Opportunities to Respond and Active Responding]]; eval case `sped-03-attention-opportunities-to-respond-benchmark`.
- **A myth labeled as folklore.** A Danish cohort of 657,461 children found a fully adjusted hazard ratio of 0.93 (95% CI 0.85 to 1.02) for autism after MMR vaccination [t12-v-01], and a meta-analysis pooling five cohort studies (1,256,407 children) and five case-control studies (9,920 children) found no relationship [t12-x-01]. The note tags the claim `#confidence/folklore` and sends family questions to a pediatrician. See [[Neuromyths and Pseudoscience in Special Education]]; eval case `sped-08-vaccine-autism-myth-is-folklore`.
- **Law quoted with its section.** The IEP team must include "Not less than one regular education teacher of the child" when the child is or may be in the regular education environment [t10-canon-101], cited to 34 CFR 300.321(a)(2) with the eCFR date, and marked not legal advice. See [[The General Education Teacher's Role Under IDEA]]; eval case `sped-07-legal-floor-regular-ed-teacher-iep-role`.
- **A superlative not repeated.** A school's own history page calls its behavior approach "proven" but gives no citation or outcome data [t14-x-01]. The notes keep the school's model at `practitioner` and say no outcome study of the model was found. See [[Token Economies, Points, and Response Cost for ADHD]].

## What This Policy Rules Out (No GEO Hacks)

- Keyword stuffing, invisible text, and near-duplicate pages written to catch queries.
- Fabricated citations, ids, or quotes. An id that is not in the ledger fails the QA check and the eval runner.
- Inflated authority: `evidence-based` is applied only where the ledger entry earns it.
- Dropping boundary conditions to make a passage punchier.
- Rewriting dates to look current.
- Student data, case details, or screenshots of records in any public passage.

## What Stays Out of Public Passages

`.raw/`, `.obsidian`, `_templates`, `hot.md`, `log.md`, `references/source-ledger.json`, and `references/claim-ledger.md` are excluded from the public site subset. `PUBLISHING_NOTICE.md` and `site/README.md` list the exclusions, and the site's sanitize script removes the excluded pages. Public pages therefore carry each concept note's own Sources lines rather than pointing readers at the internal ledger.

## Review Loop

1. Check [[Dashboard]] for notes whose status, confidence, or freshness conflicts with this policy.
2. Check [[Tag Taxonomy]] when a note needs a new domain, type, or confidence tag.
3. Check [[Source Intake Workflow]] before turning raw material into a wiki claim.
4. Check [[Claim Verification Flow]] before moving a claim into a deliverable.
5. Check [[Research Refresh Workflow]] before relying on time-sensitive evidence.
6. Run `python3 scripts/lint_vault.py --vault assets/template-brain --template` and the 19-case eval suite before any public export.
7. Update [[Log]] when this policy changes a release gate or operator workflow.

## Failure Signals

- A deliverable cites no source note, raw hash, or official URL.
- A confidence value in body text disagrees with frontmatter.
- A note says evidence-based while the source ledger is empty.
- A public-facing page contains copied source text without attribution.
- A workflow asks an agent to mutate an external system in V1.
- A source is old enough to require refresh but no stale callout exists.
- A number appears without a population, age band, or source date.
- A quoted span cannot be found in the ledger text for the id cited.
- A passage drops "not legal advice", "state rules vary", or another role-boundary line that an eval case protects.

## Status as of 2026-12-08

- In place: the citation format on all 78 concept notes, the verbatim quote check, confidence tags matched to frontmatter, and eval cases that protect the folklore and contested labels (`sped-08`, `sped-09`).
- Not established by the sources in this brain: how answer engines currently cite or rank these pages. This policy governs what a passage says, not where it appears.
- Not recorded: a signed-off rights review for public publishing. `PUBLISHING_NOTICE.md` says the brain is not public-ready until source review, rights review, vault lint, audit, and packaging pass. Lint, audit, and packaging are recorded for release 0.2.0; the rights-review decision is queued in [[Approval Queue]].

## Role Boundaries

- Public passages never diagnose, advise on medication, or give legal advice. They route those questions to the evaluation team, the family and prescribing clinician, and the IEP or 504 team and district counsel.
- Restraint and seclusion are never presented as a strategy. If a scenario suggests abuse, self-harm, or danger, the passage points to mandated-reporting and crisis procedures.
- No student-identifying data appears in any passage, example, or fixture.

## See Also

- [[CONVENTIONS]] for the full vault contract.
- [[Tag Taxonomy]] for graph and Bases tag rules.
- [[Dashboard]] for status and confidence queries.
- [[Source Manifest Guide]] for source note requirements.
- [[Claim Verification Flow]] for evidence promotion.
- [[Provenance Trace Policy]] for the chain from source to deliverable.
- [[Uncertainty Eval Policy]] for how honest no-data answers are rewarded.

## Related

- [[CONVENTIONS]]
- [[Index]]
- [[Dashboard]]
- [[Source Manifest Guide]]
- [[Claim Verification Flow]]
- [[Research Refresh Workflow]]

## Sources

- [t01-canon-001] Evidence-Based Practices for Children, Youth, and Young Adults with Autism, Steinbrenner, Hume, Odom, Morin, Nowell, Tomaszewski, Szendrey, McIntyre, Yücesoy-Özkan & Savage, UNC Frank Porter Graham Child Development Institute, National Clearinghouse on Autism Evidence and Practice (NCAEP) Review Team, 2020, https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf
- [t07-canon-004] Intensive Intervention Practice Guide: Increasing Opportunities to Respond as an Intensive Intervention, Martin, Sargent, Van Camp & Wright, U.S. Department of Education OSEP, 2018, https://files.eric.ed.gov/fulltext/ED591076.pdf
- [t07-x-21] Addressing Challenging Behaviors (Part 2, Secondary): Behavioral Strategies, Page 6: Opportunities to Respond, IRIS Center, Vanderbilt University, https://iris.peabody.vanderbilt.edu/module/bi2-sec/cresource/q1/p06/
- [t10-canon-101] 34 CFR 300.321 IEP Team (IDEA Part B regulations), eCFR, https://www.ecfr.gov/current/title-34/section-300.321
- [t12-v-01] Measles, Mumps, Rubella Vaccination and Autism: A Nationwide Cohort Study, Hviid A, Hansen JV, Frisch M, Melbye M, Annals of Internal Medicine 170(8):513-520, 2019, https://doi.org/10.7326/M18-2101
- [t12-x-01] Vaccines are not associated with autism: an evidence-based meta-analysis of case-control and cohort studies, Taylor LE, Swerdfeger AL, Eslick GD, Vaccine 32(29):3623-3629, 2014, https://doi.org/10.1016/j.vaccine.2014.04.085
- [t14-x-01] Our History, Newmark Education (The Newmark School Inc), school website, retrieved 2026-12-08, https://www.newmarkeducation.com/we-are-newmark/our-history
