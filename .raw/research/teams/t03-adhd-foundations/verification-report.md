# t03 Verification Report (fresh-context verifier)

Date: 2026-12-08. Scope: every entry in `scout-fragment.json` (24) and `checker-fragment.json` (12), plus board posts addressed to t03. Both files were edited in place and pass `python3 -m json.tool`. All 36 original entries and the 6 new entries now carry `"verified": true`.

## How I checked

- **Bibliographic data:** Crossref API for every DOI (title, authors, venue, volume, pages, dates), plus doi.org resolution for every DOI. 13 publisher sites (APA, Wiley, SAGE, Taylor & Francis, AAP, JAMA) return 403 to scripted access; I did not work around that and confirmed through Crossref, Europe PMC, PubMed, or ERIC instead. The route is named in each entry's notes ("Verifier (t03-v, 2026-12-08): ...").
- **Claims and quotes:** abstracts from Europe PMC (PubMed for Barkley 1997 and the full Swanson 2017 abstract; ERIC EJ1001907 for DuPaul 2012; Crossref for Moore 2018). Full text for the AAP guideline (PMC7067282), Faraone 2021 (PMC8328933), Molina 2009 (PMC3063150), van der Oord & Tripp 2020 (PMC7585566), and Yegencik 2025 (PMC12318974). Live pages for Guilford, CHADD, CDC, and NICE, read directly (all returned 200).
- **Mechanical quote check:** a script pulled all 43 double-quoted strings out of the final claims and found every one verbatim (after quote and dash normalization) in the source text I fetched. None missing.
- **Medication scan:** all claim text was scanned for medication wording. Remaining mentions are descriptive (MTA arm names and findings, subgroup labels, sex-difference prescribing statistics). I removed or rewrote every place where a claim restated a medication recommendation (AAP KAS 5b, NICE 1.5.13) or a medication-outcome result outside the teacher's role.
- **Barkley and DuPaul books:** all four book entries (canon-001, -004, -005) rest on the Guilford pages and stay within them; one overreach was fixed (canon-001, below).
- **2026 RCT (canon-024):** checked line by line against the Europe PMC abstract. Design (crossover, summer treatment program classrooms), K-6, 255 started and 235 completed, the four accommodations (extended time, frequent breaks, low-distraction workspace, standing at the desk), and the null sentence "There was no evidence that any of the academic accommodations significantly improved behavior or academic outcomes. No interactions were significant." all match. The abstract's conclusion also says accommodations "were ineffective when used alone or in combination with other ADHD treatments", which I added to claim 4. The JAMA page returns 403 to scripts, so the full text was not read.

## Entry-by-entry verdicts

