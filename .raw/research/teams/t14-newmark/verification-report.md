# Verification report: team t14 (Newmark School and its founders)

Verifier: fresh-context agent, 2026-12-08. Scope: `checker-fragment.json` (17 entries, `t14-x-01` to `t14-x-17`) and `dossier.md`. This team has no scout fragment and no canon targets, so no canon index was at risk.

Verdict meanings: **VERIFIED** = every field and claim confirmed as written (I may have appended a sentence on how a blocked source was checked). **FIXED** = at least one claim, title, location, or note was wrong, imprecise, or unsupported and was corrected in place. **DROPPED** = removed. All 17 entries now carry `"verified": true`.

## Results by entry

| id | Verdict | Reason |
|---|---|---|
| t14-x-01 | FIXED | Founders, 1997 meeting, 2001 opening with 32 students in Plainfield, 2003/2009/2013/2020 timeline rows, 175 students from over 65 districts, and all quotes match the live History page; fixed the note that called a CMS "page-published" stamp (2026-12-08) a publication date, and added corroboration from the 25-year timeline page and NextMark bios. |
| t14-x-02 | FIXED | All four FAQ quotes match; removed the unsupported inference that placement "follows the district's IEP process" (the FAQ does not say so; the K-8 page does tie the program to the district IEP). |
| t14-x-03 | FIXED | Three quotes match the Mission page; note said "three sentences" but the statement has an opening fourth sentence. |
| t14-x-04 | FIXED | Quotes match; "Classrooms are student-centered..." is in the first paragraph (second sentence), not a second paragraph. |
| t14-x-05 | VERIFIED | IEP/N.J.A.C. 6A:14 paraphrase and both quotes match the K-8 page. |
| t14-x-06 | FIXED | Quotes match; the grade-band breathing links sit under "Guided Mindful Moment links that you can use at home", so they are home resources, now stated. |
| t14-x-07 | VERIFIED | Degrees, titles, 75-educator quote, Allman quote, OT executive-functioning quote all match; no publications listed on the page; George is LCSW. |
| t14-x-08 | VERIFIED | Quotes, "Living Laboratory", three offerings, and Allman's NextMark President title match the Teacher Training page. |
| t14-x-09 | FIXED | Quotes, five conditions, ten videos (3 hr), and testimonial match; "Teacher Toolbox cheat sheet" is "Toolbox Strategies Cheat Sheet", and the note wrongly said the bios repeat Our Team (they are short first-person statements with no degrees; Peter's says she helped "create and implement successful behavior modification programs in public schools", uncited). |
| t14-x-10 | VERIFIED | All five quotes verbatim, in the stated paragraphs, by Cathleen M. George, LCSW, Clinical Director, dated January 1st, 2013; "reported teacher feedback" framing is accurate. |
| t14-x-11 | VERIFIED | Title, Jessica Remo, Sep 13, 2013, "Director Dr. Regina Peter", both quotes, 60,000 sq ft facility at 1000 Cellar Avenue all match. |
| t14-x-12 | VERIFIED | Rutgers Today release by Patti Verbanas, June 2, 2020: 27 students ages 10-17 "at Newmark", funding by Children's Specialized Hospital and Kessler Foundation, Peter quote and "first to examine" quote all match. |
| t14-x-13 | VERIFIED | Title, four authors, RIDD 101:103641, June 2020 confirmed in Crossref and PubMed (PMID 32315929); abstract quotes verbatim; abstract-only status stated. Publisher page returned a CAPTCHA and was not bypassed; recorded in notes. |
| t14-x-14 | FIXED | Title, nine authors, RASD 89:101878, November 2021, abstract quotes and acknowledgement quote verified in PMC full text; added ages 16-19 and the Methods description of the setting (Newmark is named only in the acknowledgements), corrected "Kessler/Rutgers authors" (one author is at the University of Michigan), and narrowed "performance improved" to the one blinded-rated metric the abstract reports. |
| t14-x-15 | FIXED | ProQuest record re-opened in a browser (title, "Peter, Regina Marie", Seton Hall College of Education and Human Services, 1998, 9839554) and Google Scholar snippet confirmed; removed the unsupported words "doctoral" (the preview states no degree) and "survey-type"; recorded identity evidence (circumstantial only, no source states the link). Now double-checked. |
| t14-x-16 | VERIFIED | EIN 22-3785561, tax exemption July 2001 (API ruling date 2001-07-01), 501(c)(3), NTEE K-12 education category, June 2025 filing, 2012-2025 data all match; Newmark High School Inc confirmed as EIN 04-3735532, ruling date 2003-05-01. |
| t14-x-17 | FIXED | Both school rows (Union County, codes 8282 and 8378) and "Published 12/2025" confirmed; the table's columns are a 2026-27 tentative per diem rate, 2024-25 enrolled days, and a 2026-27 projected school-year amount (the entry called the days "projected"); "Exhibit A" is a file name, not in the PDF text; "derived from the approved-school list" was an assumption. |

## Totals

| Verdict | Count |
|---|---|
| VERIFIED | 8 |
| FIXED | 9 |
| DROPPED | 0 |
| NEW (t14-v-NN) | 0 |
| Entries now in fragment | 17 |

`python3 -m json.tool` passes on `checker-fragment.json`. Each entry has 2-5 claims, a valid `source_type` and `confidence`, `evergreen` or `refresh_due`, and no `canon_index`. Every double-quoted claim string was matched against its source, either in a regular Chrome session (school pages, NextMark) or by script (ASN, Patch, Rutgers, PubMed, PMC, NJDOE PDF, ProPublica).

## Points you asked me to check

**Founders and founding year (official pages).** The History page, the 25-year timeline page, and the Our Team page name Dr. Regina M. Peter and Ms. Cynthia Allman as founders and co-executive directors. The History page says they met in 1997, spent two years planning, and opened Newmark K-8 in 2001 with 32 students in a leased Plainfield building; the high school opened in 2003. Independent corroboration of the year: ProPublica shows tax exemption issued July 2001 and Patch (2013) says the school has served students "since 2001". The NextMark course page calls both "Co-Founder".

**1998 Seton Hall dissertation.** The ProQuest record is real: "Peter, Regina Marie", Seton Hall University, College of Education and Human Services, 1998, ProQuest 9839554, with the title as in the ledger. Google Scholar shows it as "RM Peter - 1998", cited by 3, with a snippet saying the study analyzed emotionally disturbed students' perceptions of teacher effectiveness in The Windsor Schools, "New Jersey state-approved private" schools. **Nothing I opened states that this author is the Newmark co-founder.** Circumstantial support: the Our Team page lists an Ed.D. from Seton Hall for Dr. Peter; her NextMark bio claims 20+ years in state-approved schools for children with learning disabilities and behavioral disorders; the founders met in 1997 in Northern New Jersey. I treat the match as probable, not confirmed. The preview shows no abstract and no degree level, so design, sample, and findings remain unknown. The dossier and ledger now say so.

**Study 1: Juliano, Alexander, DeLuca & Genova, *Research in Developmental Disabilities* 101:103641 (June 2020).** Confirmed in Crossref and PubMed. Quasi-experimental pre-post design, eight-week Mindful Schools program, n = 27 students with ASD at "a private, not-for-profit school for children with special needs" (the abstract does not name Newmark; the Rutgers release does and gives ages 10-17). Outcomes were computer or paper tasks: Walk/Don't Walk (prepotent response inhibition), Color-Word Interference (interference control), cancellation test (selective attention). Medium effect sizes for the first two, a large effect for selective attention; conclusion "holds promise". Authors are Kessler Foundation, Children's Specialized Hospital, and Rutgers New Jersey Medical School researchers; no founder. Abstract-only: I could not read the full text (publisher CAPTCHA, not bypassed), so comparison group, grade breakdown, and ADHD counts remain unconfirmed.

**Study 2: Genova et al., *Research in Autism Spectrum Disorders* 89:101878 (November 2021).** Confirmed in Crossref and PubMed Central (PMC12435450, read through NCBI's E-utilities API because the PMC page served a reCAPTCHA to scripted access). Pilot RCT: 14 autistic adolescents (7 intervention, 7 services as usual), aged 16-19, in a "state-approved private high school for children with special needs" in New Jersey, 10 hours of a virtual-reality job-interview tool. A blinded-rated interview metric improved (medium to large effects); anxiety and self-efficacy did not. Nine authors at Kessler Foundation, Rutgers, and the University of Michigan; no founder. The body text never names Newmark; the acknowledgements thank "Newmark High School (especially Dr. Regina Peter and Dr. Brian Kraminitz) for their involvement in this study". Outside the brain's K-8 scope.

**ProPublica EIN record.** The Newmark School Inc, Scotch Plains, NJ, EIN 22-3785561, tax exemption July 2001, 501(c)(3), NTEE B20 (K-12 education), June 2025 filing, Form 990 data 2012-2025. Existence and nonprofit status only.

**NJDOE approved-private-school table.** `ExhibitA_26-27.pdf`, "Published 12/2025", Union County (code 40): "Newmark High School, Inc., The" (8378) and "Newmark School, Inc., The" (8282). It is a tuition-rate sheet for approved private schools, so it shows listing, not quality.

## Independent re-search for founder-authored framework work

Question: is there a published paper, chapter, book, or conference paper by Peter or Allman on a framework for educating neurodiverse students? **Result: none found.**

- **WebSearch (7 queries, standard and extended):** the dissertation title with Peter/Seton Hall/1998; Regina Peter + Newmark + framework + neurodiverse; Cynthia Allman + Newmark/NextMark + framework/chapter/article/conference; Regina Peter + "Windsor School"; Newmark + Peter + Allman + presentation/keynote/workshop/book/chapter/"Newmark model"; NJDOE approved private school directory + Newmark; "Newmark School" formerly/formally "Landmark School". Only school, NextMark, Patch, directory, and aggregator pages came back.
- **ERIC API:** author "Peter, Regina" (0), author "Allman, Cynthia" (0), "Newmark School" OR "Newmark K-8" OR "Newmark Education" (0).
- **Crossref:** author Regina Peter + Newmark/Scotch Plains; author Cynthia Allman + special education/behavior. No founder-authored work (one 1988 *Journal of Special Education* item has an author "Carol Allman", unrelated).
- **OpenAlex:** works search "Newmark School" Scotch Plains (0); author search "Regina Peter" (five profiles, none at Newmark) and "Cynthia Allman" (0).
- **PubMed:** `Newmark[Affiliation] AND Scotch Plains[Affiliation]`; `Peter RM[Author] AND (autism OR ADHD OR special education)`; `Allman C[Author] AND (autism OR ADHD OR special education OR mental health classroom)`; `"Newmark School" AND (autism OR ADHD)`; `Newmark[Affiliation] AND (Scotch Plains OR Plainfield)`. All 0.
- **Google Scholar (browser):** the dissertation title (the dissertation only); "Regina Peter" Newmark + autism/ADHD/emotional (only the 2021 VR paper); "Cynthia Allman" Newmark OR NextMark (no match); "Newmark School" "Scotch Plains" (two hits, including a 2016 design book, *Designing for autism spectrum disorders*, not by a founder and not opened).
- **Not reachable, not bypassed:** LinkedIn (login), theorg.com (bot check), Seton Hall repository (Cloudflare challenge per the original agent). A web-search summary mentioned a Newmark staff member presenting research at an NJ ABA conference; it names neither founder and I did not pursue it.

## Other observations

- **Board.** I read the posts in `.raw/research/board/`. None is addressed to t14 and none mentions Newmark, so no `t14-v-NN` entries were added. The later `sped-w*` posts about merged and stale ledger ids do not touch t14. I confirmed every ledger id the dossier cites from other teams (t02, t04-t10) exists in `references/source-ledger.json`.
- **Minor date tension, not corrected.** The History timeline says the Teacher Training Institute opened in 2009; the January 2013 article (t14-x-10) says Newmark "is creating" one. Neither entry asserts a date for it beyond quoting the sources.
- **Unexplained label, not used.** NJDOE's receiving-school monitoring index lists "The Newmark School (formally The Landmark School)". No source I opened explains it, and nothing in the ledger depends on it (noted in t14-x-17).
- **Confidence and type choices.** I left every `confidence` as `practitioner`: the school pages are self-description, the two studies are single small studies, and the record entries (ProPublica, NJDOE) use it as a schema placeholder, as their notes say. `source_type` assignments follow the brief (school pages and the ASN clinician article `practitioner`, Patch `market`, Rutgers release and ProPublica `supporting`, NJDOE `government`, studies and dissertation `primary`).
- **Left open.** The dissertation's abstract and degree level, whether the Juliano study had a comparison group, and whether the dissertation author is the co-founder all need a person with library access or the owner's confirmation.
