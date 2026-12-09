# Dossier: Newmark School and its founders (team t14, agent sped-newmark)

Date: 2026-12-08. Ledger fragment: `checker-fragment.json` (17 entries, ids `t14-x-01` to `t14-x-17`). A fresh-context verifier re-checked every entry on 2026-12-08 (17 kept, 9 corrected in place, none dropped; see `verification-report.md`), so all entries now read `"verified": true`.

## Bottom line

- The school is real and identifiable: **Newmark K-8 School and Newmark High School (The Newmark School Inc, "Newmark Education"), Scotch Plains, NJ**, founded 2001 by **Dr. Regina M. Peter and Cynthia Allman**. Official records confirm it exists as a 501(c)(3) and is on NJ's approved private school list (t14-x-16, t14-x-17).
- **I did not find a published paper, chapter, book, or conference paper by either founder on a framework for educating neurodiverse students.** The only scholarly item found is a **1998 Seton Hall dissertation by Regina Marie Peter** on emotionally disturbed students' perceptions of teacher effectiveness (t14-x-15); that its author is the Newmark co-founder is probable from name and institution but not stated by any source (see the verification report). It is not about a framework and predates the school. I found nothing authored by Ms. Allman.
- **No named framework exists in anything I opened.** The school's own wording is "a unique teaching model which incorporates a proven method of behavior modification that focuses on structure and relationship connections" (t14-x-01). No source defines components, fidelity, or outcomes for it.
- **No peer-reviewed outcome study tests the Newmark model.** Two peer-reviewed studies were run at or with Newmark by Kessler Foundation/Rutgers researchers (a mindfulness program, t14-x-13; a virtual-reality job-interview tool, t14-x-14). Each tests a third-party add-on, not the school's teaching model, and neither lists a founder as an author. (Both were run by Kessler Foundation, Children's Specialized Hospital, and Rutgers researchers; the VR study also has a University of Michigan co-author.)
- Tag for the whole "framework": **practitioner** (school self-description, no controlled evidence). Nothing here supports `evidence-based`.
- The owner's premise ("founder who has published papers on her unique framework") is **not supported by what I could find**. If the owner has a title, year, or venue, that would settle it; I could be missing a paper that is not indexed in ERIC, Crossref, OpenAlex, PubMed, or Google Scholar.

## What I searched, and what came back

| Where | Query | Result |
|---|---|---|
| WebSearch (several, standard + extended) | Newmark School founder framework neurodiverse; Regina Peter / Cynthia Allman with paper, presentation, "Newmark Model/Method/Framework" | School site, NextMark, Patch, ASN article, aggregator profiles; no paper by a founder |
| ERIC API | author "Peter, Regina"; "Peter, Regina M."; "Allman, Cynthia" | 0 hits each |
| Crossref, OpenAlex | author + Newmark/Scotch Plains topic queries; affiliation string "Newmark School" | No founder-authored work; OpenAlex "Regina Peter" profiles belong to other people (Tanzania/Belgium) |
| PubMed | `Peter RM[Author] AND Newmark`; `Allman C[Author]` with autism/special ed terms; `Newmark[Affiliation] AND Scotch Plains[Affiliation]` | 0 hits (the broad `Newmark School[Affiliation]` query returns unrelated records) |
| Google Scholar | "Regina Peter" Newmark School autism; "Newmark School" "Scotch Plains"; "Cynthia Allman" Newmark; "Regina M. Peter" OR "Peter, Regina M." "Seton Hall"; the dissertation title | Only relevant hits: the 2021 VR-JIT study that thanks Newmark High School (t14-x-14) and the 1998 dissertation (t14-x-15); nothing for Allman |
| ProQuest record (opened twice; the verifier re-opened it in a regular browser session) | Peter, Regina Marie, Seton Hall, 1998 | Title, author, university and college, year, record number; no abstract in the preview (t14-x-15) |
| Semantic Scholar API | author and topic search | Rate-limited (HTTP 429), no result |
| Seton Hall repository search | Peter Regina Newmark | Blocked by a Cloudflare challenge (HTTP 403); I did not work around it |
| Microsoft customer story about Newmark (found via search) | opened it | Page returns 404; not used |

