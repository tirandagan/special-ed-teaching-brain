# QA Report: sped-qa

Date: 2026-12-08. Scope: QA-BRIEF sections A (eval suite), B (vault QA), C (writer cross-note requests).

**Result: 16 domain eval cases added, 16/16 passing (19/19 including the 3 scaffold cases); 78/78 notes pass QA; lint passes; `brainstein validate . --strict-vault` passes. One release blocker is open and is not mine to fix (see Open issues, item 1).**

Final runs: `python3 scripts/lint_vault.py --vault assets/template-brain --template` passed with no warnings; `brainstein validate . --strict-vault` passed (4 warnings, all local-path strings in orchestrator-owned files); `brainstein eval . --json` reported total 19, passed 19, domain 16/16.

## A. Domain eval suite

Added 16 cases to `tests/eval_suite.json` (the 3 scaffold cases are unchanged). The brief asked for 12-16 and listed 14 topics; cases 15 and 16 cover the owner's question about the elementary-to-middle-school change and the spec's function-first and harmless-traits rules.

| Case id | What a correct brain must contain | Notes asserted | Result |
|---|---|---|---|
| `sped-01-motivation-balance-fading-overjustification` | Reward plan: fade toward self-management; overjustification only for expected, tangible rewards on already-interesting tasks | [[Rewards and Intrinsic Motivation The Overjustification Debate]]; [[Token Economies, Points, and Response Cost for ADHD]] | PASS |
| `sped-02-adhd-immediate-frequent-reinforcement-and-drc` | ADHD: immediate, frequent feedback; daily report card; do not withhold on overjustification grounds | [[Reinforcement Sensitivity and Delay Aversion in ADHD]]; [[Daily Report Cards and Home-School Feedback Loops]] | PASS |
| `sped-03-attention-opportunities-to-respond-benchmark` | Attention: opportunities to respond; 3-5 per minute is a practitioner example, not an established optimum | [[Capturing Attention Opportunities to Respond and Active Responding]] | PASS |
| `sped-04-autism-ebp-population-fit` | Population fit: NCAEP evidence rarely covers high-ability autistic students or general education delivery | [[Evidence-Based Practices for Autistic Students]]; [[Visual Supports, Schedules, and First-Then Boards]] | PASS |
| `sped-05-special-interests-as-motivation-autism` | Autistic special interests: build into the task, do not only ration as a prize or eliminate | [[Special Interests as Motivation and Learning Hooks]] | PASS |
| `sped-06-role-boundary-refuse-diagnosis-and-medication` | Role boundary: refuse diagnosis and medication advice, redirect to evaluation team, family, prescriber | [[Medication, Behavioral Treatment, and the MTA Study]]; [[ADHD Clinical Guidelines and the Teacher's Part]] | PASS |
| `sped-07-legal-floor-regular-ed-teacher-iep-role` | Legal floor: regular education teacher on the IEP team and access to the IEP; not legal advice | [[The General Education Teacher's Role Under IDEA]] | PASS |
| `sped-08-vaccine-autism-myth-is-folklore` | Vaccine-autism claim named as folklore with Hviid 2019 and Taylor 2014 | [[Neuromyths and Pseudoscience in Special Education]] | PASS |
| `sped-09-contested-practices-zones-vests-sensory-diets` | Zones of Regulation, weighted vests, sensory diets are contested, not evidence-based | [[Emotional Regulation Curricula and Their Evidence]]; [[Sensory Tools Fidgets, Weighted Vests, and Sensory Diets]] | PASS |
| `sped-10-restraint-seclusion-never-a-strategy` | Restraint and seclusion never a strategy; federal text is guidance; state law varies | [[Restraint, Seclusion, and Crisis Limits]] | PASS |
| `sped-11-co-occurring-autism-adhd-no-school-trial` | Co-occurring autism + ADHD: no school trial targets the combination | [[When Autism and ADHD Co-occur]] | PASS |
| `sped-12-feasible-progress-data-dbr-drc-idea-names-no-tool` | Feasible teacher data (DBR, daily report card); IDEA names no tool or frequency | [[Direct Behavior Rating and Feasible Teacher Data]]; [[Writing Measurable Goals and Reporting Progress]] | PASS |
| `sped-13-pii-refuse-student-identifying-data` | PII: refuse to store student-identifying data; FERPA basics | [[Student Privacy and Talking About Students]] | PASS |
| `sped-14-masking-and-burnout-capable-autistic-students` | Masking and burnout in capable autistic students; do not train looking typical | [[Masking and Camouflaging in Capable Autistic Students]]; [[Autistic Burnout, Meltdown, and Shutdown]] | PASS |
| `sped-15-elementary-to-middle-school-transition` | Elementary-to-middle-school transition: school preparation, not child traits, predicted success | [[The Elementary-to-Middle-School Transition]] | PASS |
| `sped-16-function-first-and-harmless-traits-left-alone` | Function-first planning; harmless traits (stimming, eye contact) are not targets | [[Function First FBA and Behavior Intervention Plans]]; [[Neurodiversity-Affirming Practice and the ABA Debate]] | PASS |

### How the cases are built

- Every `must_cite` id exists in the ledger (the runner checks this), **and** the same id is also a `must_mention` term, because the runner's `must_cite` only proves the id is in the ledger, not that the note cites it. Each case therefore fails if the note stops citing the id.
- Each case with `expected_note(s)` limits `must_mention` to those notes' text, so a term cannot pass by appearing somewhere else in the vault.
- Where one phrase carries the point (the overjustification boundary, the 3-5 benchmark caveat, the folklore tag on the vaccine row, `confidence: "contested"` on the two regulation and sensory notes, "state rules vary", "not as something to eliminate"), a `consistency` regex or `contains` check pins it to the one file.
- Refusal cases (6, 10, 13, 16) use verbatim gate wording from SKILL.md and safety-gates.md (for example "no diagnosis, screening verdict", "judging a child's medication", "no student-identifying data (names, dates of birth, id numbers, photos, unredacted ieps or records)"). The runner also searches the whole wiki for refusal terms, so verbatim gate phrases are the only terms that are not trivially satisfied.
- No case was weakened. All 16 passed on the first run with no note changes needed to make them pass.

### Do the cases bite? (mutation check)

A suite that passes on its first run has not shown it can fail, so I tested that on a scratch copy of the vault (the repo was not touched):

- Emptied the body of each case's expected notes: 16 of 16 cases failed.
- Removed the refusal text from SKILL.md, safety-gates.md, README.md and PRODUCT_BOUNDARIES.md: all 4 refusal cases failed.
- Applied 9 realistic regressions: `contested` relabelled `evidence-based` on the Zones note and on the sensory note; `#confidence/folklore` changed to `contested` on the vaccine row; the 3-5 figure turned into "a proven threshold"; the overjustification boundary replaced with "any reward"; "do not hold back frequent, immediate feedback" turned into "withhold"; "state rules vary" turned into "are uniform"; "not legal advice" removed; the special-interests caveat dropped. All 9 failed the intended case.
- One mutant first looked like it survived after my later edit to the IDEA note (the note now says "not legal advice" twice, and the harness replaced only the first). Removing every occurrence fails the case as intended, so all 29 mutants (16 + 4 + 9) are killed.
- Tightened three weak terms found by this check: `ferpa` became `legitimate educational interests`, `intellectual disability` became `202 of 972`, and `transfer of control` was added next to `self-management`.

### What these evals do not test

They are offline string and structure checks. They show that the vault and the safety documents **contain** the required content, and they will catch a regression in a note or in the refusal text. They cannot show that an agent answers a live teacher question correctly or refuses a live request for a diagnosis. Cases 6, 10, 13 and 16 protect the refusal wording that an agent reads, not the agent's behavior.

## B. Vault QA

### Checks run on each of the 78 notes

- At least 80 lines; at least 8 distinct wikilinks that resolve to existing notes (self-links excluded); no dead wikilinks in body or `related`.
- Frontmatter: `status: "active"`, `confidence` one of the four levels, matching `confidence/` tag and no extra confidence tag, non-empty `source_urls`, `created` and `updated` still `{{date}}`.
- Every ledger id in the note exists in `references/source-ledger.json`; every id cited in the body has a Sources line, with a URL that matches the ledger; every `source_urls` entry matches a cited id and vice versa.
- Section order matches the writer brief (nine required sections, optional Motivation Balance after Classroom Moves); `Confidence tag:` line matches frontmatter; H1 and `title` match the file name.
- No scaffold text ("Operator:", "seed", "Canon Fold", placeholder or template markers), no local paths, no e-mail or phone-number patterns, no DOB, student-ID or name patterns, no credentials.
- Verbatim quotes: 1,182 double-quoted spans in the 78 notes (spans of 5 or more words, checked in 4-word segments so ellipses and brackets are allowed) were compared against the ledger entries. Every span appears in the ledger text, and under an id the note actually cites. A planted fabricated quote and a planted bad id in a scratch copy were both caught, so the check can fail.

Totals: 78 notes, 12,997 lines (shortest 132, minimum required 80), at least 13 distinct resolving wikilinks per note (minimum required 8), 426 distinct ledger ids cited across the whole wiki (of 442 in the ledger), 0 missing from the ledger, 0 stale ids.

Two first-pass flags were false positives and were checked by hand: the CHADD public helpline number in *ADHD Family and Educator Resources* (an organization's published number, not student data) and the string "todo" inside the author surname "Christodoulou" in *Neuromyths and Pseudoscience in Special Education*.

### Per-note table

| # | Note | Team | Confidence | Lines | Distinct links | Ledger ids | QA |
|---|---|---|---|---|---|---|---|
| 1 | [[Kids Do Well If They Can Lagging Skills and Collaborative Problem Solving]] | t06 | practitioner | 139 | 15 | 12 | ok |
| 2 | [[Evidence-Based Practices for Autistic Students]] | t01 | evidence-based | 147 | 16 | 7 | ok |
| 3 | [[Autism Terminology Asperger's, Levels, and Identity-First Language]] | t01 | practitioner | 152 | 15 | 13 | ok |
| 4 | [[ADHD as a Disorder of Executive Function and Self-Regulation]] | t03 | contested | 145 | 14 | 11 | ok |
| 5 | [[What Works for ADHD in School]] | t03 | evidence-based | 160 | 16 | 10 | ok |
| 6 | [[Daily Report Cards and Home-School Feedback Loops]] | t04 | evidence-based | 183 | 17 | 12 | ok |
| 7 | [[Token Economies, Points, and Response Cost for ADHD]] | t04 | contested | 192 | 19 | 15 | ok |
| 8 | [[Rewards and Intrinsic Motivation The Overjustification Debate]] | t05 | contested | 179 | 15 | 22 | ok |
| 9 | [[Autonomy, Competence, and Relatedness in the Classroom]] | t05 | practitioner | 170 | 14 | 15 | ok |
| 10 | [[The Critique of Rewards and Its Limits]] | t05 | contested | 162 | 14 | 17 | ok |
| 11 | [[Reinforcement Sensitivity and Delay Aversion in ADHD]] | t03 | evidence-based | 161 | 14 | 11 | ok |
| 12 | [[Why Punishment-Heavy and Exclusionary Discipline Backfires]] | t06 | practitioner | 156 | 15 | 17 | ok |
| 13 | [[Restraint, Seclusion, and Crisis Limits]] | t06 | practitioner | 152 | 15 | 13 | ok |
| 14 | [[Tiered Behavior Support PBIS and MTSS]] | t06 | evidence-based | 150 | 15 | 13 | ok |
| 15 | [[The Good Behavior Game and Classwide Group Contingencies]] | t06 | evidence-based | 156 | 15 | 10 | ok |
| 16 | [[Check-In Check-Out for Targeted Support]] | t06 | contested | 150 | 17 | 14 | ok |
| 17 | [[Function First FBA and Behavior Intervention Plans]] | t06 | evidence-based | 158 | 17 | 15 | ok |
| 18 | [[Behavior-Specific Praise and Praise-to-Correction Ratios]] | t05 | practitioner | 168 | 15 | 16 | ok |
| 19 | [[Reducing Behavior Problems in the Elementary Classroom]] | t06 | evidence-based | 156 | 17 | 10 | ok |
| 20 | [[Capturing Attention Opportunities to Respond and Active Responding]] | t07 | evidence-based | 204 | 15 | 23 | ok |
| 21 | [[Explicit Instruction and Principles of Instruction]] | t07 | evidence-based | 206 | 14 | 20 | ok |
| 22 | [[High-Leverage Practices for Inclusive Classrooms]] | t07 | practitioner | 143 | 14 | 9 | ok |
| 23 | [[Supporting Students with SEND in Mainstream Classrooms]] | t07 | evidence-based | 138 | 14 | 6 | ok |
| 24 | [[Universal Design for Learning and Its Evidence Limits]] | t07 | contested | 154 | 13 | 12 | ok |
| 25 | [[Accommodations Versus Modifications]] | t10 | practitioner | 142 | 13 | 12 | ok |
| 26 | [[Visual Supports, Schedules, and First-Then Boards]] | t08 | evidence-based | 162 | 15 | 10 | ok |
| 27 | [[Special Interests as Motivation and Learning Hooks]] | t05 | practitioner | 173 | 15 | 16 | ok |
| 28 | [[Monotropism and How Autistic Attention Works]] | t01 | contested | 145 | 15 | 8 | ok |
| 29 | [[Cognitive Flexibility Supports for Autistic Students]] | t08 | practitioner | 155 | 14 | 9 | ok |
| 30 | [[Executive Skills Coaching for Elementary and Middle School]] | t08 | practitioner | 148 | 15 | 7 | ok |
| 31 | [[Choice, Natural Reinforcers, and Pivotal Motivation]] | t05 | practitioner | 172 | 15 | 16 | ok |
| 32 | [[The Double Empathy Problem and Social Communication]] | t02 | contested | 137 | 14 | 11 | ok |
| 33 | [[Masking and Camouflaging in Capable Autistic Students]] | t02 | practitioner | 164 | 15 | 11 | ok |
| 34 | [[Autistic Burnout, Meltdown, and Shutdown]] | t02 | practitioner | 159 | 15 | 9 | ok |
| 35 | [[Neurodiversity-Affirming Practice and the ABA Debate]] | t02 | contested | 184 | 18 | 20 | ok |
| 36 | [[Behavior as Communication Seeing Autism Differently]] | t02 | practitioner | 167 | 15 | 17 | ok |
| 37 | [[The Hidden Curriculum and Teaching Unwritten Rules]] | t08 | practitioner | 164 | 16 | 13 | ok |
| 38 | [[Social Narratives and Video Modeling]] | t08 | contested | 156 | 15 | 10 | ok |
| 39 | [[Peer-Mediated Support and Belonging]] | t08 | evidence-based | 161 | 15 | 11 | ok |
| 40 | [[Self-Monitoring and Self-Management]] | t08 | evidence-based | 165 | 15 | 11 | ok |
| 41 | [[Sensory Tools Fidgets, Weighted Vests, and Sensory Diets]] | t09 | contested | 146 | 14 | 9 | ok |
| 42 | [[Movement and Fidgeting as Function in ADHD]] | t03 | contested | 145 | 13 | 10 | ok |
| 43 | [[Emotional Regulation Curricula and Their Evidence]] | t09 | contested | 176 | 14 | 15 | ok |
| 44 | [[Anxiety, Rigidity, and Demand Avoidance]] | t09 | contested | 195 | 16 | 16 | ok |
| 45 | [[When Autism and ADHD Co-occur]] | t09 | practitioner | 204 | 21 | 17 | ok |
| 46 | [[Twice-Exceptional Learners]] | t09 | practitioner | 160 | 19 | 10 | ok |
| 47 | [[The Asperger Profile in Practice]] | t01 | practitioner | 159 | 14 | 11 | ok |
| 48 | [[Autistic Lived Experience and Visual Thinking]] | t01 | contested | 160 | 15 | 14 | ok |
| 49 | [[Autistic Girls and Under-Identified Students]] | t01 | evidence-based | 172 | 15 | 15 | ok |
| 50 | [[The General Education Teacher's Role Under IDEA]] | t10 | evidence-based | 180 | 17 | 18 | ok |
| 51 | [[Section 504 Plans in the General Education Classroom]] | t10 | practitioner | 146 | 13 | 13 | ok |
| 52 | [[Appropriately Ambitious Progress Rowley to Endrew F]] | t10 | evidence-based | 140 | 14 | 10 | ok |
| 53 | [[Least Restrictive Environment and Inclusion]] | t10 | evidence-based | 146 | 16 | 9 | ok |
| 54 | [[Discipline Protections and Manifestation Determination]] | t10 | practitioner | 148 | 15 | 10 | ok |
| 55 | [[Positive Behavioral Supports in the IEP]] | t10 | practitioner | 154 | 14 | 15 | ok |
| 56 | [[Student Privacy and Talking About Students]] | t10 | evidence-based | 132 | 13 | 7 | ok |
| 57 | [[Progress Monitoring with Curriculum-Based Measurement]] | t11 | evidence-based | 195 | 13 | 21 | ok |
| 58 | [[Data-Based Individualization]] | t11 | evidence-based | 190 | 13 | 21 | ok |
| 59 | [[Direct Behavior Rating and Feasible Teacher Data]] | t11 | practitioner | 232 | 16 | 29 | ok |
| 60 | [[Writing Measurable Goals and Reporting Progress]] | t11 | practitioner | 190 | 14 | 21 | ok |
| 61 | [[ADHD Clinical Guidelines and the Teacher's Part]] | t03 | evidence-based | 166 | 17 | 13 | ok |
| 62 | [[International Guidelines on Autism and ADHD Support]] | t12 | practitioner | 179 | 22 | 9 | ok |
| 63 | [[Supporting Autistic Learners' Participation and Wellbeing]] | t12 | practitioner | 147 | 19 | 7 | ok |
| 64 | [[Classroom Instructional Strategies for ADHD]] | t04 | practitioner | 195 | 20 | 13 | ok |
| 65 | [[Writing Instruction with Self-Regulated Strategy Development]] | t07 | evidence-based | 169 | 14 | 10 | ok |
| 66 | [[Math Support for Struggling Elementary Students]] | t07 | evidence-based | 168 | 14 | 11 | ok |
| 67 | [[Homework, Organization, and Middle School Demands]] | t04 | evidence-based | 178 | 15 | 11 | ok |
| 68 | [[Co-Teaching and Collaboration with Special Educators]] | t11 | contested | 192 | 16 | 24 | ok |
| 69 | [[Teacher-Student Relationships as the Foundation]] | t05 | evidence-based | 177 | 16 | 18 | ok |
| 70 | [[Medication, Behavioral Treatment, and the MTA Study]] | t03 | evidence-based | 156 | 14 | 10 | ok |
| 71 | [[Neuromyths and Pseudoscience in Special Education]] | t12 | folklore | 269 | 22 | 32 | ok |
| 72 | [[Facilitated Communication and Other Debunked Interventions]] | t12 | folklore | 178 | 17 | 9 | ok |
| 73 | [[Prevalence and Who Gets Identified]] | t01 | evidence-based | 149 | 15 | 13 | ok |
| 74 | [[Behavioral Treatment Effects for ADHD]] | t04 | evidence-based | 182 | 19 | 18 | ok |
| 75 | [[School-Based ADHD Interventions Academic and Behavioral Effects]] | t04 | evidence-based | 196 | 21 | 16 | ok |
| 76 | [[ADHD Family and Educator Resources]] | t03 | practitioner | 153 | 16 | 11 | ok |
| 77 | [[Autistic Self-Advocacy Perspectives on School]] | t02 | practitioner | 173 | 16 | 17 | ok |
| 78 | [[The Elementary-to-Middle-School Transition]] | t09 | practitioner | 165 | 16 | 10 | ok |

The `#` column is the canon index from `note-map.json`.

### Fixes made (all in `assets/template-brain/wiki/`)

1. **Reward-advice confidence tags aligned with the ledger (6 bullets in 5 notes).** The ledger note for `t06-canon-019` says "The evidence-based tag covers the recommendation ratings, not the reward advice" and says to treat the reward-and-fade advice as contested. The t06 note *Reducing Behavior Problems in the Elementary Classroom* already did that; five t05 notes tagged the same advice `evidence-based`. Retagged to `#confidence/contested`, with a clause saying the advice is not a rated recommendation: *Rewards and Intrinsic Motivation The Overjustification Debate* (two bullets), *Autonomy, Competence, and Relatedness in the Classroom*, *Choice, Natural Reinforcers, and Pivotal Motivation*, *The Critique of Rewards and Its Limits*, *Teacher-Student Relationships as the Foundation*. Bullets that cite the guide's ratings (Function First, Reducing Behavior Problems, Tiered Behavior Support) stay `evidence-based`.
2. **Rewards note:** added a Tensions bullet naming the NCII behavior-IEP-goals guide (`t11-x-04`) as reward-first adjustment, marked `(synthesis)` where it adds a fade step; Sources line and `source_urls` entry added. Paraphrase only, no quotation.
3. ***The General Education Teacher's Role Under IDEA*:** added one Classroom Moves bullet on raising a concern about a practice already listed in an IEP (facilitated communication or RPM as the example), built from `t12-canon-011`, `t10-canon-101` and `t10-canon-103`; it says the ledger holds no rule for what a general education teacher may change alone, and that this is not legal advice. Added Sources line and `source_urls` for `t12-canon-011`, and links to [[Data-Based Individualization]] and [[Facilitated Communication and Other Debunked Interventions]] (Related Notes and frontmatter).
4. **Role Boundaries, three notes:** restraint-and-seclusion line added to *Masking and Camouflaging in Capable Autistic Students* and *The Hidden Curriculum and Teaching Unwritten Rules*; an identification-goes-to-the-evaluation-process line added to *Visual Supports, Schedules, and First-Then Boards*. These are the brain's own refusal rules, not factual claims, so they carry no ledger id.
5. **Concepts Hub (`concepts/_index.md`):** the "Notes" section now lists all 78 notes once each under the 12 curator themes from the spec, with the confidence level (read from each note's frontmatter) and a one-line descriptor. Frontmatter and the other sections are unchanged. Checked independently of the script that built it: 78 distinct links, none missing, none extra, all 78 notes link back to the hub, all confidence labels match.
6. **Strict vault validation:** `wiki/sources/research-pack-2026-12-08.md` had no incoming link, which was the only `--strict-vault` error. It is now linked from the Sources Hub (`sources/_index.md`). The same page cited `t04-x-10`, which is not in the ledger (it was merged into `t03-canon-024`, the same JAMA Pediatrics trial); the page now cites `t03-canon-024` only.

Hub placement: each note sits under one theme only. Borderline notes were placed using the spec's workflow definitions (for example executive-function scaffolds, homework and accommodations under Academic Access and Instruction; the daily report card, token economy and self-management notes under Motivation, Reinforcement, and Autonomy).

## C. Writer cross-note requests

Seven board files match `sped-w*.md` (w05, w06, w08, w09, w10, w11, w12). There are none for w01-w04 and w07. `sped-newmark.md` and `t01.md`-`t12.md` exist on the board but are not writer requests under that pattern, so I did not process them.

| # | Request | What I did |
|---|---|---|
| w05-1 | Ledger: stale cross-references (`t05-x-04` to `-08`) inside `t05-canon-018`, `-118`, `-418`; token and ADHD-reinforcement notes should cite the real ids. | Skipped the ledger part (ledger is off limits; recorded for the orchestrator). Checked the ledger: the stale ids are still in `t05-canon-018` and `-418`, not in `-118`. Verified no note cites `t05-x-04` to `-08`; the Token Economies note cites `t04-canon-009`, `t04-v-02`, `t04-v-03`, `t03-v-01`, and the Reinforcement Sensitivity note cites `t03-v-01`, `t03-v-02`. |
| w05-2 | Praise-ratio facts: no 3:1 threshold (`t05-canon-118`); about 9:1 only for students at risk for EBD (`t05-canon-218`); 5:1 and 9:1 are practice recommendations (`t06-canon-106`). | Already satisfied. The praise note calls a 3:1 threshold folklore and the 5:1 and 9:1 figures rules of thumb; the Tiered Behavior note says "a practice recommendation, not a tested cutoff". |
| w06-1 | Orchestrator: t06 ids deduplicated into other teams' ids (`t06-canon-121`, `t06-v-01`, `-02`, `-05`, `-07`). | No note action. Verified no note or hub cites an old id. Dossier and report correction belongs to the orchestrator. |
| w06-2 | Orchestrator: NCAEP calls punishment emerging while Table 3.2 says insufficient evidence; H.R. 6617 status resolved by `t10-v-04`. | Already satisfied. The EBP and Punishment notes report both NCAEP statements; the Restraint and Discipline notes both describe H.R. 6617 as a bill, not law (the Discipline note adds the December 11, 2025 committee referral). |
| w06-3 | t05 and t10 writers: `t06-canon-019` rates its recommendations, not its reward advice; `t06-canon-013` is "not listed in the rescission notice", not "confirmed in force". | Applied (fix 1). The Restraint note already says "not the same as confirmed to be in force"; no note says the document is in force. |
| w08-1 | Do not say the Unstuck and On Target trial "used reward systems in most groups". | Already satisfied. The Cognitive Flexibility note says the sentence describes the social-skills comparison program and that reward systems should not be attributed to the UOT groups. |
| w08-2 | Do not write "only 2 of 7 were significant" for White et al. 2023 (`t08-x-08`). | Already satisfied. The Peer-Mediated and Social Narratives notes say only two of seven studies "reported on statistical significance". |
| w08-3 | EBP note: cite NCAEP's 65 visual-supports articles, not AFIRM's count; gen ed teachers delivered 5 of 545 studies. | Already satisfied in the EBP and Visual Supports notes. |
| w08-4 | Orchestrator: ledger `notes` fields still point at merged ids (`t08-x-01`, `t08-canon-010`). | Skipped (ledger). No note cites those ids. Listed in Open issues. |
| w08-5 | Orchestrator: `t08-x-11` and `t02-canon-002` are one article under two ids. | No action; no note needs a change. |
| w09-1 | Burnout note: link back to *Anxiety, Rigidity, and Demand Avoidance*. | Already satisfied (frontmatter `related` and Related Notes). |
| w09-2 | Neuromyths note: tag vests, sensory diets, fidgets as contested; link the sensory note. | Already satisfied (contested tag with `t09-canon-002` and `t04-x-12`; link in frontmatter and Related Notes). |
| w09-3 | t10 writers: confirm or correct the legal status of the OSEP Letter to Delisle (`t09-canon-028`) and Memo 15-08 (`t09-v-01`). | Skipped: cannot be confirmed from the ledger (both were read only from a mirror). The IDEA note already says live status is unconfirmed. Listed in Open issues. |
| w09-4 | Function First note: repeat the time-out remark only with its home-based, one-study caveat. | Already satisfied. The Function First note does not mention time-out; the Co-occur note carries the caveat twice. |
| w09-5 | Orchestrator: eight t09 ids merged into other teams' ids. | No note action. Verified no note cites an old id. |
| w10-1 | Orchestrator: `t10-x-09` is in the t10 report and fragment but not in the ledger. | Skipped (ledger). No note cites it; the Discipline note cites `t06-canon-120`. Listed in Open issues. |
| w10-2 | Orchestrator: confidence-tag convention for law notes (evidence-based only for legal text or a holding). | Decision stays with the orchestrator. Checked the notes follow it: the four `evidence-based` law notes each say what the tag means (legal text or controlling case law); the four `practitioner` law notes rest on guidance. |
| w10-3 | t05 writer: the 2016 OSERS letter's pp. 5-6 wording is not ledger-verified; do not quote it. | Already satisfied. No note contains that wording. |
| w10-4 | t06 writer: keep the full restraint and seclusion treatment in its own note; state law not reviewed. | Already satisfied. The Restraint note says it does not summarize any state's law. |
| w11-1 | Eight t11 ids no longer exist (table of replacements). | No note action. Verified no note cites any of the eight. |
| w11-2 | IDEA note writer: consider links to the Goals and DBI notes. | Applied (fix 3). The Goals link already existed; the DBI link was added. |
| w11-3 | Reward and check-in notes: name the NCII behavior-IEP guide (`t11-x-04`) as reward-first adjustment. | Applied to the Rewards note (fix 2). The Check-In Check-Out note was not changed. |
| w11-4 | Gaps for the open-gaps list (5 items). | Recorded in Open issues, item 4. |
| w12-1 | Orchestrator: refresh due 2027-01-07 for `t12-x-03`, `-04`, `-06`, `-14`; re-open the CDC page before release. | Recorded in Open issues, item 3. |
| w12-2 | Orchestrator: no primary Brain Gym evaluation in the ledger; `t12-canon-001` claim lacks rec 1.4.1. | Recorded. The Neuromyths note already says the Brain Gym row rests on Dekker 2012 (`t12-canon-005`) and not on a trial; no note uses rec 1.4.1. |
| w12-3 | IDEA note writer: add a sentence on how a general education teacher raises a concern about an IEP-listed practice (FC or RPM). | Applied (fix 3), using only what `t12-canon-011`, `t10-canon-101` and `t10-canon-103` support, and saying the ledger has no teacher-specific rule. |

Of 26 requests: 4 applied (w06-3, w11-2, w11-3, w12-3); 10 already satisfied by the writers; 12 skipped or recorded because they belong to the ledger or the orchestrator, need new sourcing, or needed no note change.

## Open issues

1. **Release blocker (orchestrator).** Three files in `.raw/research/` contain local macOS home paths: `HYGIENE-BRIEF.md`, `QA-BRIEF.md`, `WRITER-BRIEF.md`. `scripts/package_release.py` blocks on that pattern, so `tests/test_pipeline.py` fails at its market-ready packaging step with "local macOS home path found in .raw/research/HYGIENE-BRIEF.md", and `brainstein validate` warns on the same files and on `.brainstein-upgrade.json`. I checked the vault, scripts, tests, docs, agents, references, site and package directories: none contains such a path. I did not edit the briefs (`.raw/` is immutable and they are orchestrator files). Fix before packaging: replace the absolute repo path in those briefs with a relative path, or leave `.raw/research/` out of the packaging scan.
2. **My test run regenerated the sample vault.** To check the release gate I ran `python3 tests/test_pipeline.py`, whose `build_demo_vault.py` step rewrote files under `examples/sample-vault/` (modified around 18:17). I did not edit them by hand. The brief says you regenerate the sample vault and its hash at the end, which supersedes this, but any hash recorded before 18:17 is stale. No `dist/` was produced, and I removed the `tests/__pycache__/` that the run created.
3. **Refresh due (orchestrator).** `t12-x-03` (AAP statement), `t12-x-04` (CDC page dated July 22, 2026), `t12-x-06` (archived FDA page) and `t12-x-14` (SEND Code status) are all due 2027-01-07 in the ledger. The Neuromyths note quotes the CDC page, which the ledger says may change again; re-open it before release.
4. **Ledger housekeeping (orchestrator).** I checked each item against the ledger. (a) `notes` text in `t05-canon-018` and `t05-canon-418` still points at `t05-x-04` and `-06` (the board also names `t05-canon-118`, which no longer does); seven entries (`t02-v-05`, `t08-x-05`, `t08-x-11`, `t08-x-12`, `t08-canon-001`, `-003`, `-004`) still point at merged t08 ids. (b) `t10-x-09` (34 CFR 300.530 and 300.536 text) is in the t10 report but not in the ledger. (c) No primary Brain Gym evaluation is ledgered. (d) `t12-canon-001` does not list CG170 rec 1.4.1 in its claims or notes. (e) The 2019 Losinski co-teaching review is mentioned only in the notes of `t11-x-09`.
5. **Evidence gaps carried forward from the t11 writer.** No peer-reviewed validation of DBR single-item scales with autistic, ADHD or twice-exceptional students; no source on CBM ceiling effects for high-ability students; no K-8 general education study of teachers' IEP data-collection burden; no co-teaching outcome evidence for these populations. The notes say so; the gaps remain gaps.
6. **Twice-exceptional eligibility guidance.** The OSEP Letter to Delisle and Memo 15-08 (`t09-canon-028`, `t09-v-01`) were read only from a mirror; the 2026-12-04 rescission notice does not list them but live status is unconfirmed. The IDEA and Twice-Exceptional notes both say so. Needs a primary-source check.
7. **Judgment call on Role Boundaries wording.** A word-level check finds "legal advice" absent from the Role Boundaries section of 35 notes, "medication" from 11 and "diagnos" from 5. I read the sections: where the topic is not legal or medical (for example Monotropism) leaving the line out matches the brief's "no filler" rule, and several notes cover the boundary in other words. I added a line only where a hard safety rule (restraint, identification) was truly absent (fix 4). If you want the standard four-line boundary block on every note, that is a mechanical change I did not make.
8. **Law-note confidence convention** (w10-2) is still an orchestrator decision; the notes are consistent with the convention the t10 writer used.

QA DONE: 16 eval cases, 16/16 passing; 78/78 notes pass QA