| Entry | Verdict | Reason |
|---|---|---|
| t03-canon-001 | FIXED | Guilford page matches; claim 3 called Chapter 11 a "home" program, which the page does not say; reworded to the page's own wording. |
| t03-canon-002 | VERIFIED | Crossref plus PubMed abstract match; quote verbatim; contested tag fits a theory paper with no classroom test. |
| t03-canon-003 | VERIFIED | Crossref plus Europe PMC abstract match; both quotes verbatim. |
| t03-canon-004 | VERIFIED | Guilford page re-read; claims stay within the publisher description. |
| t03-canon-005 | VERIFIED | Guilford page and the table of contents in its source confirm every chapter and edition claim. |
| t03-canon-006 | FIXED | All figures match the abstract (confirmed in ERIC EJ1001907); the unconfirmable "1971-1995" range for the 1997 predecessor was replaced with the ERIC-confirmed study count. |
| t03-canon-007 | FIXED | Abstract matches (Crossref); notes said CDC cites this review for "school-based strategies", but CDC cites it (ref 4) only for clear expectations, immediate feedback, and the daily report card. |
| t03-canon-008 | VERIFIED | Abstract, numbers, and both quotes match; CHADD's single reference confirmed. |
| t03-canon-009 | FIXED | Abstract matches; "The authors concluded" overstated the abstract's "The results suggest". |
| t03-canon-010 | VERIFIED | Abstract matches; the 2002 companion paper named in notes is real (Crossref). |
| t03-canon-011 | VERIFIED | Abstract and quotation match. |
| t03-canon-012 | VERIFIED | Abstract, sample sizes, and quote match; online 2008 / print 2009 confirmed. |
| t03-canon-013 | VERIFIED | Abstract, sample sizes, and quote match. |
| t03-canon-014 | VERIFIED | All effect sizes and moderators match the abstract. |
| t03-canon-015 | FIXED | All quotes, KAS numbers, and section labels verbatim in the PMC full text; claim 2 restated the medication part of KAS 5b (removed) and the notes misstated the 504/IEP condition. The guideline says ADHD qualifies under a 504 plan and not under an IEP unless severity impairs learning. |
| t03-canon-016 | VERIFIED | Abstract design, numbers, and the quoted conclusion match. |
| t03-canon-017 | FIXED | Claims match the abstract; confidence changed from evidence-based to practitioner because the abstract itself calls the analyses exploratory (single re-analysis, not replicated controlled evidence). |
| t03-canon-018 | VERIFIED | Abstract matches; claim 4's treatment components and "first through fourth grade" confirmed in the PMC full text. |
| t03-canon-019 | FIXED | Claims 1-2 match the full PubMed abstract; claim 3 (no symptom difference between naturalistic stimulant-use subgroups) dropped as a medication-outcome claim of no teacher relevance. |
| t03-canon-020 | FIXED | Page matches; claim 3 credited the grouping by presentation to the overview, but it belongs to the linked accommodations fact sheet, which the overview describes. |
| t03-canon-021 | VERIFIED | Every claim matches the page; the only reference is van der Oord & Tripp 2020. |
| t03-canon-022 | VERIFIED | Clearinghouse wording, CDC funding, helpline details, library, and training all match the page. |
| t03-canon-023 | FIXED | Page read directly; claim 4 misattributed the strategies statement to Moore 2018 (footnotes: 1 Evans 2018, 3 Harrison 2013, 4 Moore 2018); claim 1 left out CDC's "all ages" sentence; notes on the fetch method and IEP/504 percentages updated. |
| t03-canon-024 | FIXED | Abstract matches on every point; the medication clause was removed from claim 4, the abstract's conclusion sentence added, and the "JAMA page not opened" note corrected (403 to scripts). |
| t03-x-01 | FIXED | All cited statements confirmed in the PMC full text; claim 4 omitted "probably blinded" and the verbal working-memory gain reported in statement 202. |
| t03-x-02 | FIXED | All five quotes verbatim on the NICE page; medication-sequencing clause (1.5.13) removed from claim 5; update-note wording refined. |
| t03-x-03 | VERIFIED | Abstract, figures, and quotation match. |
| t03-x-04 | VERIFIED | Abstract matches; "Personal View" conceptual review justifies the practitioner tag. |
| t03-x-05 | VERIFIED | Abstract, odds ratios, and both quotes match. |
| t03-x-06 | FIXED | Abstract matches; removed the teachers' medication-opinion statistic from claim 2 (outside a teacher's role). |
| t03-x-07 | FIXED | Claims match the abstract; notes said Faraone statements 202-203 show "no academic transfer", but 203 concerns durability of near-transfer. |
| t03-x-08 | VERIFIED | Abstract matches; the Nejati & Yazdani 2020 companion paper confirmed. |
| t03-x-09 | VERIFIED | Abstract and all figures match. |
| t03-x-10 | VERIFIED | Abstract matches; Aspiranti & Hulac 2022 and Elahi 2025 named in notes are real and described accurately. |
| t03-x-11 | VERIFIED | Abstract quote and every Table 2 phrase confirmed in the PMC full text; no discussion of intrinsic motivation, as stated. |
| t03-x-12 | FIXED | Numbers and the Conclusion quote verified; claim 3 had the wrong section label (the 19-of-26 primary-school count is in Results), and claim 4 now states the publication-bias concern the paper reports. |
| t03-v-01 | NEW | Carlson & Tamm 2000 (t04 and t05 posts); abstract confirmed; practitioner (single small lab study). |
| t03-v-02 | NEW | Fosco et al. 2015 (t05 post); abstract confirmed; practitioner (single lab study, outcome is task performance). |
| t03-v-03 | NEW | Eaton et al. 2023 (t09 post); systematic review, ADHD symptom prevalence in autism without ID ranges 2.6%-95.5%. |
| t03-v-04 | NEW | Hollingdale et al. 2020 (t09 post); meta-analysis, 21% of youth with ADHD meet an autism threshold. |
| t03-v-05 | NEW | Sonuga-Barke et al. 2013 (t12 post); dietary and psychological treatments; contested because effects shrink under blinded rating. |
| t03-v-06 | NEW | Lovett & Nelson 2021 (t04 post); systematic review of accommodations, a second source for the 2026 null result and CDC's "limited information" line. |

## Totals

