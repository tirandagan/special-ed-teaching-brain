# Verification report: team t01 (Autism: Understanding and Teaching)

Verifier: fresh-context agent, 2026-12-08. Files checked: `scout-fragment.json` (25 entries), `checker-fragment.json` (12 entries), plus `dossier.md` for context and every file in `.raw/research/board/`. Corrections were made in place in both fragments, `"verified": true` is set on every entry, and both files pass `python3 -m json.tool` and a schema check (ids unique, source_type and confidence in the allowed lists, 2-5 claims each, freshness fields consistent, canon_index only on canon entries).

## Verdict table

| id | verdict | reason |
|---|---|---|
| t01-canon-001 | FIXED | NCAEP report figures all match the PDF (97/972 = 10.0%, 50 = 5.1%, over 55% unreported, 5 of 545 = 0.9%, 284 = 52.1%, quotes on pp. 24, 41, 50, 52). Claim 5 narrowed to general education teachers, because educators overall delivered 109 studies (20.0%). |
| t01-canon-002 | VERIFIED | Full text matches: 31,779 / 567 / 545 / 972 / 28, five new categories, 21% ID, the "individual sessions by research staff members" quote, 83% (Results) vs 85% (Discussion) single-case. |
| t01-canon-003 | FIXED | FAQ quote and claims verbatim. Page says "Last updated: May 16, 2020" (entry said undated); URL moved to the canonical address that ?p=780 redirects to. |
| t01-canon-004 | FIXED | Fact sheet supports the Criterion A wording and "to maintain a high diagnostic threshold". Removed "kept a single umbrella diagnosis" and "rather than redefining autism", which the sheet does not say. |
| t01-canon-005 | FIXED | All quotes and the Huerta 91% figure verbatim. Moved the "single umbrella disorder" wording to paragraph 3 and dropped the unsupported line about school identification. |
| t01-canon-006 | FIXED | Level labels, DSM-IV note and Criterion C verbatim. Notes corrected (page now opens with curl; published/updated/reviewed dates added). |
| t01-canon-007 | FIXED | Claims match, except "more than one setting" belongs to the adolescent/adult sentence (claim 3 rewritten with the quote). Title and notes fixed: review date unconfirmed, reference list only seen in a fetch summary. |
| t01-canon-008 | VERIFIED | Quotes and printed pages 124, 125, 126, 143, 147, 755 confirmed in the 852-page CDDR PDF; ISBN 978-92-4-007726-3 and 8 March 2024 confirmed on the WHO page. |
| t01-canon-009 | FIXED | Claims and quotes verbatim. Page is not undated: Physician Review January 2024, reference 1 is DSM-5-TR. Title and notes fixed. |
| t01-canon-010 | VERIFIED | All 11 checked quotes found in the monotropism.org copy under the cited sections; PubMed record confirms citation and abstract. |
| t01-canon-011 | FIXED | Three quotes and the questionnaire/ADHD statement verified (Edgar & Adkin, 4 Sep 2025). URL updated to the canonical address the old one redirects to. |
| t01-canon-012 | VERIFIED | Crossref abstract matches every claim and quote; preprint tag correct; no journal version found in Crossref. |
| t01-canon-013 | FIXED | Claims match the preprint abstract. Added that Crossref lists a journal version (Research in Autism 127, 2025, doi 10.1016/j.reia.2025.202683). |
| t01-canon-014 | FIXED | Claims match the v1 abstract. Notes now flag that a v2 exists (posted 2025-11-21). |
| t01-canon-015 | FIXED | Claims stay within the Hachette page. Removed the unverified "first edition 2006-2007" from the title and corrected the edition-year note. |
| t01-canon-016 | VERIFIED | All nine quoted passages and the 86%/76% figures found on Attwood's page; the cautions in the notes are accurate. |
| t01-canon-017 | FIXED | All four quotes verbatim in Chapter 1 under the cited section. Replaced the unverifiable "320 pages" edition detail with Open Library details. |
| t01-canon-018 | FIXED | Abstract and Sections 1, 5, 9 verified. Claim 2's "answers abstract questions by sorting pictures" was not found and was replaced; "open access" corrected. |
| t01-canon-019 | FIXED | Both claims match the Penguin page. Removed an unverified Publishers Weekly remark; edition details confirmed. |
| t01-canon-020 | FIXED | Quotes verbatim. Corrected claim 2: "talking to many people" refers to the art/design observation, and Grandin cites scientific references in the book. |
| t01-canon-021 | FIXED | Full text confirms the quotes and pages 1157, 1166, 1167. Removed an unverified statement about participants' verbal ability. |
| t01-canon-022 | VERIFIED | PubMed abstract matches every number (54 studies, OR 4.20, 3.32, 3.25 vs 4.56) and the "closer to 3:1" quote. |
| t01-canon-023 | VERIFIED | PMC text confirms N = 84 (22 + 18 + 22 + 22), ages 8-14, mainstream schools, reciprocity/ToM findings, the quote, lower verbal IQ in the autism group. |
| t01-canon-024 | FIXED | Every MMWR figure and quote matches (32.2, 3.4, 4.2/3.8/3.4, 27.7 to 34.9, ID 39.6%, 34.6%). Softened the unverified "next report expected 2027". |
| t01-canon-025 | FIXED | Figures and quotes match the CDC page. Notes corrected (page opens with curl; page dates added). |
| t01-x-01 | FIXED | Swedish cohort numbers and quotes match (2,756,779; 78,522; ratio 1.2 by age 20; 645.5/602.6). Softened the unverified "wide confidence intervals" remark; added that the ratio was about 3 up to age 10. |
| t01-x-02 | VERIFIED | PubMed abstract matches all four claims and the quote. |
| t01-x-03 | FIXED | Counts and themes verified. "Girls with additional diagnoses were diagnosed later" overstated a non-significant girls-only trend; rewritten as a separate accurate claim. |
| t01-x-04 | FIXED | Abstract matches. Tag changed to practitioner (single survey); unverified "2014-era recruitment" removed. |
| t01-x-05 | FIXED | Abstract matches (n = 299, n = 207). Tag changed to practitioner (single survey). |
| t01-x-06 | VERIFIED | PubMed abstract and lay summary match all four claims; DOI 10.1089/aut.2020.0014 confirmed. |
| t01-x-07 | FIXED | Quotes verbatim in the PubMed abstract. Removed the unsupported "some stakeholders argue to drop the name, others to keep it" and references to sources nobody opened. |
| t01-x-08 | FIXED | Counts and IQ criteria verified. The authors say they could not classify any intervention as evidence-based, so tag changed to practitioner and claims expanded (CEC statement, 589 participants, 83.5% male, IQ 70-140). |
| t01-x-09 | VERIFIED | PMC text matches 112 articles, 226,314 participants, 76%, 48.9%, ages 4.4-16.6 (mean 10.6); Crossref confirms 96(1):286-305. |
| t01-x-10 | VERIFIED | PubMed abstract matches d = 0.32, 0.26, 0.35 and the null Mental Rotation result. |
| t01-x-11 | FIXED | Abstract and quote match. Corrected the Baron-Cohen 2009 description (hyper-systemizing account, not a proposal of weak central coherence). |
| t01-x-12 | FIXED | Crossref abstract matches (98 studies). "Earlier" changed to "recent" studies; removed an unverified affiliation and the Semantic Scholar sourcing. |
| t01-v-01 | NEW | Lai et al. 2019 meta-analysis (ADHD 28%, anxiety 20% in autism), from t09's board post; abstract verified on PubMed (PMID 31447415) and Crossref. |

