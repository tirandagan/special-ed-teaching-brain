# Verification report: team t13 (Buyer and Market Evidence)

Verifier: fresh-context verifier, 2026-12-08. Scope: `checker-fragment.json` (14 entries) and `market-dossier.md`.

Method: every URL was opened. Plain `curl` (no user-agent changes, `--compressed` only where an API required it) worked for 12 of 14 entries. The two RAND pages (t13-x-07, t13-x-09) return HTTP 403 to curl, so they were read through the fetch tool, which saved the report PDFs locally; I then extracted the PDF text myself. Every number in the claims was compared with the source text or table cell, with its data year and population. Downloads are under `/tmp/verify-t13/`; the pre-edit ledger and dossier are in `/tmp/verify-t13/orig/`.

## Totals

- Entries checked: 14
- VERIFIED (no change needed): 4
- FIXED (corrected in place, then verified): 10
- DROPPED: 0
- New entries (t13-v-NN): 0

All 14 entries now carry `"verified": true`. The JSON validates with `python3 -m json.tool`.

## Headline numbers

| Number | Entry | Result |
|---|---|---|
| 58% address behavior every day; 68% each of elementary and middle school teachers (39% of high school) | t13-x-10 | Exact. Pew, survey Oct 17-Nov 14, 2023, 2,531 public K-12 teachers from RAND's American Teacher Panel, weighted. About all students; nothing disability-specific. Also exact: 8 in 10 at least a few times a week, 84% too little time, 77% frequently stressful, 67% too little say in discipline. |
| 41% of general educators (61% of special educators) had sufficient access to training and information; 40% (54%) had sufficient planning and release time | t13-x-07 | Exact. RAND RR-2992, spring 2018, weighted national panel. "Sufficient" counts "somewhat sufficient", a lenient bar. The term "high-incidence disabilities" is not defined in the abridged instrument, so autism and ADHD cannot be separated. The claim "20-point gap, the largest of any support" was too strong: the report says reports "diverged the most" in training and resources, "approximately 20 percentage points" lower. Reworded. |
| 42% of general educators completely confident adapting instruction; 17% of novice general educators | t13-x-06 | Numbers exact (snapshot p. 10) but the claim overstated generality. The 2024 sample is 65.54% Florida (n=1,084), recruited through social media and teacher email lists, 16.99% flagged suspicious but kept, geographic weighting dropped because of design effects, and novices were 2.50% weighted (3% in the snapshot). It covers learning disabilities only. The caveats are now in the claim text. |

## Entry table

| Entry | Verdict | Reason |
|---|---|---|
| t13-x-01 | FIXED | All figures match the NCES indicator (page "Last Updated: May 2024"). Two wording fixes: the 61% to 67% share has all school-age IDEA students as its base and counts only those in regular schools (the notes described the base incorrectly), and 16% male / 7% female is each sex's share of IDEA students served under autism, not a share of all boys or girls. |
| t13-x-02 | VERIFIED | Table 204.60 fall 2022 values (40.6, 17.2, 34.7, 5.8; OHI 70.7; SLD 76.3; all 67.0) and the 2020-22 trend (autism 40.7, 40.8, 40.6; OHI 69.3, 70.0, 70.7) match the table cells; Table 204.65 counts (901/366; 1,138/804) match; the Digest 2024 URL does return 404. |
| t13-x-03 | VERIFIED | GAO-26-107814 (July 2026) text and Table 2 match every number (4.6M to 5.7M, +25%/+21%, 42 of 50 states, autism 253,750 to 543,868, OHI 652,812 to 1,030,020, 10 of 12 districts, 6 of 8 schools, 4 schools on paraeducators). The report has no teacher-preparation content, as the notes say. |
| t13-x-04 | FIXED | All NTPS 2020-21 figures match (89.8/85.4, 72.3/75.6, 23.9/27.9, 14.4/15.8). Title was missing "by selected teacher and school characteristics". Notes now say the IEP count is defined by footnote 1 (504-only exclusion is an inference) and that "elementary" is PK-6, so grades 7-8 are "secondary" and the rows are not a K-8 band. |
| t13-x-05 | VERIFIED | NCLD/Understood 2019: 17% very well prepared (p. 11), 30%, 50%, 56%, 38% (pp. 13-14), the "virtually all states set a low bar" quote (p. 12) and the 7/2/2/1 state counts all match. Sample 1,350 K-12 core-subject teachers (48% K-5), purchased lists, weighted slightly, +/-2.7%; autism excluded (footnote 1); ADHD pooled with learning disabilities. |
| t13-x-06 | FIXED | Numbers and the verbatim quote match. Claim 1 now carries the sample limits (65.5% Florida, opt-in recruitment, novices about 3%); notes now give novices as 2.50% weighted (technical report Table 22). Title says "report", since the document calls itself a report. |
| t13-x-07 | FIXED | All figures match RR-2992 (41/61, 40/54, 48, 56/63, 68). "Largest gap" reworded to the report's wording; "sufficient" definition added to the claim; note about the survey not defining "high-incidence" now limited to the abridged Appendix A instrument; added report number RR-2992-BMGF, publication date Jun 27, 2019, DOI. |
| t13-x-08 | FIXED | Numbers match (51/42/7, 49 vs 76, 62, 53, 54, 56, 74). Four page citations were wrong (51/42/7 is p. 50, not 49; 49 vs 76 is p. 51, not 50; 53% is p. 3 in the summary, not p. 2; co-teaching is p. 44, not 43); corrected. Added authors; the 101 special education teachers are a subset of respondents, not a fourth grade band (13 taught other grade levels). |
| t13-x-09 | FIXED | 829 teachers, 55% vs 62%, 33% low salary, 61% vs about 50% (not significant), 18% all match the report. The 52% figure is not in the report text ("about half"); it comes only from RAND's press release, now stated in claim and notes. The 18% item asks about leaving "your job at your school", not leaving teaching; reworded. Added funders (NEA and AFT). |
| t13-x-10 | VERIFIED | Both Pew pages open (HTTP 200) and every number matches (58, 68/68/39, 8 in 10, 84, 77, 67; n=2,531; Oct 17-Nov 14, 2023). |
| t13-x-11 | FIXED | Abstract numbers and both verbatim quotes match (116,827 teachers, 217,285 records, 0.04, 0.05). Journal citation confirmed in Crossref (J Educ Psychol 112(5), 1042-1060, July 2020). Removed an Education Next figure from the notes that I could not re-verify. The journal article itself was not opened (doi.org redirect returns 403). |
| t13-x-12 | FIXED | PMC text matches (1,602 records, 57 studies, quotes verbatim, US k=16, UK k=7, 3 behavior studies). Overstated: "all studies" showing gains refers to the 19 of 57 training studies, and "systemic constraints rather than student characteristics" is one study's finding (Cook & Ogden 2021) while the review also notes studies where teachers blamed student characteristics. Reworded both; "not preregistered" changed to "no protocol registration reported". |
| t13-x-13 | FIXED | All MMWR numbers match (32.2, one in 31, 9.7, 53.1, 3.4, 49.2, 14.3, 5,292, 61.4%, 8,613, 39.6/36.1/24.2). Notes wrongly said "16 sites in 15 states and Puerto Rico"; it is 14 states plus Puerto Rico with two Texas sites. Added that 38.6% of children had no cognitive data and that "without ID" includes the IQ 71-85 group, so it is broader than "high-ability". |
| t13-x-14 | FIXED | Quotes verbatim and numbers match (7 million, 11.7%, 13% vs 7%, nearly 78%, 4 in 10, almost half). Page title is "Data on ADHD in Children", not "Data and Statistics on ADHD in Children". Notes updated: the page opens with plain curl; the trends-page warning and the Danielson citation were confirmed. |