**Which "Newmark"?** Other hits are unrelated: the Craig Newmark Graduate School of Journalism (CUNY), the translation scholar Peter Newmark, and geotechnical "Newmark-type" methods papers. Robert "Bob" Newman founded a different school (Syracuse Institute of Enabling Education) and is a name mix-up risk, not a match. The only "Newmark School" that pairs a school, founders, and autism/ADHD/learning-difference students is Newmark in Scotch Plains. I chose it on that basis; no other candidate survived.

**Access notes.** newmarkeducation.com returns HTTP 403 to plain curl, so I read it with the Firecrawl scraping tool (default settings, no user-agent changes) and re-verified every quote in a regular Chrome browser. The scraping tool fell back to its own proxy on the first read of the Patch article; later plain curl returned 200 and the quotes matched. ProQuest redirected scripted access to an institutional-proxy page on a second visit; the verifier opened the same record in a regular browser session and it loaded, so t14-x-15 is now double-checked (the preview shows no abstract).

## Q1. What is Newmark School?

- **Location and structure:** two state-approved private not-for-profit schools on one campus at 1000 Cellar Avenue, Scotch Plains, NJ: Newmark K-8 and Newmark High School (t14-x-01, t14-x-11). K-8 opened in 2001 in Plainfield with 32 students; the high school opened in 2003; the campus opened in 2013 (t14-x-01).
- **Founders:** "Newmark founders Dr. Regina M. Peter and Ms. Cynthia Allman met while working at a school in Northern New Jersey" in 1997 and opened the school after two years of planning (t14-x-01). Both are co-executive directors. Dr. Peter is listed with B.S. (College of New Jersey), M.A. (New Jersey City University), Ed.D. (Seton Hall); Ms. Allman with B.A. (Seton Hall) (t14-x-07).
- **Who it serves:** "ages 5-21 who are strong academically, but live with autism spectrum disorders, mood disorders, anxiety disorders, attention issues and other developmental disabilities" (t14-x-02). Placement is only through the student's district: "All Newmark students are placed directly through their local school districts" (t14-x-02), and the K-8 program follows the district-written IEP under N.J.A.C. 6A:14 (t14-x-05). Classes have 10-12 students, a certified teacher, and an instructional paraprofessional (t14-x-02). The school reports about 175-180 students from over 65 districts (t14-x-01, t14-x-07).
- **What the school says about its approach:** a "highly structured" environment where "learning becomes their responsibility" (t14-x-03), student-centered classrooms with technology (t14-x-04, t14-x-05), a school-wide behavior modification program with a point-based feedback system (t14-x-06), counseling and a social-thinking curriculum (t14-x-06), mindfulness (t14-x-12), and heavy investment in training staff on how mental health conditions "manifest in the classroom" (t14-x-10).
- **Official records:** ProPublica Nonprofit Explorer shows The Newmark School Inc (EIN 22-3785561) as a 501(c)(3) with tax exemption issued July 2001 (t14-x-16). NJDOE's 2026-27 approved private school tuition table lists "Newmark School, Inc., The" (code 8282) and "Newmark High School, Inc., The" (code 8378) in Union County (t14-x-17). I did not find a separate "state approval list" page; the PDF is a tuition-rate table (2026-27 tentative per diem rate, 2024-25 enrolled days, 2026-27 projected school-year amount) that lists approved private schools by county and school code.

## Q2. Who is the founder, and what has the founder published?

