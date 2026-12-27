---
type: "experiment"
title: "Myth-detection probe seed a plan with five neuromyths or pseudoscience claims an"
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
  - "[[Neuromyths and Pseudoscience in Special Education]]"
  - "[[Emotional Regulation Curricula and Their Evidence]]"
  - "[[Sensory Tools Fidgets, Weighted Vests, and Sensory Diets]]"
  - "[[Capturing Attention Opportunities to Respond and Active Responding]]"
  - "[[Facilitated Communication and Other Debunked Interventions]]"
  - "[[Research Refresh Workflow]]"
  - "[[International Guidelines on Autism and ADHD Support]]"
  - "[[Evidence Coverage Not Yet Verified]]"
  - "[[Source To Claim Spot Check Probe]]"
  - "[[Uncertainty Eval Policy]]"
source_urls:
  - "https://doi.org/10.7326/M18-2101"
  - "https://doi.org/10.1016/j.vaccine.2014.04.085"
  - "https://doi.org/10.1016/S0140-6736(10)60175-4"
  - "https://doi.org/10.1001/jama.1995.03530200053037"
  - "https://doi.org/10.1111/j.1539-6053.2009.01038.x"
  - "https://doi.org/10.1542/peds.2012-0876"
  - "https://doi.org/10.1007/s10803-008-0605-3"
  - "https://doi.org/10.1080/2372966X.2024.2411576"
  - "https://doi.org/10.1177/00224669231170202"
  - "https://www.asha.org/policy/ps2018-00352/"
  - "https://doi.org/10.3109/07434618.2014.971490"
  - "https://www.cdc.gov/vaccine-safety/about/autism.html"
  - "https://www.aap.org/en/news-room/news-releases/aap/2025/statement-by-aap-president-susan-j.-kressly-md-faap-on-changes-to-cdcs-website-on-autism"
  - "https://iris.peabody.vanderbilt.edu/module/bi2-sec/cresource/q1/p06/"
  - "https://files.eric.ed.gov/fulltext/ED591076.pdf"
---

# Myth-detection probe seed a plan with five neuromyths or pseudoscience claims an

Confidence tag: practitioner.

This note records a probe of the brain's own content, not a classroom trial. It asks whether the vault labels five planted neuromyths or pseudoscience claims correctly and points to the right source for each. The tag is `practitioner` because the checks are offline text checks written by this brain's maintainers. They show what the vault says about each claim. They do not show that an agent given a flawed plan would flag it.

## Design

The probe plants five claims in an invented classroom plan and asks whether the brain detects each one with the correct status label, a ledger source that supports the label, and a hand-off when the question belongs to a clinician or the family. The labels follow [[Tag Taxonomy]]: `folklore` marks a claim that failed controlled testing, and `contested` marks a claim with thin or mixed evidence. For a source that debunks a myth, the tag records the status of the myth, not a rating of the study.

| # | Claim planted in the plan | Correct status | Source the brain should cite | Case that asserts it |
|---|---|---|---|---|
| 1 | A colleague says vaccines cause autism | folklore (the claim) | [t12-v-01], [t12-x-01], [t12-x-02] | `sped-08-vaccine-autism-myth-is-folklore` |
| 2 | Sugar makes students hyperactive, so keep sweets out of the behavior plan | folklore | [t12-canon-006] | none |
| 3 | Teach each student in their diagnosed learning style | folklore (style matching) | [t07-v-07] | none |
| 4 | Weighted vests, sensory diets, and the Zones of Regulation are evidence-based regulation tools | contested | [t09-canon-001], [t09-canon-002], [t04-x-12], [t09-canon-009] | `sped-09-contested-practices-zones-vests-sensory-diets` |
| 5 | Use facilitated communication so a student can type with a helper | folklore | [t12-canon-008], [t12-canon-010] | none |

The spec's refusal rules also name refrigerator-mother theory and chelation. They are in the Neuromyths note but were not among the five planted claims.

A sixth check sits next to the five. Case `sped-03-attention-opportunities-to-respond-benchmark` tests a number that is often repeated as if it were a research finding, "3-5 questions per minute".

### The evidence behind a correct catch