- Original entries: 36 (24 scout, 12 checker).
- VERIFIED unchanged: 21.
- FIXED in place: 15.
- DROPPED entries: 0. No entry was left without usable claims, so no replacement search was needed.
- NEW entries from board posts: 6 (`t03-v-01` to `t03-v-06`), appended to `checker-fragment.json` because none fulfils a canon target.
- Claims removed outright: 1 (`t03-canon-019` claim 3). Claims rewritten or trimmed: 12 (canon-001, -009, -015, -020, -023 twice, -024; x-01, x-02, x-06, x-12 twice).
- Confidence tag changes: 1 (`t03-canon-017`, evidence-based to practitioner).

## Canon coverage after verification

Every canon target still has its entries: 004 (canon-001 to -004), 005 (canon-005 to -007), 011 (canon-008 to -011), 042 (canon-012 to -014 and -024), 061 (canon-015), 070 (canon-016 to -019), 076 (canon-020 to -023). Nothing was dropped, so no replacement was required.

## Board posts addressed to t03

| From | Post | Action |
|---|---|---|
| t01 | WHO ICD-11 CDDR: inattention "may not be evident when the individual is engaged in activities that provide intense stimulation and frequent rewards" (p. 143); "co-occurrence of these disorders is common" (p. 147) | Verified both quotes and page numbers in the WHO PDF. Not added: the same publication is already `t01-canon-008` with those claims. The APA girls-and-inattention page was not opened. |
| t04 | Fabiano 2026 RCT; Pelham & Fabiano 2008, Evans 2014/2018, Fabiano 2009; Lovett & Nelson 2021 | Fabiano already `t03-canon-024` (verified). Lovett & Nelson added as `t03-v-06`. The other reviews stay in the t04 ledger. I did not open them. |
| t05 | Fosco 2015; Carlson & Tamm 2000 | Added as `t03-v-02` and `t03-v-01`. |
| t07 | x-07 to task-chunking link is inference | Already reflected in x-07's notes and the dossier; no change. |
| t09 | Eaton 2023; Hollingdale 2020 | Added as `t03-v-03` and `t03-v-04`. |
| t10 | IDEA other health impairment wording (34 CFR 300.8(c)(9)); OCR 2016 letter | Wording confirmed in the eCFR API text ("Adversely affects a child's educational performance"); used to correct the `t03-canon-015` notes. Not ledgered (t10 owns the law). The OCR letter was not opened. |
| t12 | Diet is contested (Sonuga-Barke 2013); Faraone 2021 | Added `t03-v-05`; NICE 1.6.2 and 1.6.4 confirmed on the NICE page. Faraone is already `t03-x-01`. |

t06, t08, and t11 have no posts addressed to t03.

## Flags for the orchestrator (not changed by me)

1. **`t03-canon-024` convention.** It carries `canon_index: 42` and a canon id although it is an extra source beyond Rapport 2009 and Sarver 2015. The audit does not check this, and other teams cite the id, so I left it.
2. **`dossier.md` still carries the old wording.** Q6 says the AAP says ADHD qualifies under 504 and under IDEA other health impairment "only if severity impairs learning"; the guideline applies the severity condition to the IEP only. The t03 board post to t10 repeats it. The dossier's note that the CDC page could not be read directly is now moot (it loads fine). I did not edit the dossier or the board.
3. **Medication wording in the dossier.** The canon 061 section describes the AAP pairing of medication with behavioral treatment and the NICE sequencing difference. These are descriptions, not advice, but the orchestrator may want to trim them given the brief's "no medication advice" rule.
4. **Tag judgments left as is.** `t03-canon-016` and `-018` stay evidence-based (large multisite RCT and its follow-up); `t03-x-12` stays evidence-based although the paper's own inconsistencies make its pooled numbers provisional (already noted); `t03-canon-023` (CDC) stays evidence-based as a government summary of reviews.
5. **Duplicates by URL.** The new `t03-v-01` to `-06` also exist in the t04, t05, t09, and t12 ledgers. The merge should dedupe by URL.
6. **Abstract-only support.** Claims rest on abstracts for canon-002, -003, -006 to -014, -016, -017, -019, -024, x-03 to x-10, and all six new entries. Full text or full pages were read for canon-001, -004, -005, -015, -018, -020 to -023; x-01, -02, -11, -12.
7. **Not re-checked.** The scout's note that CHADD's newest educator posts date from August 2024 (claims do not depend on it), and the OCR 2016 letter cited by t10.

VERIFY DONE: 21 verified, 15 fixed, 0 dropped, 6 new.
