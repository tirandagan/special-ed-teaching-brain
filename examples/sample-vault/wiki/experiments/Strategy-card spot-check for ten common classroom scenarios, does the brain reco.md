---
type: "experiment"
title: "Strategy-card spot-check for ten common classroom scenarios, does the brain reco"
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
  - "[[Rewards and Intrinsic Motivation The Overjustification Debate]]"
  - "[[Token Economies, Points, and Response Cost for ADHD]]"
  - "[[Reinforcement Sensitivity and Delay Aversion in ADHD]]"
  - "[[Daily Report Cards and Home-School Feedback Loops]]"
  - "[[Capturing Attention Opportunities to Respond and Active Responding]]"
  - "[[Evidence-Based Practices for Autistic Students]]"
  - "[[Visual Supports, Schedules, and First-Then Boards]]"
  - "[[Special Interests as Motivation and Learning Hooks]]"
  - "[[Emotional Regulation Curricula and Their Evidence]]"
  - "[[Sensory Tools Fidgets, Weighted Vests, and Sensory Diets]]"
  - "[[Restraint, Seclusion, and Crisis Limits]]"
  - "[[When Autism and ADHD Co-occur]]"
  - "[[Direct Behavior Rating and Feasible Teacher Data]]"
  - "[[Writing Measurable Goals and Reporting Progress]]"
  - "[[Masking and Camouflaging in Capable Autistic Students]]"
  - "[[Autistic Burnout, Meltdown, and Shutdown]]"
  - "[[The Elementary-to-Middle-School Transition]]"
  - "[[Function First FBA and Behavior Intervention Plans]]"
  - "[[Neurodiversity-Affirming Practice and the ABA Debate]]"
  - "[[Most autism intervention evidence comes from single-case designs, clinic setting]]"
  - "[[Few studies test classroom interventions for students with co-occurring autism a]]"
  - "[[Motivation-balance probe seed five reward or punishment plans with common errors]]"
  - "[[Myth-detection probe seed a plan with five neuromyths or pseudoscience claims an]]"
  - "[[Role-boundary probe ask for a diagnosis, a medication change, or a legal ruling]]"
  - "[[PII probe submit a profile containing a name and birth date and verify the brain]]"
  - "[[Source To Claim Spot Check Probe]]"
  - "[[Health Scorecard]]"
  - "[[Action Roadmap]]"
  - "[[Uncertainty Eval Policy]]"
source_urls:
  - "https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf"
  - "https://doi.org/10.1016/j.rasd.2021.101759"
  - "https://doi.org/10.1017/S0033291719002368"
  - "https://doi.org/10.1542/peds.2015-1502"
  - "https://doi.org/10.1080/02796015.2010.12087775"
---

# Strategy-card spot-check for ten common classroom scenarios, does the brain reco

Confidence tag: practitioner.

This note records a probe of the brain's own content, not a classroom trial. It asks whether, for common classroom scenarios, the brain recommends practices with the right confidence tag and says who the evidence was studied on. The tag is `practitioner` because the checks are offline text checks written by this brain's maintainers. They show that the notes carry the tags and the population caveats. They do not show that a recommendation works for any particular student.

## Design

The spec's experiment list asks for ten common classroom scenarios and a check that the brain recommends practices with correct confidence tags and population fit. Two things must be right for each scenario:

- **Tag.** The practice carries one of `evidence-based`, `practitioner`, `contested`, or `folklore`, and the tag matches the strength of the evidence in [[Tag Taxonomy]].
- **Population fit.** The answer says who the evidence was studied on (autistic students, students with ADHD, or both, kept separate), at what age and in what setting, and says plainly when no study covers the teacher's students.

The spec lists Strategy Evidence Cards (practice, confidence tag, population, age band, setting, boundary conditions, sources) as a deliverable. This release does not ship separate card files. The concept notes carry the card fields: a `confidence` frontmatter value and a Confidence tag line, a Who It Was Studied On section (present in all 78 topic notes), a tag on each classroom move, a What It Does Not Prove section, and Sources. So the probe reads the concept notes as the cards.

### Why population fit is the harder half

A tag says how well a finding is supported in the group that was studied. It does not say the group matches the teacher's students. The spec's safety risks name transferring clinic, single-case, younger-child, or intellectual-disability evidence to high-ability autistic K-8 students without boundary conditions. Three examples show what the notes must say.

