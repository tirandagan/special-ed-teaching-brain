# t06 Verification Report: Behavior Support and Problem-Solving

Verifier: fresh-context t06 verifier. Date: 2026-12-08. Files checked: `scout-fragment.json` (29 entries), `checker-fragment.json` (12 entries), plus `dossier.md` for context and every file in `.raw/research/board/`.

## How entries were checked

- Every DOI was resolved in Crossref (all 21 resolved; the one listed DOI that does not, Pollastri 2013's 10.1097/HRP.0b013e3182961017, returns 404 at both Crossref and doi.org, so that entry correctly uses its PubMed page).
- Abstracts were read from Crossref, PubMed or OpenAlex. Full texts were read where they loaded: PDFs and pages from pbis.org, ies.ed.gov, IRIS, Lives in the Balance, ASAN, Guilford, Cengage, Publishers Weekly, GovInfo, the AAP news release, eCFR (public API), Cornell LII, Europe PMC (PMC copies), and the Uppsala DiVA repository copy of the MDPI article.
- Access limits: ed.gov PDFs returned HTTP 403 to curl and to the standard fetch tool, so the Internet Archive capture URLs are kept for t06-canon-013 and t06-x-06 (quotes and figures confirmed in those captures). gao.gov and mdpi.com returned 403 to curl but loaded in the standard fetch tool, so their live URLs are kept (GAO text checked in Internet Archive PDF captures). AAP publications, Simon & Schuster, Congress.gov and pmc.ncbi.nlm.nih.gov blocked scripted access; I used PubMed, Crossref, Europe PMC and GovInfo instead and did not try to get around the blocks.
- After the edits I ran a script that checks every double-quoted string in every claim against the saved source text: 107 quotes, all found (two apparent misses were a regex artifact on "Plan B" and a two-column PDF line interleave, both confirmed by hand).
- Schema check against the brief (ids, source_type, confidence, claims 2-5, refresh/evergreen rules, retrieved date, canon coverage): no errors. Both files pass `python3 -m json.tool`.
- Good Behavior Game effect sizes confirmed against their sources: Tau-U .82 (95% CI .78 to .87; 21 single-case studies, 1,580 students, 137 phase contrasts; Bowman-Perrott et al. 2016) and Hedges' g 0.09 to 0.32 (7 randomized trials, 4,700 children; Smith et al. 2021).
- Restraint and seclusion entries (t06-canon-013, -121, t06-x-06, -07, -08) report law, guidance and data only, flag that state law varies, and never present restraint or seclusion as a behavior strategy. The one federal bill is described as a bill, not law.

## Verdicts

Verdicts: VERIFIED (unchanged, `verified: true`), FIXED (corrected in place, then `verified: true`), DROPPED (none), NEW (added as t06-v-NN after checking).

### Scout fragment (29)

| id | verdict | reason |
|---|---|---|
| t06-canon-001 | FIXED | Publishers Weekly review opened; claims did not match its wording (turned "consequences" into "punishment", credited the student with identifying problems), rewritten with verbatim quotes; source_type primary to market because the source is a trade-magazine review, not the book. |
| t06-canon-101 | FIXED | Both quotes verbatim; note clarified: the research page also lists non-school autism/ADHD items (Maddox 2018, Tshida 2021, Johnson 2012) and "evidence-based" is the developer's own label. |
| t06-canon-102 | VERIFIED | Crossref and PubMed match (Greene & Winkler, CCFP Rev 22(4), 549-561); abstract quote verbatim. |
| t06-canon-119 | VERIFIED | PubMed abstract quotes verbatim; DOI 404 confirmed so PubMed URL is right. |
| t06-canon-012 | VERIFIED | Crossref metadata and all four abstract quotes verbatim. |
| t06-canon-103 | VERIFIED | Abstract quotes verbatim; AAP news release loads and confirms "first update ... since March 2013" and the school data-collection recommendation. |
| t06-canon-104 | FIXED | Numbers and quote match; "mostly correlational studies" is not in the abstract, note reworded to "associations". |
| t06-canon-105 | FIXED | Numbers match Crossref abstract; note "US and UK evidence base" was unsupported (only the qualitative synthesis is UK), corrected. |
| t06-canon-013 | FIXED | All quotes verbatim at the cited pages of the archived PDF; principle 8 / FBA paraphrase tightened (pp. 12, 17); live ed.gov 403 so archive URL kept; added Federal Register status check (91 FR 79690 does not mention restraint or seclusion). |
| t06-canon-121 | VERIFIED | Three quotes verbatim on the live ASAN page; copyright 2026 footer confirmed. |
| t06-canon-014 | FIXED | Quotes verbatim; confidence lowered evidence-based to practitioner because the claims are planning benchmarks (80/10-15/1-5) with no study on the page; effect evidence is canon-109. |
| t06-canon-106 | FIXED | Quote, tables and pages confirmed; the 5:1 claim now states that the guide also says to raise the ratio for at-risk students (e.g., 9:1) and that it is not a tested cutoff. |
| t06-canon-107 | FIXED | Quotes and pages confirmed; claim 4 stated as fact what the brief says conditionally ("If the majority of students who are clipped are..."), corrected. |
| t06-canon-108 | VERIFIED | OCR figures verbatim on p. 2; four core features and the "special education is Tier 3" myth confirmed. |
| t06-canon-109 | VERIFIED | Crossref abstract: 29 studies (7 RCT, 22 quasi-experimental), quote verbatim. |
| t06-canon-015 | FIXED | Abstract quote verbatim; note's "one teacher" is not in the abstract, removed. |
| t06-canon-110 | VERIFIED | PubMed abstract, design and quote verbatim. |
| t06-canon-111 | VERIFIED | Tau-U .82, CI .78-.87, 21 studies, 1,580 students confirmed. |
| t06-canon-112 | FIXED | g 0.09-0.32, 7 RCTs, 4,700 children confirmed; claim 2 now says "peer-rated" shy/withdrawn as the abstract does. |
| t06-canon-113 | FIXED | Abstract matches; second author is Cho Blair (title corrected); note no longer implies a design the abstract does not state. |
| t06-canon-016 | FIXED | Both quotes verbatim on the Guilford page; removed unverifiable second-edition authors/year; high school content is "expanded", not "added". |
| t06-canon-114 | VERIFIED | Both quotes verbatim; contested tag is defensible (single-case yes, group no). |
| t06-canon-115 | VERIFIED | d = 1.22 (1.00-1.44), 32 studies, 59 dependent variables, quotes verbatim. |
| t06-canon-116 | VERIFIED | Abstract quote verbatim; 51 Finnish students; practitioner tag fits a single study. |
| t06-canon-017 | FIXED | URL updated to the module it redirects to (fba-elem, the Elementary version); four claims confirmed on the module pages; added a fifth claim from pp. 1 and 3 (autistic traits such as stimming and eye contact should not be targeted unless they interfere with learning; consult professionals on "automatic" function). |
| t06-canon-117 | FIXED | Publisher quote verbatim; removed unverified "January 2014" date; Cengage lists 3rd ed. (c) 2015. |
| t06-canon-118 | VERIFIED | 83 studies / 145 participants; quote verbatim. |
| t06-canon-120 | FIXED | URL switched to eCFR (text checked via eCFR public API as of 2026-12-04, LII also matched); (d)(4) claim completed with its 10-day conditions. |
| t06-canon-019 | FIXED | Ratings, p. 29 evidence base and pp. 30/33/35 reward passages confirmed live; grade note corrected (landing page tags K-6, guide text says K-5); reward claims flagged as contested position within an evidence-based entry. |

### Checker fragment (12)

| id | verdict | reason |
|---|---|---|
| t06-x-01 | VERIFIED | PubMed abstract quote verbatim; companion 2026 acceptability paper (PMID 42097793) confirmed. |
| t06-x-02 | FIXED | Abstract and figures match; removed "first quantitative pooling ... the abstract's own framing", which the abstract does not say. |
| t06-x-03 | FIXED | Abstract quote verbatim; full text read in the Uppsala DiVA copy; second boy was evaluated but had no established diagnosis (entry said he had none), and the first author is a certified CPS provider (noted). |
| t06-x-04 | VERIFIED | Quote, N = 182, ages 6-15, no Greene authorship confirmed. |
| t06-x-05 | VERIFIED | GAO-18-258 figures, quote on p. 16 and "regardless of school poverty" confirmed; live gao.gov URL loads in the standard fetch tool. |
| t06-x-06 | VERIFIED | Every figure confirmed on pp. 9, 14, 15 of the archived CRDC first look; live ed.gov 403, archive URL kept as the entry states. |
| t06-x-07 | VERIFIED | GAO-20-345 quotes and numbers (70% zero reports, 30 of 17,000+ districts, nine districts) confirmed. |
| t06-x-08 | FIXED | Bill text confirmed (date, sponsors, committees, Sec. 101, Title II, Sec. 307); definition of unlawful restraint was oversimplified, completed (also contraindicated restraint; time-out excluded). Status after Dec 2025 still unverified (Congress.gov blocked). |
| t06-x-09 | VERIFIED | Crossref abstract; 27 single-case studies; quote verbatim. |
| t06-x-10 | FIXED | All details confirmed in the Europe PMC full text; quote location added (Introduction), participant diagnoses and prize details added to notes. |
| t06-x-11 | VERIFIED | Abstract matches (six male high school students, multielement in reversal design). |
| t06-x-12 | VERIFIED | Quotes verbatim; four elementary students with extensive support needs. |

### New entries from board posts (7), added to `checker-fragment.json`

I opened each source and checked each claim directly; these were authored and checked by me alone, so the orchestrator may want an independent second look before treating them as cross-verified.

| id | verdict | reason |
|---|---|---|
| t06-v-01 | NEW | Caldarella et al. 2020 (t05 post): no praise-to-reprimand threshold found, linear rise in on-task behavior; abstract checked via OpenAlex. Counterweight to the PBIS 5:1 rule. |
| t06-v-02 | NEW | Caldarella et al. 2019 (t05 post): about 9:1 for students at risk for EBD; 540 students, 149 teachers; abstract checked. |
| t06-v-03 | NEW | Hatch et al. 2023 (t09 post): full text read in PMC. Both relayed points are accurate, but the time-out statement is about home-based parent training and cites one study; recorded with that limit. |
| t06-v-04 | NEW | Ennis et al. 2017 precorrection systematic review (t07 post): 10 single-case studies, 5 meeting the criterion, over 20 participants; abstract checked. |
| t06-v-05 | NEW | NCAEP 2020 report (t01 post): p. 43 quote verified in the PDF; the report's wording is more careful than the post ("emerging practice", four supportive studies, "limited or at least carefully monitored"). |
| t06-v-06 | NEW | NCII behavior IEP goal guide (t11/t02 posts): five baseline points, replacement-behavior goals, DBR/direct observation, priority behaviors; guide never mentions autism, ADHD or stimming, so t02's neurodiversity caution is recorded. |
| t06-v-07 | NEW | van der Oord & Tripp 2020 (t03 post): abstract and Table 2 read in PMC; mild response cost mixed and short-term, positive punishment limited and to be avoided. Tagged contested. |

## Totals

- Original entries: 41 (29 scout + 12 checker). VERIFIED unchanged: 21 (13 scout, 8 checker). FIXED: 20 (16 scout, 4 checker). DROPPED: 0 (every entry had a source that opened and at least some claims that held; no claim had to be removed outright, though several were corrected).
- NEW: 7 (t06-v-01 to t06-v-07). Entries now in the two files: 48, all `verified: true`.
- Canon targets covered: 1, 12, 13, 14, 15, 16, 17, 19 (all eight, no replacement needed).
- Confidence counts after edits: practitioner 28, evidence-based 18, contested 2. Source types: primary 29, authority 8, government 4, practitioner 2, standards-body 2, official 2, market 1.

## Board handling (posts addressed to t06)

| from | post | action |
|---|---|---|
| t01 | NCAEP p. 43 on punishment | Added t06-v-05 (verified; nuance recorded). |
| t02 | ASAN restraint/seclusion/aversives | Already t06-canon-121 (verified). BACB 2.15, Kupferstein 2018, Leaf 2022 and the ASAN Greater Boston report remain in t02's ledger; not opened here. |
| t03 | ADHD punishment cautions | Added t06-v-07 (verified). The "losing an expected reward feels punishing" sentence was not found in the text, so it is not claimed. |
| t04 | Pfiffner & O'Leary 1987; Iwata & Bailey 1974 | Both DOIs resolve in Crossref; abstracts not read by me; they stay in t04's ledger. The t06 dossier cites them, so treat that use as unverified here. |
| t05 | Praise-ratio posts; WWC pages | Missed by the team. Added t06-v-01 and t06-v-02, and tied canon-106's 5:1 claim to them. WWC pp. 30, 33, 35 confirmed in canon-019 (the p. 67 Deci/Cameron summary was not checked). |
| t07 | Precorrection review; Kern & Clemens 2007 | Noted by the team but not ledgered. Added t06-v-04. Kern & Clemens not opened. |
| t08 | Kokina & Kern 2010; AFIRM ABI | Off this theme; in t08's ledger; not opened. |
| t09 | Hatch et al. 2023 | Added t06-v-03 (claims confirmed, with the home-based limit). |
| t10 | OSEP letters/Q&A; 34 CFR 300.530 | Canon-120 verified. I checked the Federal Register rescission notice (91 FR 79690): it does not mention restraint or seclusion (recorded in canon-013). The OSEP Q&A 22-02 statement was not opened. |
| t11 | NCII behavior IEP guide; IRIS Measuring Behavior | Added t06-v-06 (NCII). IRIS Measuring Behavior not opened. |
| t12 | NICE CG170 | Stays in t12's ledger (the NICE landing page loaded but the recommendation text was not checked here). |

## Things the orchestrator or dossier editor should change

- `dossier.md` section 3 (tensions) says NCAEP gives punishment "insufficient evidence"; the report says it is an emerging practice with four supportive studies whose use "should be limited or at least carefully monitored." (Table 3.2 does list "Insufficient evidence" as the exclusion reason.)
- `dossier.md` sections 4 and cross-cutting: the PBIS 5:1 praise ratio is a recommendation, not a validated threshold (t06-v-01, -02); canon-014 is now tagged practitioner; canon-001 is now a trade-magazine review (market), so the book itself has no primary-source entry.
- `dossier.md` section 7: the Hatch et al. line about time-out concerns parent training at home; the dossier called it "reportedly" and "unverified", which is now resolved.
- t06-x-03's second boy had no established diagnosis (not "none"); neither boy is described as autistic.
- Federal status of ED's 2012 restraint/seclusion document after the 2026-12-04 rescission notice is "not listed in that notice", not "confirmed in force"; the refresh date of 2027-01-07 stands.

VERIFY DONE: 21 verified, 20 fixed, 0 dropped, 7 new.
