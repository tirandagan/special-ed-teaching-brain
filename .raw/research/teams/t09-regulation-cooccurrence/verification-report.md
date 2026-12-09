# t09 verification report (fresh-context verifier)

Date: 2026-12-08. Scope: `scout-fragment.json` (32 entries) and `checker-fragment.json` (12 entries), plus one new entry (`t09-v-01`). Both files validate with `python3 -m json.tool`. Every entry now has `"verified": true`. Originals were backed up to `/tmp/verify-t09/backup/` before editing; downloads are under `/tmp/verify-t09/`.

## Totals

| Verdict | Count | Entries |
|---|---:|---|
| VERIFIED (no change except `verified: true`) | 26 | canon-004, 005, 007, 008, 010, 011, 015, 016, 017, 018, 019, 020, 021, 022, 023, 026, 027, 030, 032; x-01, 02, 03, 06, 08, 09, 11 |
| FIXED (corrected in place, then `verified: true`) | 18 | canon-001, 002, 003, 006, 009, 012, 013, 014, 024, 025, 028, 029, 031; x-04, 05, 07, 10, 12 |
| DROPPED (entry removed) | 0 | none; inside FIXED entries, one unverifiable claim was replaced (canon-029) and unverifiable notes were removed (canon-029, x-12) |
| NEW (verifier-added, verified) | 1 | t09-v-01 |

Canon coverage after verification (entries per canon_index): 41 -> 7, 43 -> 9, 44 -> 5, 45 -> 4, 46 -> 5, 78 -> 2. No canon target is empty.

All 43 double-quoted strings in claims were checked against the sources I opened. 42 matched programmatically after normalizing typographic characters, and the one Makin quote matched by hand against the Crossref abstract.

## How each source was checked

- Title, authors, year, venue and volume/pages for all 37 DOI entries were compared with Crossref, then with PubMed where indexed.
- PubMed abstracts were read for 28 entries.
- Crossref abstracts were read for Mason, Reis, Gierczyk, Foley-Nicpon (2011, 2012), Makin and Radhakrishnan.
- ERIC EJ967256 supplied the Lang 2012 abstract.
- A Semantic Scholar abstract mirror supplied the Rong 2021 abstract.
- Full texts were read for:
  - Pavlopoulou 2025, Hatch 2023, Phung 2021 and Eaton 2023 (PMC XML)
  - Nowell 2019 (PMC web page)
  - the Aspect report, Romanowycz 2021, the AAP statement (sbp.com.br copy) and the Zones research grid (PDFs)
  - the Zones blog, the NAS meltdown guide, the ASAT synopsis and the ed.gov block pages (HTML)
  - the OSEP letter and memo (Wrightslaw copies) and the Federal Register rescission notice (PDF)
  - Gierczyk & Hornby (via the web-fetch agent; MDPI blocks curl)
- ClinicalTrials.gov (API) was checked for NCT05863520.
- Paywalled or blocked:
  - Pediatrics: publications.aap.org blocks automated access, so the AAP statement was read from the Brazilian Society of Pediatrics PDF copy.
  - ScienceDirect, Springer, SAGE, the Springer Nature JADD pages: abstracts only (PubMed or Crossref).
  - UCL Discovery, SAGE and MDPI returned 403 or 500 for Makin 2017 and Radhakrishnan 2026, so full-text-only details were removed or flagged.
  - No user agent was spoofed and no block was worked around.

## Entry-by-entry table