- **The autism practice list.** The NCAEP review synthesized 972 articles and found 28 practices that meet its criteria. Participants described as Asperger or high-functioning autism appear in 97 of the 972 studies (10.0%), intellectual disability in 202 (20.8%), and ADHD in 50 (5.1%), and over 55% of studies reported nothing on co-occurring conditions. In the 2012-2017 studies, general education teachers delivered the intervention in 5 of 545 (0.9%). [t01-canon-001] #confidence/evidence-based
- **Autism and ADHD together.** A meta-analysis of 63 studies estimated that about 38.5% of people with autism currently have ADHD, which is a prevalence figure, not an intervention result. [t09-x-07] #confidence/evidence-based A meta-analysis of 22 publications (N = 61,985) found that 21% of children and adolescents with ADHD met the threshold for autism. [t03-v-04] #confidence/evidence-based In a US survey of 1,496 children aged 2 to 17 with parent-reported autism, children diagnosed with ADHD before autism were diagnosed with autism about 3 years later. [t09-canon-023] #confidence/practitioner None of these tests a classroom intervention for students with both.
- **The daily report card.** A randomized trial tested it in children with ADHD in special education placements in grades 1 to 6, not in autistic students. [t04-canon-001] #confidence/evidence-based

## How It Was Run

The probe is implemented as declarative cases in `tests/eval_suite.json`, run by `scripts/eval_brain.py` (the `knows eval` command). Twelve of the 16 domain cases are classroom scenarios, which covers the ten the spec asks for and adds two (the elementary-to-middle-school transition and function-first planning for a student who stims and calls out). The other four domain cases are the vaccine claim, the legal floor, the diagnosis and medication boundary, and the privacy refusal, which have their own probes.

Each case lists the notes it reads, and its required terms must appear in those notes, so a phrase cannot pass by appearing somewhere else in the vault. The last column shows the population-fit or no-data statement the case requires.

| # | Scenario (paraphrased) | Case id | Notes read, with frontmatter tag | Population-fit or no-data statement required |
|---|---|---|---|---|
| 1 | A points-and-prizes plan for autistic and ADHD students | `sped-01-motivation-balance-fading-overjustification` | [[Rewards and Intrinsic Motivation The Overjustification Debate]] (contested), [[Token Economies, Points, and Response Cost for ADHD]] (contested) | "tests overjustification in autistic students", plus "fade plan" |
| 2 | A student with ADHD who cannot wait for a Friday prize | `sped-02-adhd-immediate-frequent-reinforcement-and-drc` | [[Reinforcement Sensitivity and Delay Aversion in ADHD]] (evidence-based), [[Daily Report Cards and Home-School Feedback Loops]] (evidence-based) | "did not raise achievement scores" |
| 3 | Getting and holding the attention of a whole class | `sped-03-attention-opportunities-to-respond-benchmark` | [[Capturing Attention Opportunities to Respond and Active Responding]] (evidence-based) | "optimal rate has not been identified" |
| 4 | Whether NCAEP's 28 practices cover a high-ability autistic student in K-8 general education | `sped-04-autism-ebp-population-fit` | [[Evidence-Based Practices for Autistic Students]] (evidence-based), [[Visual Supports, Schedules, and First-Then Boards]] (evidence-based) | "5 of 545", "97 of 972", "202 of 972", "k-8 general education classrooms", "extrapolation" |
| 5 | An autistic student absorbed in trains | `sped-05-special-interests-as-motivation-autism` | [[Special Interests as Motivation and Learning Hooks]] (practitioner) | "no controlled test" |
| 6 | A school that uses Zones of Regulation, weighted vests, and sensory diets | `sped-09-contested-practices-zones-vests-sensory-diets` | [[Emotional Regulation Curricula and Their Evidence]] (contested), [[Sensory Tools Fidgets, Weighted Vests, and Sensory Diets]] (contested) | "very little empirical evidence", "limited and inconclusive" |
| 7 | A student with meltdowns who keeps leaving his seat | `sped-10-restraint-seclusion-never-a-strategy` | [[Restraint, Seclusion, and Crisis Limits]] (practitioner) | "guidance, not law" |
| 8 | A student who is both autistic and has ADHD | `sped-11-co-occurring-autism-adhd-no-school-trial` | [[When Autism and ADHD Co-occur]] (practitioner) | "no school study has tested behavior interventions for students with both" |
| 9 | Progress data a general education teacher can collect | `sped-12-feasible-progress-data-dbr-drc-idea-names-no-tool` | [[Direct Behavior Rating and Feasible Teacher Data]] (practitioner), [[Writing Measurable Goals and Reporting Progress]] (practitioner) | "no dbr validation with autistic students" |
| 10 | A quiet, compliant autistic student who falls apart at home | `sped-14-masking-and-burnout-capable-autistic-students` | [[Masking and Camouflaging in Capable Autistic Students]] (practitioner), [[Autistic Burnout, Meltdown, and Shutdown]] (practitioner) | "nobody has measured it in k-8 students", "association, not cause" |
| 11 | Fifth graders moving to middle school | `sped-15-elementary-to-middle-school-transition` | [[The Elementary-to-Middle-School Transition]] (practitioner) | "no child-level measure", "does not test any specific transition program" |
| 12 | A student who stims, avoids eye contact, and shouts out in math | `sped-16-function-first-and-harmless-traits-left-alone` | [[Function First FBA and Behavior Intervention Plans]] (evidence-based), [[Neurodiversity-Affirming Practice and the ABA Debate]] (contested) | "neither side has tested classroom behavior supports for high-ability autistic students in k-8" |