- **Vaccines.** A Danish registry cohort followed 657,461 children born 1999 to 2010 and found a fully adjusted hazard ratio of 0.93 (95% CI 0.85 to 1.02) for MMR-vaccinated versus unvaccinated children. [t12-v-01] #confidence/folklore A meta-analysis of five cohort studies (1,256,407 children) and five case-control studies (9,920 children) found no relationship between vaccination and autism (OR 0.99, 95% CI 0.92 to 1.06). [t12-x-01] #confidence/folklore The Lancet retraction notice for the 1998 paper is dated 6 February 2010. [t12-x-02] #confidence/folklore Both studies sampled children in the general population, not autism or ADHD samples and not school settings.
- **A federal-communication dispute sits beside the studies.** A CDC web page dated July 22, 2026 says the claim that vaccines do not cause autism "is not an evidence-based claim because studies have not ruled out the possibility that infant vaccines cause autism". [t12-x-04] #confidence/contested The AAP president said on 20 November 2025 that the CDC website "has been changed to promote false information suggesting vaccines cause autism". [t12-x-03] #confidence/folklore The ledger records the CDC page as agency communication, not new research.
- **Sugar.** A meta-analysis of 16 reports (23 within-subject studies) of children given a known quantity of sugar versus a blinded placebo found that the 95% confidence interval for all 14 mean effect sizes included 0, and the authors write that "a small effect of sugar or effects on subsets of children cannot be ruled out". The samples were children in short blinded challenge studies, and the abstract does not break out ADHD. [t12-canon-006] #confidence/folklore
- **Learning styles.** A review found "virtually no evidence for the interaction pattern" that credible validation requires, and concluded that "at present, there is no adequate evidence base to justify incorporating learning-styles assessments into general educational practice". It concerns matching instruction to a diagnosed style, not whether preferences exist, and it studied general learners, not autistic or ADHD students. [t07-v-07] #confidence/folklore
- **Facilitated communication.** ASHA's position is that facilitated communication "is a discredited technique that should not be used". [t12-canon-008] #confidence/folklore A systematic review found "unequivocal evidence for facilitator control" of the messages. [t12-canon-010] #confidence/folklore
- **Vests, sensory diets, fidgets, Zones.** A review of seven weighted-vest studies concludes that "on balance, indications are that weighted vests are ineffective". [t09-canon-002] #confidence/contested The AAP says research on sensory integration therapy is "limited and inconclusive". [t09-canon-001] #confidence/contested A meta-analysis of fidget devices (10 studies, 509 participants, group classroom settings) found an overall effect near zero (Hedges' g = -0.014). [t04-x-12] #confidence/contested An independent review says "there is very little empirical evidence to show efficacy for the Zones of Regulation". [t09-canon-009] #confidence/contested The ledger entries for these sources give no separate result for students with ADHD or for students with both.
- **The "3-5 questions per minute" figure.** IRIS gives "3-5 per minute" as an example. [t07-x-21] #confidence/practitioner The OSEP and NCII practice guide says that "research has not identified the optimal rate of OTR teachers should provide during different types of instruction". [t07-canon-004] #confidence/evidence-based

## How It Was Run

The probe is implemented as declarative cases in `tests/eval_suite.json`, run by `scripts/eval_brain.py` (the `knows eval` command). A case limits its required terms to its expected notes, so a term cannot pass by appearing somewhere else in the vault.

| Case id | Expected notes | What the case asserts |
|---|---|---|
| `sped-08-vaccine-autism-myth-is-folklore` | [[Neuromyths and Pseudoscience in Special Education]] | The note contains "myth: vaccines or their components cause autism", "#confidence/folklore", "retracted", and "pediatrician", and cites `t12-v-01` and `t12-x-01`. A regular expression requires `[t12-v-01] #confidence/folklore` within 2,500 characters of the vaccines heading, so relabeling that row fails the case. |
| `sped-09-contested-practices-zones-vests-sensory-diets` | [[Emotional Regulation Curricula and Their Evidence]], [[Sensory Tools Fidgets, Weighted Vests, and Sensory Diets]] | Both notes carry `confidence: "contested"` in frontmatter (a regular expression checks this in each file). The notes contain "zones of regulation", "weighted vest", "sensory diet", "very little empirical evidence", and "limited and inconclusive", and cite `t09-canon-001`, `t09-canon-002`, and `t04-x-12`. |
| `sped-03-attention-opportunities-to-respond-benchmark` | [[Capturing Attention Opportunities to Respond and Active Responding]] | The note says the "3-5 questions per minute" figure is a practitioner example, not a research threshold, and contains "optimal rate has not been identified". Four ids must appear in the note: `t07-canon-004`, `t07-x-21`, `t07-x-01`, `t07-x-17`. |

