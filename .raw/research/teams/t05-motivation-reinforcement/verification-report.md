# t05 Verification Report (Motivation, Reinforcement, and Autonomy)

Verifier: fresh-context t05 verifier, 2026-12-08. Files checked: `scout-fragment.json` (24 entries) and `checker-fragment.json` (12 entries). Both files were rewritten in place, validated with `python3 -m json.tool`, and every entry now has `"verified": true`.

## Totals

- VERIFIED (no change needed): 3
- FIXED (corrected in place): 33
- DROPPED (entry removed): 0
- NEW (added from board posts): 0
- Claims removed inside kept entries: 2 (both in t05-canon-108, secondhand statements about another source)
- Confidence tag changed: 1 (t05-canon-318, evidence-based to practitioner)
- Canon targets still covered: 8, 9, 10, 18, 27, 31, 69 (all seven)

Most FIXED verdicts are format corrections: the brief requires verbatim text in double quotes, and the fragments used single quotes. I checked 92 double-quoted passages programmatically against the source texts I downloaded; every genuine quotation matched (three apparent misses were my quote-pairing regex tripping on short quoted words such as "mixed" and "extrinsic"). The substantive fixes are listed under "Substantive corrections" below.

## What was opened and how

Full text was read where an accessible copy exists (Deci et al. 1999 via a University of Washington Ovid printout, Deci et al. 2001 OCR scan, Ryan & Deci 2000, Cameron & Pierce 1996, Simonsen et al. 2008 accepted manuscript, Royer et al. 2019, Gunn & Delafield-Butt 2016 accepted manuscript, Koegel et al. 2010 on PMC, Regnier et al. 2022 on PMC, the Kohn pages, the PRT excerpt, the Stanford page, the Guilford page). Everything else was verified at abstract level through Crossref (publisher-deposited abstracts), Europe PMC/PubMed, ERIC, or OpenAlex, and the table says which. Blocked or gated sources were not worked around: the Sage page for Cameron & Pierce 1994 (HTTP 403), Project MUSE for Caldarella 2019 (bot-verification page), a hosted copy of Caldarella 2020 (403), and the PMC PDF for McGinnis et al. 1999 (download gate). Bibliographic data (title, authors, year, venue, volume, pages, DOI) matched Crossref for the 31 DOI-bearing entries, with two exceptions noted below (title punctuation for t05-canon-209; the issue number for Simonsen et al. 2008). For the 5 non-DOI entries (Guilford, two Kohn pages, Brookes excerpt, Stanford page) the pages themselves were opened.

## Requested checks

**Cameron & Pierce 1994 (t05-canon-108).** Opened at abstract level only: Crossref's publisher-deposited abstract and ERIC EJ495731 agree. The old claims were secondhand and two described what Deci et al. said, so I dropped those and rewrote the entry from the 1994 abstract: 96 between-groups experiments; overall, reward does not decrease intrinsic motivation; verbal praise increases it; "the only negative effect appears when expected tangible rewards are given to individuals simply for doing a task", a minimal effect on time spent on task after reward removal; five within-subject studies found no harm. The entry says abstract-only in its notes. The Deci et al. criticism of 1994 (collapsing interesting and dull tasks) is documented first-hand in t05-canon-008 and t05-x-02.

**Overjustification boundary conditions.** The scout's claims were accurate but claim 1 of t05-canon-008 omitted the main boundary. In the full text of Deci et al. 1999, the primary meta-analyses excluded tasks defined as uninteresting ("We excluded the uninteresting tasks from the primary meta-analyses"), so the headline undermining effects (d = -0.40, -0.36, -0.28) are for expected tangible rewards on already-interesting tasks, measured as free-choice time after the reward ended. Unexpected tangible rewards (9 studies, d = 0.01) and task-noncontingent rewards (7 studies, d = -0.14, ns) did not undermine; tangible rewards on uninteresting tasks showed d = 0.18 (ns) versus d = -0.68 on interesting tasks. Claim 1 now states this. Cameron, Banko & Pierce (x-01) and Deci et al.'s reply (x-02) both name task interest, expectedness and tangibility as the moderators; they still disagree on whether performance-contingent rewards are safe (x-01 says they are, Deci et al. found d = -0.28 and larger undermining when students got less than the maximum). None of the overjustification entries tests autistic students without intellectual disability or ADHD in a classroom; Levy 2017 (intellectual and developmental disabilities, behavior-analytic data sets) and Carlson & Tamm 2000 (22 children with ADHD, lab) are the nearest, and both entries say so.