## Totals

38 entries after verification (37 original + 1 new).

- VERIFIED unchanged: 11 (canon-002, -008, -010, -012, -016, -022, -023; x-02, -06, -09, -10)
- FIXED in place: 26 (18 scout, 8 checker)
- DROPPED: 0
- NEW: 1 (t01-v-01)

Canon coverage is intact: indices 002, 003, 028, 047, 048, 049, 073 are all still covered.

Tag changes: x-04, x-05 (evidence-based to practitioner, single surveys) and x-08 (evidence-based to practitioner, authors could not classify any intervention as evidence-based). No source_type, evergreen or refresh_due changes were needed.

## The checks you named

- **NCAEP percentages (PDF read in full text).** 10.0% Asperger/HFA (97 of 972) and 5.1% ADHD (50 of 972) are in Table 3.3, p. 33, together with 20.8% ID and 56.6% "Not reported" (the text says "Over 55%"). General education teachers delivered 5 of 545 studies (0.9%) and researchers were interventionists in 284 (52.1%), Table 3.6, p. 38. All correct.
- **Sex ratios.** CDC 3.4 confirmed in the MMWR abstract and Table 2 (49.2 vs 14.3 per 1,000; prior 4.2 in 2018 and 3.8 in 2020). The CDC data page says "over 3 times". Loomes: pooled 4.20, high-quality 3.32, "closer to 3:1" (PubMed abstract). Swedish cohort: cumulative male-to-female ratio 1.2 by age 20 in 2022 (Abstract and Results); the paper also says the ratio was about 3 up to age 10, which matters for K-8 and is now in the notes.
- **Preprints.** canon-012, -013, -014 are tagged as preprints in notes. canon-013 now notes that a journal version exists; canon-014 notes that a v2 exists.
- **Publisher-page entries.** Attwood book (canon-015) and The Autistic Brain (canon-019): claims stay within the publisher pages; the unverified edition and review remarks were removed. DSM-5-TR (canon-004): the fact sheet is a one-page pre-publication notice and does not say the umbrella diagnosis was kept; that wording was removed. The DSM-5-TR manual itself was not opened by anyone.