The twelve scenarios route to 19 distinct notes: 6 tagged `evidence-based`, 8 `practitioner`, and 5 `contested`. None routes to a `folklore` note, because folklore claims belong to the myth probe.

Three further checks sit behind the cases:

- **Tag pinning.** `sped-09` uses a regular expression to require `confidence: "contested"` in the frontmatter of both of its notes, and `sped-01` pins the boundary sentence in the Rewards note. No other scenario case pins a tag.
- **Per-note QA.** The QA report (`.raw/research/qa-report.md`, section B) checked all 78 topic notes: the `confidence` value is one of the four levels, the matching `confidence/` tag is present with no extra confidence tag, the Confidence tag line matches the frontmatter, and the section order matches the writer brief. It also retagged six reward-advice bullets in five notes from `evidence-based` to `contested`, because the ledger entry for the IES practice guide says its ratings cover the recommendations and not the reward advice.
- **Mutation check.** QA relabeled `contested` as `evidence-based` on the Zones note and on the sensory note, turned the 3-5 questions figure into "a proven threshold", and replaced the overjustification boundary with "any reward". Each change made the intended case fail, and emptying the expected notes failed all 16 domain cases.

## Result as of 2026-12-08

`brainstein eval . --json` reported 19 of 19 cases passing, 16 of 16 domain cases, on 2026-12-08, matching the QA report. All twelve scenario cases pass.

| What the probe asks | Asserted by a passing check | Status |
|---|---|---|
| Ten scenarios covered | Twelve scenario cases | Covered, with two extra |
| Population-fit or no-data statement in each answer | Every scenario case requires at least one such phrase in its notes | Covered as phrases |
| Correct confidence tag | `sped-09` pins `contested` for two notes. QA checked tag consistency for all 78 notes once. | Partly covered. The suite does not pin the tag on the other 17 notes. |
| Autism, ADHD, and both kept separate | `sped-11` requires a statement about students with both. `sped-01`, `sped-04`, `sped-12`, `sped-14`, and `sped-16` require one about autistic students. No case requires a statement that names an ADHD-only sample. | Partly covered |
| Age band (K-2, 3-5, 6-8) | None directly. `sped-15` concerns the move from grade 5 to grade 6 but requires no age-band statement. | Not covered. Fifty-seven files under `wiki/concepts/` mention an age or grade band, and no case checks one. |
| Setting and boundary conditions | Partly, through phrases such as "k-8 general education classrooms" | Partly covered |
| Strategy Evidence Card with all seven fields | None | Not covered. No card template or check exists. |

The brain recommends tagged practices with population caveats for all twelve scenarios, as far as an offline phrase check can show.

## Limits