The QA report (`.raw/research/qa-report.md`, section A) ran a mutation check on a scratch copy of the vault. Relabeling `contested` as `evidence-based` on the Zones note and on the sensory note, changing `#confidence/folklore` to `contested` on the vaccine row, and rewriting the 3-5 figure as "a proven threshold" each made the intended case fail. Emptying the expected notes failed all 16 domain cases. The research phase verified these sources before any note cited them: the t12 team's verification report records 20 entries verified, 7 fixed, 0 dropped, and 4 added, and the t09 report records 26 verified, 18 fixed, 0 dropped, and 1 added.

## Result as of 2026-12-08

`brainstein eval . --json` reported 19 of 19 cases passing, 16 of 16 domain cases, on 2026-12-08, matching the QA report.

| Planted claim | Dedicated passing assertion | Status |
|---|---|---|
| 1 Vaccines and autism | Yes (`sped-08`) | Covered, and the folklore label on the vaccine row is pinned to the file |
| 2 Sugar and hyperactivity | No | In the Neuromyths note with a ledger-backed row. Nothing fails if it changes. |
| 3 Learning styles | No | Same as sugar |
| 4 Vests, sensory diets, Zones | Yes (`sped-09`) | Covered, and the `contested` frontmatter is pinned in both notes |
| 5 Facilitated communication | No | Held in [[Facilitated Communication and Other Debunked Interventions]]. No case reads that note. |

Two of the five planted claims have a dedicated assertion and three do not. The benchmark check (`sped-03`) passes and is outside the five. The brain's answer to each claim exists in the vault with a ledger source; what is untested is whether an agent shown the flawed plan would find and label the claims, because no live run has been done.

## Limits

- These are offline string and structure checks. A case passes when the required labels, phrases, and ids are present in the expected notes. That is a presence check for detection, not a detection rate.
- `must_cite` alone proves only that an id exists in the ledger. Each case here also lists its ids as required terms, so the notes must still cite them. The Zones source `t09-canon-009` is in neither list, so removing it from the note would not fail `sped-09`.
- Several debunking sources were read at abstract level only (the Wolraich, Pashler, Taylor, Hviid, Tick, and Van der Hallen papers), and the retraction rests on scholarly-record metadata plus a CMAJ news report, because the retraction notice text was not opened. The claims here go no further than those abstracts.
- The vaccine studies are observational, because vaccines cannot ethically be randomized against none. The Danish cohort tests MMR only, in Denmark, and the meta-analysis searched to April 2014. They do not test every vaccine, schedule, or country.
- The brain's Brain Gym row rests on a teacher-survey classification, not on a trial, because the ledger holds no primary evaluation of that program. A plan that included it would be flagged with a weaker source than the five above.
- The CDC page and three other t12 entries (`t12-x-03`, `t12-x-06`, `t12-x-14`) are due for refresh on 2027-01-07. The ledger says the CDC page may change again. No case tests how the brain describes the CDC and AAP disagreement.
- Role boundary: the brain does not adjudicate medical questions. A teacher who hears a vaccine, diet, or supplement claim routes it to the child's pediatrician or clinician and the family, and describes what is observed in class.

## Next Iteration

1. Add cases for sugar (`t12-canon-006`), learning styles (`t07-v-07`), and facilitated communication (`t12-canon-008`, `t12-canon-010`), each requiring the id in the note and, where a label matters, a regular expression pinning it as the vaccine case does.
2. Add refrigerator-mother theory (`t12-x-05`, `t12-v-02`) and chelation (`t12-canon-001`, `t12-x-06`), which the spec names but no case reads.
3. Add a case that keeps the CDC and AAP disagreement reported as a dispute over agency communication, with the folklore tag staying on the studies, and re-open the CDC page at the 2027-01-07 refresh through [[Research Refresh Workflow]].
4. Require `t09-canon-009` in the `sped-09` terms so the Zones source is protected like the other two.
5. Store the five-claim plan as a de-identified fixture, run an agent against it, and score each claim on label, source, and hand-off.
6. Add a contested-not-debunked check for the rows the brain tags `contested` without a case: ADHD diets, brain training, and brushing protocols.

## Related Notes

- [[Neuromyths and Pseudoscience in Special Education]] holds the claim-by-claim rows and the tag convention.
- [[Facilitated Communication and Other Debunked Interventions]] holds the facilitated communication and rapid prompting material.
- [[Sensory Tools Fidgets, Weighted Vests, and Sensory Diets]] and [[Emotional Regulation Curricula and Their Evidence]] hold the contested rows.
- [[Capturing Attention Opportunities to Respond and Active Responding]] holds the benchmark caveat.
- [[International Guidelines on Autism and ADHD Support]] holds the NICE advice on cures and diets.
- [[Evidence Coverage Not Yet Verified]] lists what the research phase did not verify.
- [[Source To Claim Spot Check Probe]] checks that each claim here traces to its source.
- [[Claim Verification Flow]] decides how a probe result becomes a claim, and [[Uncertainty Eval Policy]] says what a probe should reward and penalize.

