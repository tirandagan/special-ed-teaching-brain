# t12 verification report

Verifier: fresh-context t12 verifier, 2026-12-08. Files checked: `scout-fragment.json` (11 entries), `checker-fragment.json` (16 entries), `dossier.md`, `ASSIGNMENT.md`, `BRIEF.md`, and every file in `.raw/research/board/`. Originals were copied to `/tmp/verify-t12/backup/` before editing. Both JSON files pass `python3 -m json.tool`, and a schema pass (source_type, confidence, 2 to 5 claims, retrieved date, evergreen versus refresh_due, canon_index) found no problems.

## Method

- Every URL was requested with plain `curl` (default client, no header changes) and, where the page opened, read in full. Pages that blocked scripted access (JAMA, SAGE, Taylor & Francis, psychiatryonline, ACP Annals, Wiley, APA PsycNet, the Elsevier linkinghub redirect) were checked through PubMed (abstract, authors, venue, year, DOI), Crossref (title, authors, venue, issue date, retraction or correction records), PMC or Europe PMC (open full text), and the DOI resolver. Each entry's notes say which. No user agent was spoofed and no block was worked around.
- Quoted text in claims was compared with the saved source text by script (after normalising dashes and quote marks), then by hand where a PDF's column layout interfered. Every double-quoted string now appears verbatim in its source, except the "Retracted Publication" flag in t12-x-02, which is the PubMed publication-type label and was read from the PubMed record.
- Downloads are in `/tmp/verify-t12/` (one folder per source). Scripts are outside it.

## Brain-owner requirements

| Requirement | Result |
|---|---|
| Hviid, Hansen, Frisch & Melbye (2019), Annals of Internal Medicine, expected DOI 10.7326/M18-2101 | Opened through PubMed (PMID 30831578) and Crossref. Authors, title, Annals 170(8):513-520, 16 April 2019 and DOI confirmed. Numbers in claims: 657,461 children born 1999 to 31 Dec 2010, follow-up from age 1 to 31 Aug 2013, 5,025,754 person-years, 6,517 autism diagnoses, adjusted HR 0.93 (95% CI 0.85 to 1.02). Added as **t12-v-01**. Abstract-only (ACP site returns HTTP 403 to scripts). |
| Taylor, Swerdfeger & Eslick (2014), Vaccine, expected DOI 10.1016/j.vaccine.2014.04.085 | Already present as **t12-x-01**; re-checked against PubMed (PMID 24814559) and Crossref: authors, title, Vaccine 32(29):3623-3629, June 2014, DOI and every number (5 cohort studies with 1,256,407 children, 5 case-control studies with 9,920, OR 0.99, 0.91, 0.84, 1.00, 1.00) match. Verbatim quote confirmed. Abstract-only. |
| Myth registry row cites these two entries | Done: the "Vaccines cause autism" row in dossier section 3 cites v-01 and x-01 as primary research, x-02 for the retraction and x-03 (AAP) as the professional statement. |
| CDC page only as a separate entry about current US government communication (contested, refresh_due 2027-01-07) whose claims say it does not change the research findings | Done: **t12-x-04** rewritten (contested, refresh 2027-01-07, source_type government). Claim 4 says the page is a statement of agency communication and does not change the findings of v-01 and x-01. The dossier has a separate registry row for it. The curl note that the page returned 403 did not reproduce: it opened with HTTP 200 and I read all of it, so claims 1 to 3 are now verbatim quotes with section locations. The page itself says the IOM and AHRQ reviews "maintain with a high strength of evidence that there is no association" for MMR; that is quoted in claim 2. |
| Wakefield 1998 retraction cites the Lancet notice or its metadata | Done: **t12-x-02** cites the notice (doi:10.1016/S0140-6736(10)60175-4, Lancet 375(9713):445). Crossref (update-to, retraction-watch, 2010-02-06) and PubMed (PMID 20137807, type Retraction Notice, RetractionOf PMID 9500320; the 1998 paper is flagged "Retracted Publication") confirm it. The notice text itself could not be opened by script; a claim was added from the CMAJ news report on PMC that quotes the Lancet statement (secondary). |
| Re-check the FDA autism-treatment warning page reported as 404 | Re-checked 2026-12-08: the live fda.gov URL still returns HTTP 404 (the `/consumer-updates/autism` hub also 404s). The Wayback Machine availability API lists the 2025-12-18 snapshot (HTTP 200), which is the ledger URL, and the archived text matches the quotes. Disability Scoop (20 Jan 2026, opened) reports the page was taken down in late December 2025 and quotes an HHS spokesperson calling it a "routine clean up of dated content". Added to t12-x-06 notes; claim 3 corrected (see below). |
| Update the dossier myth registry so each row cites verified entry ids | Done: dossier section 3 now cites only verified t12 ids (24 rows). Rows that depend on other teams' entries moved to section 12.1 with each owner's verified flag as read on 2026-12-08. |
| Keep every canon target covered | All four canon indices are covered with no drops: 62 (canon-001, -002, -003), 63 (canon-004), 71 (canon-005, -006, -007), 72 (canon-008, -009, -010, -011). |

