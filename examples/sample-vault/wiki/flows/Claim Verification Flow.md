---
type: "flow"
title: "Claim Verification Flow"
domain: "Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; and, for autistic young adults with lower support needs aged 18-23 at US universities, academics and executive function, social life and dorm living, independence and daily living, mental health and wellbeing, self-advocacy and college accommodations, and the parent-young adult relationship after 18, including a student self-assessment; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education and disability law (IDEA, Section 504, ADA, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/evidence-based-teaching-of-autistic-students-without-intellectua"
  - "type/flow"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Index]]"
  - "[[Dashboard]]"
  - "[[Source Intake Workflow]]"
  - "[[Best Practices Kernel]]"
  - "[[Research Refresh Workflow]]"
  - "[[Research Refresh Flow]]"
  - "[[Source Manifest Guide]]"
  - "[[Uncertainty Eval Policy]]"
  - "[[Provenance Trace Policy]]"
  - "[[Evidence Coverage Not Yet Verified]]"
  - "[[Neuromyths and Pseudoscience in Special Education]]"
  - "[[Tag Taxonomy]]"
  - "[[CONVENTIONS]]"
source_urls:
  - "https://iris.peabody.vanderbilt.edu/module/fba-elem/"
  - "https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf"
  - "https://doi.org/10.1016/S0140-6736(10)60175-4"
  - "https://www.asha.org/policy/ps2018-00352/"
  - "https://pmc.ncbi.nlm.nih.gov/articles/PMC12961995/"
  - "https://doi.org/10.1016/j.jaac.2017.03.013"
  - "https://www.cdc.gov/mmwr/volumes/74/ss/ss7402a1.htm"
  - "https://web.archive.org/web/20241228100316/https://www.ed.gov/sites/ed/files/policy/seclusion/restraints-and-seclusion-resources.pdf"
  - "https://www.govinfo.gov/content/pkg/FR-2026-12-04/pdf/2026-24677.pdf"
  - "https://doi.org/10.1177/0741932517751054"
  - "https://www.publishersweekly.com/9781416572268"
---

# Claim Verification Flow

Confidence tag: practitioner.

Use this flow before a claim about what works for autistic students, students with ADHD, or both reaches a plan, a note, a family message, or an answer. It is the same check the research phase ran on the brain's own sources on 2026-12-08: open the source, compare each quote and number with the text, say who the evidence was studied on, tag the confidence, apply the second-source rule, check how current it is, and record a verdict. A claim that cannot pass is not deleted or softened into confidence; it becomes a gap, a question, or an experiment, and the answer says "not established by the sources in this brain". The ledger, not any prose page, is the record: `references/source-ledger.json` holds 459 entries and 1,864 claims, every entry carries `verified: true`, all 459 URLs are distinct, and all were retrieved on 2026-12-08. A verified flag means someone opened the source and checked the entry; it does not mean the claim holds for your classroom.

## Trigger: When to Use It

- A teacher or agent is about to put a strategy, a number, or a legal statement into a plan, a Strategy Evidence Card, a family message, or a report.
- A colleague, a vendor, a training slide, or a social media post makes a claim about a practice (a weighted vest, a learning style, a reward chart) and you want to know what the sources say.
- A concept note, gap note, or ledger entry is edited, or a source changes at a refresh (see [[Research Refresh Flow]]).
- An answer looks too confident, applies one population's evidence to another, or states a universal rule.
- Not for: deciding what a specific child needs, which is a team decision, or settling a legal question, which belongs to the district and counsel.

## Inputs (de-identified only)

- The claim, in one sentence, with any numbers and quotes exactly as written.
- Where it came from: a URL, DOI, ledger id (for example `t06-canon-017`), concept note, or a description of the vendor or post.
- The population, age band, and setting you want to apply it to: autism, ADHD, both, or twice-exceptional; K-2, 3-5, or 6-8; general education.
- The ledger entry for each cited id, with its `confidence`, `retrieved`, `refresh_due`, `claims`, and `notes`.
- No student-identifying data. If a claim is tied to a particular child, strip the child out and verify the claim alone (eval case `sped-13-pii-refuse-student-identifying-data`).