- **Two founders, so "the founder" is ambiguous.** Dr. Regina M. Peter (leadership, curriculum, supervision of about 75 educators) and Cynthia Allman (admissions, fundraising, teacher training; NextMark Foundation President) (t14-x-07, t14-x-08). The owner's "her" fits either.
- **Dr. Peter, scholarly output:** one probable item, a 1998 Seton Hall dissertation by Regina Marie Peter (the record states no degree level, and no source states that its author is the co-founder), *An analysis of emotionally disturbed students' perceptions of teacher effectiveness and implications for administrative evaluation* (ProQuest 9839554) (t14-x-15). Google Scholar's snippet places it in The Windsor Schools, described as NJ state-approved private schools. It is about how students rate teachers, not about a framework, and I could not read the abstract or full text. The identity match (Regina Marie Peter, Seton Hall, 1998 vs. Regina M. Peter, Ed.D. Seton Hall) is inferred from name and institution; no page states it outright. The verifier found three more circumstantial points and no direct statement: Dr. Peter's NextMark bio says she served in "state-approved schools for children with learning disabilities and behavioral disorders for over 20 years" (t14-x-09), the dissertation studied New Jersey state-approved private schools (per a Google Scholar snippet), and the school history says the founders met in 1997 at a school in Northern New Jersey, a year before the dissertation date (t14-x-01). Treat the match as probable, not confirmed. The ProQuest preview does not state the degree, so "Ed.D." rests on the Our Team page alone.
- **Dr. Peter, public statements:** quoted in a 2013 Patch article on teacher training (t14-x-11) and in a 2020 Rutgers release on mindfulness (t14-x-12). She is thanked in the 2021 VR-JIT paper's acknowledgements (t14-x-14). These are not publications by her.
- **Ms. Allman:** no paper, article, or presentation found. Her work is recorded teacher-training videos for NextMark's paid online course (t14-x-09).
- **Closest written statement of the model:** a 2013 Autism Spectrum News article by **Cathleen M. George, LCSW**, then Clinical Director at Newmark, not a founder (t14-x-10). It is a trade-magazine opinion piece, not peer reviewed.
- **Not found:** any journal article, book, book chapter, or conference paper by either founder on a framework. An aggregator profile claims Dr. Peter researches "student perspectives of teacher effectiveness and mindfulness in schools"; the first matches the dissertation, the second I could not confirm in any source I opened.

## Q3. What is the framework?

There is no named framework with defined components. The school describes a **model**; the closest-to-founder wording is on the school's own pages (verbatim short quotes with location are in the ledger entries). Below, "evidence level" refers to evidence about **Newmark's version of the component**, not about the general idea.

### Framework at a glance