## Verdict per entry

Verdicts: VERIFIED (checked, no change to claims), FIXED (corrected in place), DROPPED (removed), NEW (added by the verifier, verified when added). All 31 entries now carry `"verified": true`.

| Entry id | Verdict | Reason |
|---|---|---|
| t12-canon-001 | VERIFIED | NICE CG170 recs 1.3.1, 1.3.2, 1.4.1, 1.4.7 to 1.4.9, 1.6.1 to 1.6.4 and all dates match the live pages. |
| t12-canon-002 | FIXED | Claim 4 made school observation a routine step; rec 1.5.9 makes it conditional, so it was reworded with recs 1.4.5, 1.5.9 and 1.8.7. |
| t12-canon-003 | VERIFIED | NG87 recs 1.1.3, 1.2.2, 1.2.3, 1.4.11, 1.4.12, 1.6.2 to 1.6.4, the "Terms used" definition and update history match. |
| t12-canon-004 | FIXED | The ledger URL redirects to the /best-practice/ path, now recorded; scope table, Recs 11, 14, 21, GPPs 27.6 to 29.2, ISBN and NHMRC approval all confirmed in the PDF. |
| t12-canon-005 | VERIFIED | Dekker 2012 sample, 49% and 70% figures, Table 1 and Table 2 percentages match Frontiers and PMC. |
| t12-canon-006 | VERIFIED | Wolraich 1995 numbers and three quotes match the PubMed abstract; JAMA blocks scripts (abstract-only, stated). |
| t12-canon-007 | VERIFIED | Pashler 2008 quotes match the PubMed abstract; SAGE blocks scripts (abstract-only, stated). |
| t12-canon-008 | VERIFIED | ASHA FC position text, harms list, independent-typing exclusion and "Last reviewed April 2026" match; August 2018 approval is stated on the FAQ page. |
| t12-canon-009 | VERIFIED | ASHA RPM quotes, Chen 2012 discussion and "most any student" match; notes enriched with the 8/31/2018 amendment footnote. |
| t12-canon-010 | VERIFIED | Schlosser 2014 authors, venue and quotes match PubMed and Crossref; T&F blocks scripts (abstract-only, stated). |
| t12-canon-011 | VERIFIED | FAQ answers match; 34 CFR 300.17(d), 300.323(c)(2), 300.324(a)(4) and (a)(6) re-checked through the eCFR API. |
| t12-x-01 | VERIFIED | Taylor 2014: authors, title, venue, DOI and every number match PubMed and Crossref; no retraction or correction recorded. |
| t12-x-02 | FIXED | Dropped the unsupported "no longer valid evidence" inference, kept metadata-based claims, added a CMAJ-quoted claim; notice text not openable. |
| t12-x-03 | VERIFIED | AAP statement (11/20/2025) text matches; it lists no studies, so the 40-studies count is the AAP's assertion. |
| t12-x-04 | FIXED | Rewritten with verbatim quotes now that the page opened; added the page's own MMR concession and the "does not change the research findings" claim; contested, refresh 2027-01-07. |
| t12-x-05 | VERIFIED | Embryo Project article matches all four claims (Kanner 1943, Bettelheim, Rimland 1964, Kanner 1969); secondary source, so the registry also cites v-02. |
| t12-x-06 | FIXED | Claim 3 attributed "no proof of safety and effectiveness" to every product listed; the page says that only of camel milk, MMS and essential oils. Notes now carry the 404 re-check and the removal report. |
| t12-x-07 | VERIFIED | Cortese 2015 numbers and quotes match PubMed and PMC; Cogmed appears only in Table 1 and a reference title, as noted. |
| t12-x-08 | VERIFIED | Sonuga-Barke 2013 numbers and conclusions match the PubMed abstract; psychiatryonline blocks scripts. |
| t12-x-09 | VERIFIED | Case-Smith 2015 numbers and quotes match the PubMed abstract; Stephenson & Carter and Schoen abstracts cited in notes also checked. |
| t12-x-10 | FIXED | Claim 1 and notes said the protocol is used for ages 0 to 18; the abstract says ages 2 to 12 (the evidence search covered 0 to 18). |
| t12-x-11 | VERIFIED | Faraone 2021: both quotes and statements 16, 18, 19, 20, 22, 26, 37 and 45 confirmed by numbering the 208 statements; note added that the abstract says 366 endorsers and the PMC manuscript 403. |
| t12-x-12 | FIXED | Claim 1 said "24 autistic, 24 non-autistic, 24 mixed", which describes chains; 36 autistic and 36 non-autistic adults took part and gender was also a matching variable. |
| t12-x-13 | VERIFIED | Loomes 2017 numbers and the verbatim quote match the PubMed abstract. |
| t12-x-14 | VERIFIED | SEND Code paragraphs 6.29, 6.36, 6.37, 6.44, 6.50 match the PDF; GOV.UK page and the 2026 reform status (consultation closed 18 May 2026, no response yet) re-checked. |
| t12-x-15 | VERIFIED | EEF report quotes, five recommendations and five strategies match the DERA PDF; report dated 2020 (PDF created 15 Oct 2020). |
| t12-x-16 | VERIFIED | Macdonald 2017 sample sizes, endorsement rates and the multimodal-instruction caution match the Frontiers text. |
| t12-v-01 | NEW | Hviid et al. 2019 (required): primary Danish cohort, MMR adjusted HR 0.93 (0.85 to 1.02); abstract-only. |
| t12-v-02 | NEW | Tick et al. 2016 twin-study meta-analysis (heritability 64 to 91%): primary counterweight to the refrigerator-mother myth; abstract-only. |
| t12-v-03 | NEW | Livingston, Hargitai & Shah 2025: counter-source for the double empathy account (from a t02 post); abstract-only, conceptual critique. |
| t12-v-04 | NEW | Van der Hallen et al. 2015 meta-analysis (from a t01 post): no overall global-processing deficit, slower global processing; abstract-only; also t01-x-11. |