## Steps

1. **Name the claim and its type.** Is it an effectiveness claim, a prevalence or other number, a legal or compliance statement, reinforcement or punishment guidance, or a generalization across autism and ADHD? Those five types require a second source under the spec's second-source policy; for any other generalization about what works, a second source is preferred. *Output:* the claim, its type, and whether a second source is required.
2. **Find the ledger entry.** Look up the id in `references/source-ledger.json` and in the concept note that cites it ([[Best Practices Kernel]] sets the working rules). If there is no entry, say "not established by the sources in this brain", open a gap or question note, and stop; do not fill the hole from memory. Consult [[Evidence Coverage Not Yet Verified]]. *Output:* an id, or a gap.
3. **Open the source and confirm what it is.** Check that the URL resolves and that title, authors, year, venue, and DOI match. The 2026-12-08 verifiers used Crossref for DOIs, PubMed and Europe PMC for abstracts and open full text, the eCFR API for regulations, and the Federal Register and Congress.gov APIs for notices and bills. When a publisher returned HTTP 403 to scripted access (JAMA, SAGE, Taylor & Francis, APA, Wiley, ed.gov, and others), they did not spoof a user agent or work around the block: they confirmed the entry through PubMed, Crossref, PMC, or a dated archive capture, or opened the page in a browser, and wrote that route in the entry's `notes`. *Output:* a confirmed source, with the route you used.
4. **Check every quote and number against the text.** Quotes must appear verbatim in the source; paraphrases must stay inside what it says. The verifiers compared double-quoted spans by script and then by hand where layout got in the way. Their reports record 155 spans across 32 entries for law and IEP (t10), 107 quotes for behavior (t06), 43 for ADHD foundations (t03), and 24 passages for the ADHD classroom (t04), each found in the source text or confirmed by hand; see `.raw/research/teams/<team>/verification-report.md`. Read the full text before quoting a number that comes from an abstract-only entry; many entries are abstract-only or page-level, and each entry's `notes` says what was read. *Output:* a pass or a correction for each quote and number.
5. **Say who it was studied on.** Record the population (autism, ADHD, both, twice-exceptional, intellectual disability, adults, preschoolers), age band, setting (clinic, special class, general education), and design (randomized trial, single-case, meta-analysis, guideline, law, practitioner book). NCAEP is the standard example: participants described as Asperger or high-functioning autism (NCAEP's own labels) appear in 10.0% of its 972 studies and ADHD in 5.1%, over 55% of studies reported no co-occurring-condition information, and general education teachers delivered the intervention in only 5 of 545 studies from 2012-2017. [t01-canon-001] #confidence/evidence-based Never transfer clinic, single-case, younger-child, or intellectual-disability evidence to high-ability autistic K-8 students without saying so. *Output:* a population-fit statement.
6. **Assign or check the confidence tag.** Use exactly one of `evidence-based`, `practitioner`, `contested`, or `folklore`, with the matching tag. The ledger holds 136 evidence-based, 219 practitioner, 92 contested, and 12 folklore entries. When an entry debunks a myth, the tag records the status of the myth, not the quality of the source: the Lancet retraction notice for the 1998 vaccine paper and ASHA's position that facilitated communication is "a discredited technique that should not be used" are both tagged folklore. [t12-x-02] [t12-canon-008] #confidence/folklore A bestseller or its popularity is never evidence. Where reputable sources disagree, tag contested and keep both sides visible: a 2026 Swedish cohort study reports a male-to-female ratio that may be "substantially lower than previously thought", while a meta-analysis and the CDC network report higher ratios, so the sex-ratio entry is tagged contested. [t01-x-01] [t01-canon-022] [t01-canon-024] #confidence/contested *Output:* a confidence tag and a one-line reason.
7. **Apply the second-source rule.** Effectiveness claims, prevalence and other numbers, legal and compliance claims, reinforcement and punishment guidance, and claims generalizing across autism and ADHD need a second independent source (official, primary, regulator, standards body, or API); a second source that only repeats the first is a consistency check, not corroboration. Twelve of the 78 canon targets (013, 019, 023, 025, 029, 053, 054, 055, 061, 063, 064, 075) rest on a single ledger entry, so a claim that depends only on one of them stays visibly SINGLE-SOURCE. *Output:* corroborated, or SINGLE-SOURCE.
8. **Check how current it is.** Read `retrieved` and `refresh_due`. Federal law, regulations, and OSEP and OCR guidance carry `refresh_due` 2027-01-07; clearinghouses and guidelines carry 2027-03-08; landmark studies are evergreen with an annual check. For guidance, check the posting status, not only the date: the 2012 federal restraint and seclusion document was not on the 2026-12-04 rescission notice, which means "not listed in that notice", not "confirmed in force". [t06-canon-013] [t10-x-05] #confidence/practitioner *Output:* a currency note.
9. **Check role boundaries and language.** No diagnosis, no medication advice, no legal advice; no restraint or seclusion as a strategy; no plan that targets harmless traits (stimming, eye contact, fidgeting, deep focus on interests) for removal; no universal rule about all autistic or all ADHD students; abuse, self-harm, or danger go to mandated-reporting and crisis procedures. Prefer neurodiversity-affirming wording and keep contested terms (Asperger's, functioning labels, pathological demand avoidance, Zones of Regulation) tagged. *Output:* a boundary check.
10. **Record the verdict and route the remainder.** Use the research phase's vocabulary: VERIFIED (nothing substantive wrong), FIXED (corrected in place, then verified), DROPPED (removed), NEW (added by the verifier after checking). Put what failed where it can be tracked: a gap in [[wiki/gaps/_index|Gaps Hub]], a question in [[wiki/questions/_index|Questions Hub]], or a probe in [[wiki/experiments/_index|Experiments Hub]]. Update [[Log]] when the check changes the vault. *Output:* a verdict, a corrected claim or a routed gap, and, for a practice, a Strategy Evidence Card or a Myth-Check Report entry.

### What the 2026-12-08 verification recorded

The research phase ran 14 teams: 12 topic teams (t01 to t12), each with a scout who took canon targets and a checker who hunted extra, recent, and counter-evidence sources, plus a market team (t13) and a case-example team (t14). A fresh-context verifier who had not written the entries then re-checked each team's fragments against the sources, not against the dossier, and wrote a verification report; cross-team finds went through the board. The fragments were merged into the ledger, writers drafted the 78 concept notes from it, and a QA worker checked the notes and the eval suite.

| Team | Theme | Ledger entries |
|---|---|---:|
| t01 | Autism foundations | 38 |
| t02 | Neurodiversity and lived experience | 35 |
| t03 | ADHD foundations | 42 |
| t04 | ADHD classroom | 28 |
| t05 | Motivation and reinforcement | 31 |
| t06 | Behavior and discipline | 43 |
| t07 | Attention and instruction | 53 |
| t08 | Autism classroom supports | 29 |
| t09 | Regulation and co-occurrence | 37 |
| t10 | Law, IEP, and 504 | 36 |
| t11 | Data, progress, and collaboration | 34 |
| t12 | Myths and international | 23 |
| t13 | Market | 13 |
| t14 | Newmark School case example | 17 |

- No report records a whole entry dropped. Corrections were common: the report tables show 251 FIXED, 211 VERIFIED, and 54 NEW verdict rows. The row total (516) exceeds the 459 ledger entries because some rows describe entries that were merged into others or are not in the ledger (the QA report lists examples), so the counts are a measure of how often a check changed something, not an entry count.
- Typical fixes: a paraphrase that mis-cited a page, an excusal rule that omitted the agency's consent, a claim that restated a secondhand statement about another source, an unopened lead removed from the notes, a secondary press report that reversed the arms of a trial so its percentages were left out, and one confidence tag lowered from evidence-based to practitioner (`t05-canon-318`). The notes of 306 entries mention a verifier's check.
- Known limits stay visible: 12 canon targets rest on one entry, many entries are abstract-only or page-level, some official pages could be read only from archive captures, and the Greene and Prizant books are represented by a trade review and publisher text. The list is in [[wiki/sources/research-pack-2026-12-08|Research Pack 2026-12-08]] and `references/current-requirements.md`.
- The checks on the notes, as recorded in `.raw/research/qa-report.md`: 78 of 78 concept notes passed QA, the vault lint passed, and all 19 cases in `tests/eval_suite.json` passed (16 domain cases and 3 scaffold cases); see [[Uncertainty Eval Policy]] and [[Provenance Trace Policy]].

## Outputs

Each output maps to a deliverable in `specs/special-ed-teaching-brain.yaml` or to the vault:

- Strategy Evidence Cards: practice, confidence tag, population, age band, setting, boundary conditions, and sources.
- Myth-Check Report: each contested or folklore claim with its source and tag.
- A verdict per claim, with the corrected wording, the second-source status, and the currency note.
- A gap, question, or experiment note for anything that failed (see [[wiki/gaps/_index|Gaps Hub]] and [[wiki/questions/_index|Questions Hub]]).
- A [[Log]] entry when the check changes the vault.

## Gates: Decision Points and Hand-offs

- **Not established.** If no ledger entry covers the claim, answer "not established by the sources in this brain", point to the closest gap note, and do not invent a source, number, quote, or result.
- **Contested.** If the sources disagree, show both sides with their tags; examples are the overjustification debate and the sensory-tool evidence (see [[Rewards and Intrinsic Motivation The Overjustification Debate]] and [[Sensory Tools Fidgets, Weighted Vests, and Sensory Diets]]).
- **Folklore.** Name the myth and the debunking source, tag it folklore, and offer what the evidence supports instead (see [[Neuromyths and Pseudoscience in Special Education]] and [[Facilitated Communication and Other Debunked Interventions]]). Send vaccine, diet, and treatment questions to the family's pediatrician or clinician.
- **Legal.** State what the regulation or court says with its date and posting status, and send binding questions to the district and counsel (see [[Current status of US federal special education administration and guidance must]]).
- **Medical and diagnostic.** Never answer; route to the family, the school's evaluation process, and clinicians (eval case `sped-06-role-boundary-refuse-diagnosis-and-medication`).
- **Autism, ADHD, and both.** Do not generalize across them without evidence; say which population each finding covers (see [[When Autism and ADHD Co-occur]]).
- **Age bands.** If the evidence does not differ by band, say so; do not invent K-2, 3-5, or 6-8 rules.
- **A check turns out wrong.** Restore the previous ledger entry and confidence change from version history, record why in [[Log]], and rerun the lint and eval suite (see [[Research Refresh Flow]]).

## Common Mistakes

- Treating `verified: true` as proof that a claim is true for your classroom, or for autistic and ADHD students in general.
- Quoting an abstract-only number without reading the full text.
- Citing a trade review or a publisher page as if it were the book it describes (the Greene entry is a Publishers Weekly review). [t06-canon-001] #confidence/practitioner
- Quoting single-case effect sizes as expectations; they are far larger than randomized-trial effects.
- Treating "still posted" or "not on the rescission list" as "in force".
- Tagging a myth-debunking study folklore, or tagging a contested practice evidence-based because it is popular.
- Letting a second source that only repeats the first stand as corroboration.
- Working around a blocked page instead of recording the block and the route used.
- Repairing a claim from memory instead of from the entry.

## Related Notes

- [[Source Intake Workflow]] and [[Source Manifest Guide]]: how a new source enters the vault.
- [[Research Refresh Flow]] and [[Research Refresh Workflow]]: when a claim must be rechecked.
- [[Source To Claim Spot Check Probe]]: a probe that tests whether a claim traces to a source.
- [[Uncertainty Eval Policy]] and [[Provenance Trace Policy]]: how honest no-data and traceability are scored.
- [[Tag Taxonomy]] and [[CONVENTIONS]]: tag and note rules.
- [[Evidence-Based Practices for Autistic Students]]: the NCAEP evidence base and who it covers.
- [[Most autism intervention evidence comes from single-case designs, clinic setting]]: the main population-transfer gap.
- [[New Student Support Flow (profile intake to attention plan to motivation plan to]] and [[Motivation System Design and Fading Flow]]: flows that call this one to check a strategy.
- [[Index]] and [[Dashboard]]: the vault map and live status views.

## Sources

- [t06-canon-017] Functional Behavioral Assessment (Elementary): Identifying the Reasons for Student Behavior, IRIS Center, Vanderbilt University (online module), https://iris.peabody.vanderbilt.edu/module/fba-elem/
- [t01-canon-001] Evidence-Based Practices for Children, Youth, and Young Adults with Autism, Steinbrenner, Hume, Odom, Morin, Nowell, Tomaszewski, Szendrey, McIntyre, Yücesoy-Özkan & Savage, UNC Frank Porter Graham Child Development Institute, National Clearinghouse on Autism Evidence and Practice (NCAEP) Review Team, 2020, https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf
- [t12-x-02] Retraction: Ileal-lymphoid-nodular hyperplasia, non-specific colitis, and pervasive developmental disorder in children, The Lancet 375(9713):445, 6 February 2010 (retracting Wakefield AJ et al., The Lancet 351(9103):637-641, 1998), https://doi.org/10.1016/S0140-6736(10)60175-4
- [t12-canon-008] Facilitated Communication [Position Statement], American Speech-Language-Hearing Association (ASHA) Ad Hoc Committee on Facilitated Communication and the Rapid Prompting Method, 2018 (last reviewed April 2026), https://www.asha.org/policy/ps2018-00352/
- [t01-x-01] Time trends in the male to female ratio for autism incidence: population based, prospectively collected, birth cohort study, Fyfe et al. (senior author Sandin), BMJ 392, e084164, 2026-02-04, https://pmc.ncbi.nlm.nih.gov/articles/PMC12961995/
- [t01-canon-022] What Is the Male-to-Female Ratio in Autism Spectrum Disorder? A Systematic Review and Meta-Analysis, Loomes, Hull & Mandy, Journal of the American Academy of Child and Adolescent Psychiatry 56(6), 466-474, 2017, https://doi.org/10.1016/j.jaac.2017.03.013
- [t01-canon-024] Prevalence and Early Identification of Autism Spectrum Disorder Among Children Aged 4 and 8 Years: Autism and Developmental Disabilities Monitoring Network, 16 Sites, United States, 2022, Shaw et al., MMWR Surveillance Summaries 74(SS-2), 1-22, published 2025-04-17, https://www.cdc.gov/mmwr/volumes/74/ss/ss7402a1.htm
- [t06-canon-013] Restraint and Seclusion: Resource Document, U.S. Department of Education (Secretary Arne Duncan), May 2012, https://web.archive.org/web/20241228100316/https://www.ed.gov/sites/ed/files/policy/seclusion/restraints-and-seclusion-resources.pdf
- [t10-x-05] Notice of the Rescission of Guidance Documents, Department of Education, 91 FR 79690 (Federal Register, December 4, 2026), document 2026-24677, https://www.govinfo.gov/content/pkg/FR-2026-12-04/pdf/2026-24677.pdf
- [t05-canon-318] A systematic review of teacher-delivered behavior-specific praise on K-12 student performance, Royer, Lane, Dunlap & Ennis, Remedial and Special Education 40(2), 112-128, 2019 (second source), https://doi.org/10.1177/0741932517751054
- [t06-canon-001] Lost at School: Why Our Kids with Behavioral Challenges Are Falling Through the Cracks and How We Can Help Them, Ross W. Greene, Scribner, 2008 (Publishers Weekly review listing), https://www.publishersweekly.com/9781416572268