## How access was handled

No user-agent spoofing or block workarounds.

- APA pages (canon-004, -005, -007, -009) return 403 to curl. They opened through the harness WebFetch tool (the PDFs were saved by the harness and read with pdftotext); the ADHD page's tail (review block, references) was truncated, so those details are stated as unconfirmed.
- PMC web pages show a reCAPTCHA to scripts. Full texts were pulled from NCBI E-utilities (PMC XML), which is the official API. Grandin 2009 (canon-018) is not open access, so the API returned only the abstract; its full-text passages were read through the WebFetch tool on the PMC page (HTTP 200).
- Royal Society and SAGE blocked scripted fetches (Cloudflare / 403); Europe PMC full text returned HTTP 500. Citation data and abstracts came from Crossref and PubMed instead (Schuck 2024, Kenny, Taboas, Czech, Muth, Van der Hallen, Loomes, Cook are abstract-only, as their notes say).
- Kunda & Goel (canon-021) full text was read from the Vanderbilt-hosted author PDF; Open Library was used only to confirm ISBN and edition details.
- Every ledger URL was fetched once to confirm it resolves; the only non-2xx responses were the four APA pages and the SAGE DOI (403 to scripts, opened or confirmed another way as above).

## Board posts addressed to t01

- t09 (Lai 2019, co-occurring ADHD 28% / anxiety 20% in autism): verified and added as **t01-v-01**. The t01 dossier already used these numbers without a ledger entry.
- t12 (Hviid 2019 vaccines; Tick 2016 heritability): not added. No t01 entry makes a cause claim, and the dossier records that decision. I did not verify these two sources.
- t12 (CDC vaccine-page caution): checked; no t01 entry quotes CDC vaccine wording, and the two CDC pages used here (diagnosis, data) matched the MMWR on 2026-12-08.
- t08 (NCAEP Table 3.3, independence criteria): both confirmed against the PDF.
- t05 and t02 posts: confirmations or citations of t01 entries; nothing to act on.
- t01's own board posts: the two school-inclusion reviews (Perrelet 2025, Tsou 2026) resolve in Crossref with the stated journals, volumes and pages; the p. 43 NCAEP remarks (sensory diet; punishment "should be limited or at least carefully monitored") match the PDF.

## Observations not changed

- Entry ids are sequential (`t01-canon-001` to `-025`) while canon_index values are 2, 3, 28, 47, 48, 49, 73. The brief's example pairs id number with canon_index, but the assignment asks for several entries per target, and other teams already cite these ids, so I did not renumber.
- Dossier checked only by spot check (NCAEP p. 43 quotes, Lai 2019 figures). It was not audited line by line, and any teacher-facing wording that relies on a changed claim (canon-005 school identification, x-03 additional diagnoses, x-08 "evidence-based") should be re-read before merge.
- Apostrophes in quotes were compared after normalising curly and straight quotes.