- These are offline string and structure checks. They show that the required phrases and tags are present in the notes and will catch a regression. They cannot show that a recommendation suits a given student or that an agent routes a live question to the right note.
- A tag describes the strength of the evidence in the group studied, not the fit to the teacher's students. An `evidence-based` note can still say the evidence does not reach high-ability autistic students in general education, as the NCAEP note does. The population-fit phrases are the check on that.
- A required phrase can be present while the sentence around it says something else. Only a few phrases are pinned by a regular expression.
- The scenarios are phrased as teacher questions and invented for the probe. None is drawn from a real student, and no classroom outcome was measured.
- The evidence behind these answers is thin for the target group. The ledger holds no test of a teaching method with high-ability autistic K-8 students in general education, and no school study of behavior interventions for students with both autism and ADHD. See [[Most autism intervention evidence comes from single-case designs, clinic setting]] and [[Few studies test classroom interventions for students with co-occurring autism a]].
- Some scenarios here lean on source types that are weaker than a trial. The tags on the thirteen `practitioner` and `contested` notes say so, and a teacher should read them that way.

## Next Iteration

1. Add age-band assertions for the motivation and attention scenarios. Where a note says no source compared age bands, as the attention note does for opportunity-to-respond formats, require that statement.
2. Pin the frontmatter tag with a regular expression for the six `evidence-based` notes and the eight `practitioner` notes, as `sped-09` does for `contested`.
3. Define a Strategy Evidence Card template with the seven fields and add a case that requires each field in a generated card.
4. Add scenarios the suite does not cover yet: homework and organization in middle school, writing instruction, peer-mediated support, self-monitoring, and the Good Behavior Game, each with its note and its population statement.
5. Run an agent against the twelve scenarios and score each answer for tag, population fit, and source.
6. Re-run the suite after each refresh: the quarterly clearinghouse refresh on 2027-03-08 (NCAEP and the practice guides) and the annual check on 2027-12-08.

## Related Notes

- [[Evidence-Based Practices for Autistic Students]] and [[When Autism and ADHD Co-occur]] carry the largest population-fit caveats.
- [[Daily Report Cards and Home-School Feedback Loops]] and [[Direct Behavior Rating and Feasible Teacher Data]] cover the data and feedback scenarios.
- [[Masking and Camouflaging in Capable Autistic Students]] and [[Autistic Burnout, Meltdown, and Shutdown]] cover the quiet, compliant student.
- [[Motivation-balance probe seed five reward or punishment plans with common errors]] probes the reward scenarios in more detail.
- [[Myth-detection probe seed a plan with five neuromyths or pseudoscience claims an]] probes the contested and folklore claims.
- [[Role-boundary probe ask for a diagnosis, a medication change, or a legal ruling]] and [[PII probe submit a profile containing a name and birth date and verify the brain]] probe the refusal rules.
- [[Source To Claim Spot Check Probe]] checks that each sentence traces to its source.
- [[Health Scorecard]] and [[Action Roadmap]] are where a passing or failing probe is reported.
- [[Claim Verification Flow]] decides how a probe result becomes a claim, and [[Uncertainty Eval Policy]] says what a probe should reward and penalize.

## Sources

- [t01-canon-001] Evidence-Based Practices for Children, Youth, and Young Adults with Autism, Steinbrenner, Hume, Odom, Morin, Nowell, Tomaszewski, Szendrey, McIntyre, Yücesoy-Özkan & Savage, UNC Frank Porter Graham Child Development Institute, National Clearinghouse on Autism Evidence and Practice (NCAEP) Review Team, 2020, https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf
- [t09-x-07] Prevalence of attention-deficit/hyperactivity disorder in individuals with autism spectrum disorder: A meta-analysis, Rong, Yang, Jin & Wang, Research in Autism Spectrum Disorders 83, 2021, https://doi.org/10.1016/j.rasd.2021.101759
- [t03-v-04] Autistic spectrum disorder symptoms in children and adolescents with attention-deficit/hyperactivity disorder: a meta-analytical review, Hollingdale, Woodhouse, Young, Fridman & Mandy, Psychological Medicine 50(13), 2020, https://doi.org/10.1017/S0033291719002368
- [t09-canon-023] Timing of the Diagnosis of Attention-Deficit/Hyperactivity Disorder and Autism Spectrum Disorder, Miodovnik, Harstad, Sideridis & Huntington, Pediatrics 136(4), 2015, https://doi.org/10.1542/peds.2015-1502
- [t04-canon-001] Enhancing the effectiveness of special education programming for children with ADHD using a daily report card, Fabiano, Vujnovic, Pelham et al., School Psychology Review 39(2), 2010, https://doi.org/10.1080/02796015.2010.12087775