| Entry | Verdict | Reason |
|---|---|---|
| t09-canon-001 | FIXED | All four claims match the PubMed abstract and the full AAP text (sensory "diets" sentence, Rec 3a diaries). Notes corrected: the aap.org council list (updated 10/26/2026) still lists the statement, but reaffirmation stays unconfirmed. |
| t09-canon-002 | FIXED | Quotes match the PubMed abstract. Notes called it a "narrative review"; the abstract does not say that, so it now says literature review. |
| t09-canon-003 | FIXED | The 25/3/8/14 counts, the flaws statement and the conclusion match the ERIC EJ967256 abstract. Notes caveat resolved; full text still unread. |
| t09-canon-004 | VERIFIED | PubMed abstract matches counts, designs, the "strong" quote and "emerging but insufficient". |
| t09-canon-005 | VERIFIED | PubMed abstract matches A-B-A-B design, N=60, mean age 4.86, 83% Hispanic and the quoted conclusion. |
| t09-canon-006 | FIXED | Claim listed "consulting" as an offering; not found on the site, so removed. The Inc. footer and the CASEL footer text were confirmed. |
| t09-canon-007 | VERIFIED | All three quotes are verbatim in the blog post (Kuypers, 23 Feb 2022). |
| t09-canon-008 | VERIFIED | Grid PDF has 12 rows (6 journal, 6 thesis); the age, grade and delivery details match. |
| t09-canon-009 | FIXED | Abstract quotes verbatim. ASAT synopsis opened: 3 of 37 studies kept, two experimental studies non-significant, third item is canon-010 (not independent). Print issue is 2024; title and notes corrected. |
| t09-canon-010 | VERIFIED | 34-page PDF: undergraduate course summary, six theses, 4 of 6 positive, risk-of-bias line and the "inconclusive" quote all match. |
| t09-canon-011 | VERIFIED | The PDF matches the quote, the 46-child 2015 study, 14 classrooms in 5 schools, 96 students, 4 teachers stopping and 92% (n=11 of 12) effective. |
| t09-canon-012 | FIXED | The Zones component, "popular and widely used… established evidence base" quote and "mainstreamed… grade level" quote are verbatim in the full text. The claim overstated results: child Self-Regulation subscale p=.06 (only Social Thinking significant for children). Claim and notes corrected, with contamination, home-built measures and TEACCH-director COI added. |
| t09-canon-013 | FIXED | Protocol details match PubMed. Notes now give the ClinicalTrials.gov status (recruiting, no results posted) and the royalty COI. |
| t09-canon-014 | FIXED | Abstract, "fidget toys…" quote (Theme 1), Zones/PATHS introduction sentence and ADHD/autism contrast all match the full text. Notes corrected with the verified UK mainstream-secondary setting. |
| t09-canon-015 | VERIFIED | PubMed abstract matches the 13 studies, parent-report reliance and the quote. |
| t09-canon-016 | VERIFIED | Abstract matches N=326, ages 5-17, six groups, sensitivity .80 / specificity .85. |
| t09-canon-017 | VERIFIED | Abstract matches the 153 individuals, 11 items, 27 high scorers and "reportedly" wording. |
| t09-canon-018 | VERIFIED | Quote verbatim; the 2024 letters (PMIDs 39299750-52) exist in Lancet Child Adolesc Health 8(10). |
| t09-canon-019 | VERIFIED | Abstract matches N=214 (69/151) plus 11 interviews and the mediation findings; PMID 32307840 (Grahame response) exists. |
| t09-canon-020 | VERIFIED | Quote and findings match the PubMed abstract; abstract-only status is stated. |
| t09-canon-021 | VERIFIED | PMC full text: Section 3.4.2 quote verbatim; Tarver/time-out, contingency management, organizational skills and Mikami claims all match. |
| t09-canon-022 | VERIFIED | Abstract matches (22 publications, N=61,985, 21%, 19%/24%, d=1.23). The corrigendum only fixes an author's name and affiliation. |
| t09-canon-023 | VERIFIED | Abstract matches (N=1,496, ~20%, ~3 years, nearly 30x, quote verbatim). |
| t09-canon-024 | FIXED | Abstract matches. The definition matches the Gierczyk & Hornby printed text (Section 1, not "p. 1"; location corrected). The original article was still not opened. |
| t09-canon-025 | FIXED | Quotes and counts match. The claim said teachers "often" had passing familiarity; the paper says "some analysed studies" and also reports one study with the opposite strengths finding. Claim rewritten. |
| t09-canon-026 | VERIFIED | Both quotes verbatim in the Crossref abstract; 20-year review of LD/ADHD/ASD. |
| t09-canon-027 | VERIFIED | Crossref abstract matches the ≥120 inclusion criterion and the VCI versus math fluency/written expression contrast. |
| t09-canon-028 | FIXED | Full 3-page text agrees with all claims. Official ed.gov copy not opened (HTTP 403 "The request is blocked"), so the Wrightslaw mirror stays. `refresh_due` corrected to 2027-01-07 (OSEP guidance rule); non-binding-guidance claim added; Federal Register notice checked. |
| t09-canon-029 | FIXED | Abstract-supported claims and quote kept. Removed the Discussion "several visits" claim and the full-text participant details (SAGE and UCL blocked), and cut the unconfirmed page range. |
| t09-canon-030 | VERIFIED | Abstract matches (27 studies; 10/17; 443/453/546; strategies). |
| t09-canon-031 | FIXED | Abstract matches. Notes now say several authors work for ASI-focused organizations, in addition to the Schaaf overlap. |
| t09-canon-032 | VERIFIED | Abstract matches 19 studies (5/14), effect sizes .72-1.62 and both quotes. |
| t09-x-01 | VERIFIED | Abstract matches 31 studies, 2,121 participants, 39.6%, 29.8/17.4/16.6%. |
| t09-x-02 | VERIFIED | Abstract matches the pooled rates, I² above 95% and the quote verbatim. |
| t09-x-03 | VERIFIED | Abstract matches 23 studies and all g values. |
| t09-x-04 | FIXED | Facts match the abstract. Confidence lowered from evidence-based to practitioner: a single unreplicated cluster RCT (N=81) against usual care with caregiver/student-report outcomes, and royalty COIs. |
| t09-x-05 | FIXED | PMC full text confirms N=8, ages 8-18 (median 14), additional diagnoses, the quote (Discussion) and the room-clearing accounts. Notes corrected: no participant used AAC and non-speaking youth were not included. |
| t09-x-06 | VERIFIED | The NAS page text matches both quotes, the rumble stage and the diary; last reviewed 14 Aug 2020; no "shutdown" on the page. |
| t09-x-07 | FIXED | Abstract text matches (63 articles; 38.5% / 40.2%). Notes updated: the open "verify against the original" caveat is resolved via the abstract text and Eaton's description of Rong. |
| t09-x-08 | VERIFIED | Abstract and PMC text match (23 studies, 2.6-95.5%, quote); Eaton's statements about Rong 2021 confirmed. |
| t09-x-09 | VERIFIED | Abstract matches the 50-70% statement, the joint-attention question and the quote. |
| t09-x-10 | FIXED | Facts match. Claim 3 said the authors "call for more research"; the abstract only says implications for future research are discussed. |
| t09-x-11 | VERIFIED | Abstract matches 31 studies, five adult studies and the quote verbatim. |
| t09-x-12 | FIXED | Full abstract matches via Crossref. The full-text-only details in notes (study characterizations, the subgroup result) could not be re-checked (MDPI 403/500), so they were replaced with the three titles found in the Crossref reference list. |
| t09-v-01 (new) | NEW | OSEP Memo 15-08 (17 Apr 2015) reaffirming the Letter to Delisle. Read in full from the Wrightslaw copy; official copy blocked. |