## Dossier changes

Every number in `market-dossier.md` now cites an entry id, and a scan found none without one. Changes beyond restating the ledger fixes:

- Section 1: OHI is no longer called "the nearest federal category to ADHD"; the row says the regulation names ADHD within OHI alongside other conditions and that it is not an ADHD count (34 CFR 300.8(c)(9)(i), opened on eCFR). The focus-group bullet now says the 39.6% applies only to children with cognitive data.
- Section 2.2: the 52% stress figure is "about half (52% per RAND's press release)".
- Section 2.5 and 5: the 18% figure is "likely to leave their school job", not exit from teaching.
- Section 2.6: the "school officials said more paraeducators and behavioral health staff would help" line overstated one source; GAO reports a single school official said it. Corrected.
- Section 4: "the 54% who have never co-taught" is 56% for general education teachers; corrected.
- Section 6 (Q5): age-band inference marked `[inference]`, and the Pew figures are labeled self-reported.
- Section 7: the sample-quality statement was imprecise (it implied only the RAND panel had weighting); restated survey by survey.
- Section 8: evidence log rebuilt with a Verified column.
- Section 9: OSEP attempt recorded (below).

## OSEP Annual Report and IDEA Section 618 data

Not reachable, so no t13-v entries were added.

- The 2025 Annual Report page (sites.ed.gov, "2025 Annual Report to Congress on the Individuals with Disabilities Education Act (IDEA)") returned HTTP 403 to both curl and the fetch tool.
- ed.gov pages (annual-reports list, Section 618 static files page, OSEP research and statistics) returned HTTP 403 to curl.
- data.ed.gov dataset pages returned only a JavaScript shell through the fetch tool; catalog.data.gov entries returned 404 to curl.
- I did not use browser automation or other routes to get around the 403s. A search snippet quotes a fall 2023 general-class percentage from the Annual Report; it was not opened and is not used.
- Suggested follow-up for a human: open the 2025 Annual Report page in a browser and ledger it as `t13-v-01` with the year-of-data and population stated.

## Residual limits

- t13-x-09: only the 52% figure rests on the fetch tool's read of RAND's press release; every other number in that entry (including the early-career 61% vs about 50% and the 18%) was read in the report PDF text.
- t13-x-11: the published journal article was not opened, only the conference abstract; Crossref confirms its bibliographic record.
- t13-x-13 and t13-x-14: both pages open with plain curl now, so the "403 to curl" notes in the first draft are out of date; they are corrected in the ledger.
- Not re-checked: the unledgered items in dossier section 9 (Locke et al. 2022, NCTQ 2025), which the first agent says it opened but did not ledger.

VERIFY DONE: 4 verified, 10 fixed, 0 dropped, 0 new.