| Component | What it means (school's wording or clearly labeled paraphrase) | Classroom practice described | Evidence level | Ledger id |
|---|---|---|---|---|
| Highly structured environment | "a highly structured atmosphere" where students are placed in an organized, nurturing setting (founding premise) | Not specified beyond the phrase; class size 10-12 with teacher plus paraprofessional | practitioner, no outcome data | t14-x-01, t14-x-03, t14-x-04, t14-x-02 |
| Student responsibility / active role | "learning becomes their responsibility"; students "take an active role in their own learning" | Paraphrase: self-assessment (academic and emotional), goal setting, action plans, using resource materials | practitioner | t14-x-03, t14-x-04, t14-x-05 |
| School-wide behavior modification with point-based feedback | "proven method of behavior modification"; "point-based feedback system and behavior management protocols" | Paraphrase: points system used across school and in counseling; the page does not give target behaviors, point values, backup reinforcers, schedules, or fading | practitioner; "proven" is uncited | t14-x-01, t14-x-06 |
| Relationship connections | "structure and relationship connections" | No practice described | practitioner (assertion only) | t14-x-01 |
| Social skills and counseling | Paraphrase: formal counseling curriculum, weekly sessions, "think socially and perspective taking," adventure-based team building | Weekly counseling on coping, social skills, conflict resolution; common language for desired behaviors | practitioner; not tied to a named curriculum | t14-x-06 |
| Technology-infused differentiated instruction | Paraphrase: individually tailored curriculum with technology | Computers used as a daily learning tool | practitioner | t14-x-03, t14-x-05, t14-x-10 |
| Mindfulness | Paraphrase: mindfulness promoted every morning and before tests and competitions (per Rutgers) | Guided breathing links posted by grade band, labeled for use at home | practitioner (one small pre-post study of a third-party program) | t14-x-12, t14-x-13, t14-x-06 |
| Staff training on mental health in the classroom | "help teachers understand the underlying issues that are driving behavioral acting out" | Training for staff, plus a paid course and seminars for districts | practitioner; reported teacher feedback only | t14-x-10, t14-x-08, t14-x-09 |
| Life skills and transition | Paraphrase: "Life Skills Training as a crucial component"; transition coordinator | Life-skills practice, transition plans; mostly high school | practitioner | t14-x-10, t14-x-07 |
| Executive functioning programs | Paraphrase: OT coordinator develops programs "to promote improvement in executive functioning skills of all students" | Not described | practitioner | t14-x-07 |

### Language the brain should handle with care

The school's materials use "behaviorally-challenged students," "shape student behaviors," and (in the 2013 article) "maladaptive strategies that the student has developed to cope with their deficits" (t14-x-08, t14-x-10). They also describe the school as for "behavioral disorders." Brain notes should report these as the school's own words and should not adopt them. The school's pages say nothing about ABA, so do not label Newmark's program ABA.

## Q4. What is the evidence?

- **Outcome studies of the Newmark model: none found.** I searched ERIC, Crossref, OpenAlex, PubMed, and Google Scholar (table above). The school's pages call its method "proven" and its strategies ones that "clearly work" (t14-x-01, t14-x-09), but cite nothing. The 2013 article says the model includes "extensive data collection" yet reports no data (t14-x-10). Dr. Peter also reports no outcome data in any statement I opened.
- **Studies run at Newmark (add-on interventions, not the model):**
  - **Mindfulness (t14-x-13):** Juliano, Alexander, DeLuca & Genova, *Research in Developmental Disabilities* 101:103641 (2020). Quasi-experimental pre-post, 27 autistic students at a private special-needs school (ages 10-17 per t14-x-12), 8-week Mindful Schools program. Abstract: medium effect sizes for inhibition and interference control, a large effect for selective attention; conclusion "holds promise." Outcomes were task performance, not classroom behavior. I read the abstract only; I could not confirm a comparison group, grade breakdown, or ADHD co-occurrence counts.
  - **VR job-interview training (t14-x-14):** Genova et al., *Research in Autism Spectrum Disorders* 89:101878 (2021). Pilot RCT, 14 autistic adolescents (7 vs 7) aged 16-19 in "a state-approved private high school for children with special needs" in New Jersey, 10 hours of VR-JIT; one blinded-rated interview performance metric improved with medium to large effect sizes, but anxiety and self-efficacy did not improve. The body text never names Newmark; the acknowledgements thank Newmark High School and Drs. Peter and Kraminitz, so the link to Newmark rests on that sentence plus the Methods description. High school only, so outside K-8.
- **Neither study lists a founder as an author, and neither tests the school's structure, point system, or relationship approach.** Both come from Kessler Foundation, Children's Specialized Hospital, and Rutgers researchers (the VR study adds one University of Michigan co-author).
- **Design, sample, ages, outcomes of the model itself:** not applicable, because no study exists.
- **Confidence tag:** `practitioner` for the model and every component as the school describes it. The two studies are tagged `practitioner` as single small studies.

## Q5. How does it relate to what the brain already holds?

All ids below are in `references/source-ledger.json`. "Agreement" means the idea is shared, not that Newmark's version was tested.

**Agreements**

- **Structure and predictability (t06, t07, t08):** Newmark's "highly structured" classroom matches the ledger's positive-environment practices, including predictable routines (t06-canon-106, evidence-based), antecedent strategies that structure the environment (t07-x-30, practitioner), and visual supports and schedules (t08-canon-001 and t08-x-12, evidence-based). Newmark's pages I opened do not mention visual supports or schedules, so I cannot say it uses them.
- **Understanding what drives behavior (t06):** the 2013 article's "understand the underlying issues that are driving behavioral acting out" echoes the lagging-skills view (t06-x-04: lagging skills explained significant variance in challenging behavior in 182 autistic youth aged 6-15 without intellectual disability; t06-canon-101: "Concerning behavior is not the result of poor parenting, faulty learning, or poor motivation"). The echo is partial; see the tension below.
- **Self-assessment and goal setting (t08, t05):** Newmark's skills list parallels self-monitoring (t08-canon-019: 16 single-case studies, 28 autistic participants, Tau-U about 0.83, school-based) and the autonomy/competence side of self-determination theory (t05-canon-109).
- **Group social-skills work (t08):** weekly counseling and social thinking sit near the group social skills meta-analysis (t08-x-04: 19 RCTs, medium overall effect, g = 0.51, but the gain varied by who reported) and PEERS (t08-x-05). Newmark does not name its curriculum, so no direct link.
- **Executive-function programs (t08):** the OT coordinator's executive functioning programs are comparable in aim to Unstuck and On Target (t08-canon-004: school-randomized trial, 67 third-to-fifth graders with autism). I do not know whether Newmark uses it.
- **Mindfulness and regulation (t09):** the ledger has **no mindfulness entry**. The nearest regulation-curriculum entries are on Zones of Regulation (t09-canon-009, t09-canon-010, both contested). Newmark's mindfulness study fills a gap; see the board post to t09. Newmark's pages I opened do not mention Zones.

**Tensions**

- **Points and behavior modification vs. the rewards debate (t05, t04):** a school-wide point system sits inside the overjustification dispute (t05-canon-008 and t05-canon-108, both contested). The token-economy reviews say published descriptions often omit components (t05-canon-418: "token economy components are regularly omitted or described in vague terms"), and Newmark's own page omits all of them. K-5 token economies show large effects (t04-x-07, contested), but that is not evidence about Newmark's system.
- **"Responsibility" through heavy external structure vs. autonomy support (t05):** t05-canon-109 (contested) cites Deci, Koestner & Ryan for the view that expected tangible rewards contingent on task performance reliably undermine intrinsic motivation, and t05-canon-209 reports that predictability and adjustment to external demands shape whether autistic youth's basic needs are met. Newmark pairs both ideas and does not say how it fades the structure.
- **Behavior modification and deficit language vs. neurodiversity-affirming practice (t02):** see t02-x-04 (autistic adults' accounts of ABA), t02-x-02 and t02-x-05 (the ABA debate, both sides), and t02-canon-018 (ASAN: "Separate classrooms don’t help disabled people."). Newmark does not claim ABA; I flag the language and the separate-school model, not the method.
- **Separate private placement vs. inclusion (t10):** Newmark is a district-placed special school, so it sits outside the gen ed inclusion setting the brain targets; see the least restrictive environment regulation at t10-canon-053. It also means the class size (10-12 with two adults) is not reproducible in a gen ed class.
- **Teacher-student relationships (t05):** "relationship connections" is a stated pillar but has no described practice, so it cannot be compared with the relationship evidence the t05 writer holds.

## How it fits the brain

Newmark is best used as a **clearly labeled case example of a specialist-school model**, not as a source of classroom methods. Suggested placements (exact note titles from `concept-titles.txt`; writers decide whether to include):

- **Tiered Behavior Support PBIS and MTSS** (and **Token Economies, Points, and Response Cost for ADHD**): one paragraph noting that a special school describes a school-wide point-based system with no published components or outcomes (t14-x-06, t14-x-01); contrast with PBIS evidence at t06-canon-109.
- **Rewards and Intrinsic Motivation The Overjustification Debate**: Newmark's "learning becomes their responsibility" plus points as an example of the structure-versus-autonomy question (t14-x-03, t14-x-06).
- **Emotional Regulation Curricula and Their Evidence**: the Juliano 2020 mindfulness pre-post study as the only school-based mindfulness-in-autism evidence in the brain so far (t14-x-13), tagged practitioner, with its limits.
- **Neurodiversity-Affirming Practice and the ABA Debate**: the school's deficit and behavior-shaping language and separate-school model as a contrast with affirming practice (t14-x-08, t14-x-10).
- **Least Restrictive Environment and Inclusion**: Newmark as an example of a district-placed approved private school and the IEP/placement path (t14-x-02, t14-x-05, t14-x-17).
- **Kids Do Well If They Can Lagging Skills and Collaborative Problem Solving**: the shared "underlying issues" language, with the behavior-modification contrast (t14-x-10).
- **Self-Monitoring and Self-Management**: Newmark's self-assessment and goal-setting skills list (t14-x-04).
- **Teacher-Student Relationships as the Foundation**: only to note that "relationship connections" is asserted with no practice detail (t14-x-01).
- **Evidence-Based Practices for Autistic Students**: a short caution that a school can call its method "proven" without citation (t14-x-01, t14-x-09).

Do not create a note titled for Newmark or its "framework"; there is no framework to describe, and the brain's rule is that domain claims need dated, trustworthy sources.

## Classroom moves a gen ed teacher could use (from the Newmark material)

Newmark's own pages give few concrete, testable moves. These are the ones the sources support, with the tag that applies:

- Keep classroom structure predictable, with routines and explicit expectations; the Newmark pages assert this, and the ledger backs it separately (t06-canon-106, t08-canon-001). [evidence-based for the general practice; Newmark's version is practitioner]
- Teach students to assess their own work and set goals, then check in on the goal (t14-x-04; t08-canon-019 for autistic students). [evidence-based for self-monitoring in autism per t08-canon-019; Newmark's version is practitioner]
- Offer a short breathing or attention practice before a hard task as an option rather than a requirement (synthesis from t14-x-13 and t14-x-12; one small pre-post study, autistic students ages about 10-17 in a special school). [practitioner]
- When a student's behavior looks like defiance or laziness, ask what skill is missing before assigning consequences (t14-x-10 wording; t06-x-04 and t06-canon-101 for the lagging-skills view). [practitioner]

I would not tell a gen ed teacher to copy Newmark's point system: its components are not described, class size is 10-12 with two adults, and the students are in a separate placement.

## Autism vs ADHD vs both

The school pools autism, mood and anxiety disorders, attention issues, and "other developmental disabilities" into one population and reports no breakdown (t14-x-02). The mindfulness study enrolled autistic students; PubMed indexes the paper under ADHD and comorbidity terms, but the abstract gives no counts (t14-x-13). Nothing from Newmark can be assigned to ADHD alone or to co-occurring autism and ADHD.

## Motivation balance

Newmark states student responsibility and a point-based behavior system but gives no detail on faded rewards, choice, natural consequences, or how praise and points are balanced. The 2013 article does say teacher understanding of causes made teachers feel "more empowered and in control," which is a statement about teachers, not students (t14-x-10). Treat the rewards-versus-autonomy question as unaddressed by Newmark's published material.

## What it does not prove

- It does not show that any Newmark practice works, for any population or age.
- It says nothing about high-ability autistic K-8 students in a general education class, because every source concerns a private special school with 10-12 students per class.
- The two studies run at Newmark test mindfulness and a VR tool; they cannot be read as evidence for Newmark's teaching model.
- State approval and a nonprofit filing show the school operates; they do not evaluate its methods.

## Answers to the owner's six questions (only where the Newmark material touches them)

1. **Methods high-ability autistic students respond to:** no evidence from Newmark. It reports serving students who are "strong academically" but defines nothing and reports no response data (t14-x-02).
4. **Incentives vs. intrinsic motivation:** Newmark describes a point system plus student responsibility with no fading plan or outcome data (t14-x-03, t14-x-06); see the tensions above.
5. **Changing across ages:** Newmark runs separate K-8 and high school programs; the only age-specific content is transition and job-interview work in high school (t14-x-07, t14-x-14).
6. **IEP duties and data:** the school follows a district-written IEP (t14-x-05); it says it collects "extensive data" but shows no measures (t14-x-10).
Questions 2 and 3 are not touched by any source I opened.

## Open items for the orchestrator

- Ask the owner for the title, year, or venue of the paper they have in mind; a different school or author may be the real target.
- t14-x-15 (dissertation) is now double-checked, but the preview shows no abstract; a human with library access could read the abstract and settle both the design and whether the author is the Newmark co-founder.
- The full text of Juliano 2020 (t14-x-13) is paywalled (ScienceDirect shows a CAPTCHA to the browser); a second reader could confirm whether it had a comparison group.
- `NEWMARK DONE` counts: framework papers by the founders = 0 (one dissertation exists, not on a framework); outcome studies of the framework = 0 (two add-on studies run at the school).

## Verification log (self-check before finishing)

- Re-opened every URL after drafting. Eight school-site pages (t14-x-01 to -08): every quoted string matched in a regular Chrome browser (curl gets 403; I did not change user agents). NextMark, ASN, Patch, Rutgers, ProPublica, and the NJDOE PDF: every quote matched by curl. t14-x-13: quotes matched the PubMed abstract text; the DOI resolves to the publisher page (paywalled). t14-x-14: quotes matched the PubMed Central full text. t14-x-15: not re-confirmable by script (ProQuest redirect), flagged in the ledger notes at the time; the verifier later re-confirmed it in a regular browser session.
- `python3 -m json.tool` passes on the fragment; all 17 entries have 2 to 5 claims.

## Verifier addendum (fresh-context check, 2026-12-08)

Full per-entry results are in `verification-report.md`. Summary of what changed in this dossier:

- All 17 entries kept (8 verified as written, 9 corrected in place), none dropped, no new entries. No board post was addressed to t14.
- Corrections that touch statements above: the VR-JIT study's participants were aged 16-19 and the body text never names Newmark; the two studies' authors include Children's Specialized Hospital and (for the VR study) a University of Michigan co-author; the mindfulness breathing links on the counseling page are labeled for use at home; the NJDOE table's columns are a 2026-27 tentative per diem rate, 2024-25 enrolled days, and a 2026-27 projected school-year amount; the dissertation record was re-opened and the identity match is circumstantial only.
- Independent re-search for any paper, chapter, book, or conference paper by either founder on a framework for educating neurodiverse students found nothing (queries listed in the report). The only founder-linked scholarly item remains the 1998 dissertation.