## Board posts addressed to t09

Each post was read and checked.

- **t10, Delisle status.** Confirmed: the official PDF path exists (a WebSearch hit returned that URL), but it is blocked to scripted access, so it was not opened here. The 2026-12-04 rescission notice has no match. Recorded in canon-028 and `t09-v-01`.
- **t03, NICE NG87 recommendation 1.3.3.** Verified at nice.org.uk (page "Last updated 24 November 2026"; the text says exclusion based on a pervasive developmental disorder "is not recommended"). Already ledgered as t03-x-02 with the same claim, so not duplicated.
- **t03, AAP KAS 3 and Faraone statement 18.** Not re-verified; they live in t03 and t12 (t03-canon-015, t12-x-11).
- **t06, Maddox et al. 2018.** Verified in PubMed (182 youth aged 6-15 without ID, parent report, regression). Already ledgered as t06-x-04, so not duplicated.
- **t02, Atkinson 2026.** Verified in PubMed and PMC (72 students, mainstream UK/Ireland, ages 11-16, 44 of 72 = 61.1% did not feel safe, accepted and comfortable; cross-sectional survey; 17% self-identified without a diagnosis). Already ledgered as t02-x-10, so not duplicated.
- **t12, merge note.** Case-Smith 2015 (canon-032 here, x-09 in t12) is one DOI; t09 keeps canon-032 and canon-031 as t12 asked.
- **t01, monotropism preprints.** Adult self-report preprints that t01 itself calls hypotheses only; not ledgered and not opened.
- **t07 and t08.** Both state that they have no source on 2e or autism+ADHD, so there was nothing to verify.

## Follow-ups for the dossier and the orchestrator (not edited here)

- `dossier.md` line 3 ("All entries are `"verified": false`") and line 106 ("t09-x-01, x-02, x-03, x-04; evidence-based"): x-04 is now practitioner and every entry is verified.
- Dossier Nowell paragraph (~line 92): should add that only the Social Thinking child subscale reached significance and the Self-Regulation subscale was p=.06.
- Dossier Section G (~line 157), Makin details ("IQ 70 or above; 5 with co-occurring ADHD" and "All informants wanted several visits"): not re-verified; the full text is blocked. The visit recommendation still has support in Nuske 2019 (canon-030).
- Dossier line 42 (Letter to Delisle status): can now cite the April 2015 OSEP Memo 15-08 (`t09-v-01`); still an IEP-team and t10 question.
- NCT05863520 is still recruiting with no results; refresh the Zones comparison when it reports.
- Mason 2023 and Romanowycz 2021 are not independent (Mason's third included item is the Romanowycz review); worth stating wherever "two independent reviews" is claimed.