**Ryan & Deci 2017 (t05-canon-009).** Rests on the Guilford publisher page. All three claims are paraphrases of that description (six mini-theories, needs for competence, relatedness and autonomy, chapters on education, health care, psychotherapy, sport and the workplace); ISBNs and 756 pages confirmed; no claim exceeds the page. VERIFIED. Classroom-relevant SDT content rests on Ryan & Deci 2000 (t05-canon-109), whose quotes I confirmed verbatim and now carry page numbers (pp. 68, 70, 71).

**Kohn (t05-canon-010 and -110).** Both stay `contested`. Claims in -010 are limited to quotations from Kohn's author page and were confirmed verbatim. I removed from the notes three statements the page does not support (that the book draws on Deci and Lepper by name, that retailer listings call the 2018 edition a 25th-anniversary edition, and a "main popular source" characterization now flagged as my reading). The 2018 edition's anniversary status is confirmed instead by Kohn's own essay (-110). The essay's paraphrases and quotes (including his hedges: "to the best of my knowledge", "mixed", "contrived, one-shot lab studies") were confirmed against the full text on his site; the studies he cites were not checked, as the entry already says. His claim that unexpected rewards are no fix conflicts with Deci et al. 1999, as the entry notes.

**The 9:1 praise ratio (t05-canon-218).** Abstract verbatim: "A PRR of approximately 9:1 was needed for students at risk for EBD to approximate the engagement levels of their typically developing peers." The claim now says the group is defined only as students at risk for EBD and that the abstract reports nothing about autism or ADHD. The old notes said the at-risk students were "screened by behavior risk" in "general elementary classrooms"; the abstract supports neither, and the full text is behind a bot-verification page, so I removed both and recorded that the grade band, setting, selection method and design are unknown to me. Claim 3 now matches the abstract's wording ("students with EBD may need higher ratios"). The companion 2020 study (t05-canon-118: 19 elementary schools, 151 classrooms) found no threshold and a linear relationship; both entries are association evidence and the 3:1, 4:1 and 5:1 figures remain rules of thumb.

## Substantive corrections (beyond quote format)