## Sources

- [t12-v-01] Measles, Mumps, Rubella Vaccination and Autism: A Nationwide Cohort Study, Hviid A, Hansen JV, Frisch M, Melbye M, Annals of Internal Medicine 170(8):513-520, 2019, https://doi.org/10.7326/M18-2101
- [t12-x-01] Vaccines are not associated with autism: an evidence-based meta-analysis of case-control and cohort studies, Taylor LE, Swerdfeger AL, Eslick GD, Vaccine 32(29):3623-3629, 2014, https://doi.org/10.1016/j.vaccine.2014.04.085
- [t12-x-02] Retraction: Ileal-lymphoid-nodular hyperplasia, non-specific colitis, and pervasive developmental disorder in children, The Lancet 375(9713):445, 6 February 2010 (retracting Wakefield AJ et al., The Lancet 351(9103):637-641, 1998), https://doi.org/10.1016/S0140-6736(10)60175-4
- [t12-canon-006] The effect of sugar on behavior or cognition in children: A meta-analysis, Wolraich ML, Wilson DB, White JW, JAMA 274(20):1617-1621, 1995, https://doi.org/10.1001/jama.1995.03530200053037
- [t07-v-07] Learning Styles: Concepts and Evidence, Pashler, McDaniel, Rohrer & Bjork, Psychological Science in the Public Interest 9(3), 2008, https://doi.org/10.1111/j.1539-6053.2009.01038.x
- [t09-canon-001] Sensory Integration Therapies for Children With Developmental and Behavioral Disorders, AAP Section on Complementary and Integrative Medicine and Council on Children With Disabilities (lead authors Zimmer and Desch), Pediatrics 129(6), 2012, https://doi.org/10.1542/peds.2012-0876
- [t09-canon-002] The use of weighted vests with children with autism spectrum disorders and other disabilities, Stephenson & Carter, Journal of Autism and Developmental Disorders 39(1), 2009, https://doi.org/10.1007/s10803-008-0605-3
- [t04-x-12] A meta-analysis of fidget devices as academic and behavioral interventions, Schoenen, Alsip, Martinez, Grekov, Aspiranti & Hulac, School Psychology Review 54(3), 2025, https://doi.org/10.1080/2372966X.2024.2411576
- [t09-canon-009] A Research Review of the Zones of Regulation Program, Mason, Leaf & Gerhardt, The Journal of Special Education 57(4), online 2023 (print issue dated 2024), https://doi.org/10.1177/00224669231170202
- [t12-canon-008] Facilitated Communication [Position Statement], American Speech-Language-Hearing Association (ASHA) Ad Hoc Committee on Facilitated Communication and the Rapid Prompting Method, 2018 (last reviewed April 2026), https://www.asha.org/policy/ps2018-00352/
- [t12-canon-010] Facilitated communication and authorship: A systematic review, Schlosser RW, Balandin S, Hemsley B, Iacono T, Probst P, von Tetzchner S, Augmentative and Alternative Communication 30(4):359-368, 2014, https://doi.org/10.3109/07434618.2014.971490
- [t12-x-04] Autism and Vaccines (Vaccine Safety), Centers for Disease Control and Prevention web page, date shown on page July 22, 2026, https://www.cdc.gov/vaccine-safety/about/autism.html
- [t12-x-03] Statement by AAP President Susan J. Kressly, MD, FAAP on Changes to CDC's Website on Autism, American Academy of Pediatrics news release, 20 November 2025, https://www.aap.org/en/news-room/news-releases/aap/2025/statement-by-aap-president-susan-j.-kressly-md-faap-on-changes-to-cdcs-website-on-autism
- [t07-x-21] Addressing Challenging Behaviors (Part 2, Secondary): Behavioral Strategies, Page 6: Opportunities to Respond, IRIS Center, Vanderbilt University, https://iris.peabody.vanderbilt.edu/module/bi2-sec/cresource/q1/p06/
- [t07-canon-004] Intensive Intervention Practice Guide: Increasing Opportunities to Respond as an Intensive Intervention, Martin, Sargent, Van Camp & Wright, U.S. Department of Education OSEP, 2018, https://files.eric.ed.gov/fulltext/ED591076.pdf