## Totals

| Verdict | Count |
|---|---:|
| VERIFIED | 20 |
| FIXED | 7 |
| DROPPED | 0 |
| NEW | 4 |
| Entries in the two fragments after this pass | 31 |

Nothing was dropped: no claim was unsupported once the specific wording errors above were corrected.

## Board posts addressed to t12 that the team had missed

Posts from t01, t02, t05, t06 and t08 were not handled in the original dossier. Acted on: t01 (Van der Hallen added as t12-v-04), t02 (Livingston added as t12-v-03; ABA row in dossier 12.1 citing t02's unverified entries), t05 (rewards and praise-ratio rows in 12.1; Deci 1999 abstract checked), t06 (Good Behavior Game and CICO effect-size row citing t06's verified entries), t08 (source-quality flags checked: no t12 entry uses the flagged domain). Not added: the t01 "think in pictures" point (Grandin book chapter, not opened), the CDC 2022 ratio and Fyfe 2026 (not opened), the t07 Boysen companion paper (not readable), and the ABA studies themselves (t02's sources, which this verifier did not open). Details are in dossier section 12.

## Open items for the orchestrator

1. **Tag convention.** For debunking-source entries (for example canon-006, x-01, v-01) the ledger `confidence` tag is the status of the myth, not of the source. The dossier says so and every such entry repeats it in notes, and the brief's definition of `folklore` allows it, but a consumer reading `confidence` alone could misread a strong meta-analysis as "folklore". Confirm this convention before the audit merges the ledger.
2. **Merges at consolidation:** t12-x-09 with t09-canon-032 (Case-Smith 2015); t12-x-12 with t02-canon-002 (Crompton 2020); t12-v-03 with t02-canon-003 (Livingston 2025); t12-v-04 with t01-x-11 (Van der Hallen 2015); t12-x-15 with t07-canon-012 (EEF report).
3. **Unverified at source:** the Lancet notice text, and the full text of every abstract-only entry (Wolraich, Pashler, Schlosser, Taylor, Hviid, Tick, Livingston, Van der Hallen, Sonuga-Barke, Case-Smith, Loomes, Weeks). Their claims are limited to what the abstract or open page shows, and each entry's notes say so.
4. **Refresh dates:** x-03, x-04, x-06 and x-14 are due 2027-01-07. The CDC page may be revised again, so re-open it before quoting; the FDA page is gone from fda.gov.
5. **Other teams' flags** change as their verifiers finish; the statuses in dossier 12.1 are as read on 2026-12-08.