- t05-canon-008: claim 1 states the interesting-task, expected-reward and free-choice-measure boundaries; claim 3 adds that d = -0.88 is after dropping one outlier (d = -0.80 with it); claim 4 adds the 4-study controlling-versus-informational result (d = -0.78); notes name the unofficial full-text copy used.
- t05-canon-108: rewritten from the abstract; two secondhand claims removed.
- t05-canon-218: 9:1 population wording and unverified notes (above).
- t05-canon-318: confidence lowered to practitioner. The authors conclude only that behavior-specific praise "can be categorized as a potentially EBP" from six studies and write that "More studies are needed with high methodological rigor"; tagging that evidence-based overstated it. Notes also corrected: the table's abbreviations suggest some participants were described as receiving special education, so it is not a purely general-education sample.
- t05-canon-227: "engage reward circuitry strongly" softened; d = 0.42 has a wide interval (95% CI 0.07 to 0.78).
- t05-canon-131: setting corrected (children's homes plus an after-school daycare for one child; two of the three included children had aides; one child split time with a special education class).
- t05-canon-231: the page does give one unreferenced citation ("Simpson, 2005"); claim 3 now says so instead of "no citations".
- t05-canon-308: notes add that the data sets come from reinforcer-assessment studies (1994-2014) and that arbitrary responses may have lowered initial levels, so it is not a test of interest in a school task.
- t05-x-02: the "very important" gloss is tied to the authors' own wording; added the authors' own inclusion statement that intrinsic motivation "is pertinent to tasks that people experience as interesting".
- t05-x-05: confidence interval, participant count and years now taken from the abstract.
- t05-x-08: claim 2 states the abstract's nuance: tested together, neither diagnostic group nor reward sensitivity explained unique variance once the other was in the model.
- t05-canon-209: title punctuation corrected to Crossref.
- t05-canon-210: companion Kohn review now has confirmed authorship and DOI (Reitman, 10.1007/bf03392789); its text was not read.
- t05-canon-010, -110: notes (above).

## Entry table

| id | verdict | verification level | reason |
|---|---|---|---|
| t05-canon-008 | FIXED | full text (UW Ovid printout) | substantive: claim 1 now states the interesting-task and expected-reward boundary (primary analyses excluded uninteresting tasks); numbers/quotes confirmed in full text; quotes to double quotes; notes rewritten |
| t05-canon-108 | FIXED | abstract only (Crossref + ERIC) | substantive: opened at abstract level via Crossref-deposited abstract and ERIC EJ495731; two secondhand claims about Deci et al. dropped (documented first-hand in canon-008/x-02); claims rewritten from the 1994 abstract |
| t05-canon-208 | FIXED | full text (JSTOR copy) | format: abstract quote to double quotes with location; text, Mynatt passage (p. 48) and Kohn 1993 passage (pp. 40-41) confirmed in full text |
| t05-canon-308 | FIXED | abstract + PMC limitations paragraph | quotes to double quotes; notes add the data-source limitation (reinforcer-assessment data sets, arbitrary responses) from the PMC full text; population boundary kept |
| t05-canon-009 | VERIFIED | publisher page | all three claims stay within the Guilford page description; ISBNs (9781462528769, 9781462538966, 9781462528776) and 756 pages confirmed |
| t05-canon-109 | FIXED | full text | format: quotes to double quotes; page numbers added (pp. 68, 70, 71) after checking every quote verbatim in the full text |
| t05-canon-209 | FIXED | abstract (Crossref) | title punctuation corrected to Crossref; claims confirmed against the Crossref-deposited abstract (N = 26, ages 7-18, k = 165/124/76) |
| t05-canon-010 | FIXED | author page | quotes to double quotes; notes trimmed to what the author page supports (removed unattributed Deci/Lepper and retailer-listing statements); stays contested |
| t05-canon-110 | FIXED | full essay on author site | quotes to double quotes; full essay re-read and every paraphrase/quote matches (NYT 28 Oct 2018 origin, 25th-anniversary edition, attendance studies, hedges) |
| t05-canon-210 | FIXED | abstract (Europe PMC) | quotes to double quotes; companion Kohn review now has confirmed authorship and DOI (Reitman, 10.1007/bf03392789); abstract matches |
| t05-canon-018 | FIXED | full text (accepted manuscript) | quotes to double quotes with manuscript page locations (pp. 12-14, 20) confirmed in the accepted manuscript; ERIC EJ798223 confirms bibliographic data |
| t05-canon-118 | FIXED | abstract only | quotes to double quotes; abstract confirmed (19 schools, 151 classrooms, no threshold, positive linear relationship); gloss on 3:1/4:1 narrowed to what the study found |
| t05-canon-218 | FIXED | abstract only | substantive: 9:1 claim kept but its population is now stated as students at risk for EBD only (abstract defines nothing more); unverified "screened"/"elementary classrooms" statements removed; abstract quote verbatim |
| t05-canon-318 | FIXED | full text | substantive: confidence lowered from evidence-based to practitioner because the authors themselves conclude only "potentially" evidence-based from 6 studies; quotes to double quotes; population note corrected |
| t05-canon-418 | FIXED | abstract (Europe PMC) | format: quotes to double quotes; abstract (six components, 19%, 18 of 96) matches |
| t05-canon-027 | FIXED | full text (accepted manuscript) | format: quotes to double quotes; all quotes and page locations (pp. 2, 29, 30) confirmed in the Strathprints accepted manuscript |
| t05-canon-127 | FIXED | abstract (Crossref + ERIC) | format: quote to double quotes; abstract (10 children, 36 staff, 10 parents, 10 autistic adults, five English primary schools) confirmed via Crossref and ERIC EJ1280940 |
| t05-canon-227 | FIXED | abstract (Europe PMC) | substantive: "engage reward circuitry strongly" softened (d = 0.42, CI 0.07 to 0.78 is wide); quote to double quotes; counts and conclusion confirmed in abstract |
| t05-canon-031 | FIXED | publisher excerpt (front matter + introduction) | format: quotes to double quotes; Introduction p. 1 quote, "motivation to engage in social communication" passage and chapter 2 title (p. 39) confirmed in the Brookes excerpt |
| t05-canon-131 | FIXED | full text (PMC) | quotes to double quotes; setting corrected (children's homes plus an after-school daycare for one child; two included children had aides); ages, N = 4, design, quotes confirmed in PMC full text |
| t05-canon-231 | FIXED | program page | claim 3 corrected: the page gives one unreferenced citation ("Simpson, 2005"), not none; motivational components, normalization-goal quote and age ranges confirmed |
| t05-canon-069 | FIXED | abstract (Crossref) | format: quotes to double quotes; all four abstract quotes verbatim in the Crossref-deposited abstract |
| t05-canon-169 | FIXED | abstract (Crossref) | format: quotes to double quotes; abstract quotes and k/N counts confirmed in the Crossref-deposited abstract |
| t05-canon-269 | VERIFIED | abstract (Europe PMC) | both paraphrase claims match the abstract (second- and third-grade included students with autism; more positive teacher-perceived relationship goes with fewer behavior problems and more inclusion) |
| t05-x-01 | FIXED | abstract (Europe PMC) | format: abstract quotes to double quotes; all four verbatim in the Europe PMC abstract |
| t05-x-02 | FIXED | full text (OCR scan) | quotes to double quotes; "very important" gloss tied to the authors' own wording; verbal-reward numbers, 5-study informational/controlling analysis and conclusion quote confirmed in the SDT-site PDF |
| t05-x-03 | FIXED | abstract (Europe PMC) | format: abstract quote to double quotes; 41 studies and all moderators (instructionally irrelevant, 2-4 choices, no rewards after choice, children) confirmed in the Europe PMC abstract |
| t05-x-04 | FIXED | abstract (Europe PMC) | format: abstract quote to double quotes; two-part WWC single-case review and the "does not provide sufficient evidence" sentence confirmed in the Europe PMC abstract |
| t05-x-05 | FIXED | abstract only | format: quote to double quotes; abstract now read in full (28 studies 1980-2014, 90 participants, ES 0.82, 95% CI 0.77-0.88, 0.85 for strong quality); notes updated |
| t05-x-06 | FIXED | abstract + PMC full text | format: abstract quotes to double quotes; abstract and PMC full-text details (37 of 697 articles, only two true fading studies, only three post-2000, thinning follow-up median 3 weeks) confirmed |
| t05-x-07 | FIXED | abstract (Europe PMC) | format: abstract quotes to double quotes; 22 ADHD + 22 controls, reward vs response cost vs no contingency, no undermining on post-contingency motivation measures confirmed in the Europe PMC abstract |
| t05-x-08 | FIXED | abstract (Europe PMC) | substantive: claim 2 now states the abstract's nuance (when evaluated together, neither diagnostic group nor reward sensitivity added unique variance beyond the other); quote to double quotes; N and ages confirmed |
| t05-x-09 | FIXED | abstract (Crossref) | format: abstract quote to double quotes; quote and the four behaviors confirmed in the Crossref abstract (BBS 42:e82) |
| t05-x-10 | FIXED | abstract only | format: abstract quotes to double quotes; 797 children grades 3-8, linear decline, correlations and near-orthogonality confirmed in the OpenAlex abstract; note wording corrected |
| t05-x-11 | FIXED | abstract (Crossref) | format: abstract quote to double quotes; 107 studies, 912 effect sizes, delta -.108, construct pattern and Europe/N. America/Asia comparison confirmed in the Crossref abstract |
| t05-x-12 | VERIFIED | abstract only | all three paraphrase claims match the abstract (51 interventions, 38 RCTs; malleable and beneficial; seven behaviors, two purposes); abstract-only support already stated in notes |

## Board posts addressed to t05

I read every file in `.raw/research/board/`. All posts addressed to t05 point to sources that another team already ledgered, so I added no `t05-v-NN` entries (duplicating URLs across teams would add nothing). I did open and check these, and the post claims hold:

- t06, WWC practice guide NCEE 2008-012 (ledgered as t06-canon-019): confirmed in the PDF. Printed p. 30 names the intrinsic-motivation controversy (Deci 1971; Deci et al. 1999; Kohn 1993) and cites two meta-analyses (Akin-Little et al. 2004; Cameron et al. 2001) for "little or no detrimental effect"; p. 33 lists the reward guidelines and says to "gradually begin to reduce and then eliminate rewards"; p. 35 (Roadblock 3.2) says rewards "that are expected, tangible, and not related to performance can erode students' engagement" while reinforcement "tied to student competence" need not undermine intrinsic motivation; the guide rates Recommendation 3 "Strong". Note for dossier writers: the guide's wording sits closer to the Cameron reading than to Deci et al.'s coding (Deci found completion- and performance-contingent rewards undermined interesting-task motivation), so cite it as a panel judgment on a contested point.
- t06, Center on PBIS "Ditch the Clip" (t06-canon-107): confirmed (February 2020, McIntosh, Sugai & Simonsen): clip charts are not a PBIS practice, public clip charts are described as "essentially a system for shaming students" that can intensify anxious behavior, and the brief recommends teaching expectations, an interdependent group reward (Student/Teacher Game), "Praise Around" and private instructional correction. I did not check the post's April 2025 PBIS classroom guide "5:1" statement or the CPS/Pollastri claims.
- t03, van der Oord & Tripp 2020 (t03-x-11, Clinical Child and Family Psychology Review 23(4):577-604, DOI 10.1007/s10567-020-00327-z): confirmed. Their table rates "prefer immediate over delayed reward" Very strong and mild response cost Strong/mixed (11/3) with "use cautiously" and "avoid extended use"; poorer performance under partial reinforcement is Limited (3) / Limited/mixed (4/2) with advice to shift gradually from continuous to partial schedules. The paper never mentions intrinsic motivation. It is a selective, non-systematic review, so its strength ratings are the authors' own.
- t03, Luman, Oosterlaan & Sergeant 2005 (t03-canon-008, Clinical Psychology Review 25(2):183-213): abstract confirmed (22 studies, N = 1181; contingencies improved performance and motivation in both groups, somewhat more prominently in AD/HD for performance).
- t03, CHADD educator page (t03-canon-021): confirmed quotes "Can decrease motivation if seen as payment" and "Over-praise may undermine motivation"; its only reference is van der Oord & Tripp, which does not address them. Keep contested.
- t04, Carlson & Tamm 2000: already t05-x-07; post matches the abstract. t04, Kim et al. 2022 (t04-x-07, Behavior Modification 46(6):1460-1487): abstract confirmed (24 K-5 token economy studies, 2000-2019, large effect sizes in general and special education).
- t07 (Heward 2003 = t07-canon-002; Rosenshine; Sutherland et al.; CAST), t08 (AFIRM/NCAEP), t09 (Zones), t10 (OSERS letter), t11 (NCII), t01 (monotropism sources), t02 (BACB 2.14, ASAN, White 2025): not opened by me; they are owned and verified by those teams. t02's and t01's observation that no source tests overjustification in autistic students without intellectual disability matches what I found.

Unverified lead worth a teammate's look: McGinnis, Friman & Carlyon 1999, "The Effect of Token Rewards on 'Intrinsic Motivation' for Doing Math", Journal of Applied Behavior Analysis 32(3):375-379, DOI 10.1901/jaba.1999.32-375 (PMC1284203). It appears in Regnier et al.'s table (two middle school boys) and bears directly on token rewards and intrinsic motivation, but I could not read its abstract or text (PMC PDF gate; no PubMed record), so it was not added.

## Open items for the orchestrator

- Simonsen et al. 2008: Crossref lists issue 1, the scout used issue 3; the page range (351-380) fits a later issue but I could not confirm the issue number from an official page. Left as the scout had it.
- Every entry marked abstract-only, abstract (Crossref/Europe PMC/ERIC) or page-level in the table should be re-read in full text, if a teammate has library access, before any numeric claim from it is quoted in a teacher-facing note.
- Cameron & Pierce 1994 full text and Caldarella 2019/2020 full texts are the highest-value documents to obtain for the central question.
