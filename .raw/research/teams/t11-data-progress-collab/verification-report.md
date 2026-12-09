# t11 verification report (Data, Progress Monitoring, and Team Collaboration)

Verifier: fresh-context pass, 2026-12-08. Files checked: `scout-fragment.json` (24 entries), `checker-fragment.json` (12 entries originally), `dossier.md` (context only, not edited). Files changed: both fragments only. Originals are saved at `/tmp/verify-t11/backup/`. Both fragments pass `python3 -m json.tool`, and a schema check against the brief (required keys, source_type and confidence values, 2-5 claims, evergreen/refresh_due rules, unique ids, canon coverage) found no errors.

## Totals

| Verdict | Count |
|---|---:|
| VERIFIED (claims and metadata correct; only verifier notes appended) | 17 |
| FIXED (wrong or unsupported content corrected in place) | 19 |
| DROPPED | 0 |
| NEW (t11-v-01 to t11-v-06, added from board posts) | 6 |
| Total entries now | 42 |

All 42 entries now carry `"verified": true`. Canon coverage is unchanged: 057 (4 entries), 058 (5), 059 (8), 060 (4), 068 (3). Nothing was dropped, so no replacements were needed.

How verdicts were assigned: VERIFIED means every claim, quote, number and bibliographic field matched the source. FIXED means I changed a claim, a title, a confidence tag or a statement in the notes because it was wrong or not supported by what the source says. A few VERIFIED entries also gained a verified claim or a verified annotation (marked "+").

## How sources were checked

- Full page or PDF text read through curl (HTTP 200): all IRIS pages, NCII pages and the NCII academic and behavior IEP goal PDFs, Pearson, Understood, the Supreme Court slip opinion, the AFIRM packet, the OSEP practice guide, NICE CG170, the CDC ADHD classroom page.
- Journal articles: SAGE, Wiley, Taylor & Francis, Elsevier and Springer pages return HTTP 403 or bot walls to scripted requests, so I did not use them. Every DOI was confirmed to resolve at doi.org (HTTP 302 to the publisher) and bibliographic data were checked on Crossref (`api.crossref.org/works/<doi>`). Abstracts came from Crossref, the ERIC API, PubMed E-utilities (Chafouleas 2010 and Iznardo 2020), and the Semantic Scholar API (King-Sears 2021, where Crossref and ERIC had no abstract). Every journal entry is therefore abstract only, as the ledger notes say.
- ED's Endrew F. Q&A: sites.ed.gov returned HTTP 403, so I read the Internet Archive copy of the same PDF (510,560 bytes, 9 pages).
- eCFR: the public page redirects scripted requests to a bot-check page (`unblock.federalregister.gov`). I read the section text from the eCFR versioner API (date 2026-12-01, requested with gzip as the API requires).
- PMC (Smart et al. 2026) showed a reCAPTCHA page; I used Europe PMC's abstract instead. Requests used plain curl or a labelled script user agent; no browser user agent was spoofed and no block was worked around.
- Automated check: every double-quoted phrase in every claim was matched against the downloaded source texts. All matched verbatim (the one nested-quote case, Endrew F. p. 14, was checked by hand).

## Entry table

### Scout fragment

| id | verdict | reason |
|---|---|---|
| t11-canon-001 | FIXED | Bibliographic data and verbatim quote confirmed on the Crossref abstract. Confidence changed evidence-based to practitioner (the abstract describes a background article, not a controlled study; same basis as the DBR review papers). Removed an unsupported list of skill areas; fixed the odd quote location. |
| t11-canon-002 | FIXED | Claim 1 misplaced standards: page HTML shows decision rules under Growth and benchmarks/rates of improvement under Usability. Quotes verbatim; added their location. |
| t11-canon-003 | FIXED | Abstract matches. Removed the inference that collecting scores alone was not the active ingredient and an unsupported K-12 population; "tied to" changed to "associated with". |
| t11-canon-004 | FIXED | 21 studies, 96 effect sizes, .70 all correct. Notes said later DBI effects were "about .24 to .38"; the sources give .31 to .38. Removed a definition of the intervention that is not in the abstract. |
| t11-canon-005 | VERIFIED | NCII pages re-read: both quotes and the "collect and graph" quote are verbatim, five steps match the flowchart, "Who needs DBI?" matches. |
| t11-canon-006 | FIXED | 14 studies, 57 effect sizes, g = .37 and .38 correct. Removed an unsupported statement that the studies were delivered with researcher or specialist support. |
| t11-canon-007 | VERIFIED | 26 studies, g = 0.86 (teachers) and 0.31 (students, CI .19 to .42), I-squared 83.74 and 61.38 all match. |
| t11-canon-008 | VERIFIED | IRIS page 3 text matches all three paraphrases. The note that IRIS blocks curl is outdated and was updated. |
| t11-canon-009 | VERIFIED | IRIS page 4 matches all four paraphrases (six weeks or six points, four-point method, trend line, 6-8 and up to 12 weeks). |
| t11-canon-010 | FIXED | Quote verbatim, authors and venue correct. Removed "elementary emphasis" (not in the abstract) and softened "developers". |
| t11-canon-011 | FIXED | Quote verbatim (ERIC abstract). Replaced the inference that the review shows DBR as "still under development"; softened "developer". |
| t11-canon-012 | FIXED | PubMed abstract matches (4 raters, 7 students). Claim 4 now carries the abstract's hedge "may be the best choice"; the same-person gloss is flagged as the verifier's reading. |
| t11-canon-013 | FIXED | 20 cases, A-B design, five metrics match. The acceptability gloss is now flagged as an inference. |
| t11-canon-014 | FIXED | Paraphrases match the IRIS page. Removed an unverified statement about a companion activity's 5-15 second intervals (the page says 15-20 seconds is common and intervals should be no longer than three minutes). Added a fifth claim (consistent rater; use in check-in/check-out). |
| t11-canon-015 | VERIFIED | 14 articles, 40 cases, moderators and conclusion match the ERIC abstract. |
| t11-canon-016 | FIXED | Abstract matches. Title expanded to the published form; added an ERIC search note for DBR with autism (zero records). |
| t11-canon-017 | VERIFIED | IRIS landing page and page 1: 3 hours, Endrew F., free no-login option, IEP parts and not-a-replacement note all match. |
| t11-canon-018 | VERIFIED | IRIS page 7 matches all four paraphrases. |
| t11-canon-019 | VERIFIED + | IRIS page 9 matches all four paraphrases. Added a fifth claim (plans should not be cumbersome) and a tension note (unit test scores listed as objective measures vs NCII). |
| t11-canon-020 | VERIFIED | ERIC abstract matches; "problems with measurability" is verbatim. |
| t11-canon-021 | FIXED | Pearson page matches (ISBN, 18 Sept 2020, table of contents, 400 references). The "8th edition, 2017" detail could not be confirmed and was removed from the title and notes. |
| t11-canon-022 | FIXED | Quote verbatim. Removed the unsupported statement that the authors originated the six-approach framework. |
| t11-canon-023 | VERIFIED | Six models, one-teach-one-observe passage and byline match; page metadata dated 2020-03-09; no Friend or Cook attribution on the page. |
| t11-canon-024 | VERIFIED | PubMed abstract matches every number (7 studies, 272 participants, age 7.9, g = 0.36 and 1.05, I-squared 93.53). |

### Checker fragment

| id | verdict | reason |
|---|---|---|
| t11-x-01 | VERIFIED | Chart rows (DBR-SIS K-5 and 6-8, momentary time sampling), "April 2026", the quote and the overview statements (voluntary, not ranked, gather a team) all confirmed. |
| t11-x-02 | FIXED | 171 and 102 documents and the quote are correct. Removed an unsupported "K-12" population statement. |
| t11-x-03 | VERIFIED | PDF text: four steps, baseline options, both formulas, verbatim sentence in Q&A 3, goal line in Q&A 6. |
| t11-x-04 | VERIFIED + | PDF text matches all five claims. t02's neurodiversity review quotes were checked against the PDF and added to the notes. |
| t11-x-05 | VERIFIED | Quotes verbatim; slip pages 11 and 14 correct; Endrew F. was diagnosed with autism at age two. |
| t11-x-06 | FIXED | Quotes verbatim (Q&A 15 and 18). The "previous rate of progress" sentence is in Q&A 12, not Q&A 11. Removed an unverifiable mirror-copy statement. |
| t11-x-07 | FIXED | All four quotes verbatim. The notes said the public eCFR URL returned HTTP 200; it actually redirects scripted requests to a bot-check page, so text was read from the eCFR API. |
| t11-x-08 | VERIFIED + | 6 of 89 matches. Added the publisher abstract's effect-size range (0.24 to 0.95) and mean (0.40). |
| t11-x-09 | FIXED | g = 0.47, 26 studies, 3,714 students, comparison with special education settings all confirmed. Removed the unsupported "mostly non-randomized". |
| t11-x-10 | VERIFIED | g = 0.11 (CI .035 to .184), 128 found, 52 excluded, 76 analyzed, 280 effect sizes, trained vs untrained same effect, preconditions did not explain variation. |
| t11-x-11 | FIXED | Abstract matches claims 1 and 2. Claim 3 rewritten to what the abstract says (the attached inference was removed). |
| t11-x-12 | FIXED | 31 teachers, 24 schools, 9 districts, about 20% and nearly 17% confirmed. Removed "paperwork load varied by setting" and an unsupported "data from about 2009". |

### New entries (added from board posts)

| id | verdict | reason |
|---|---|---|
| t11-v-01 | NEW | Moore et al. 2018 (Review of Education): 28 RCTs, daily report card median g = 0.62 with range 0.13 to 1.62, "some promise". The t03 post called it a "pooled median"; the abstract reports a median of study effect sizes. |
| t11-v-02 | NEW | Maggin et al. 2015: Check-In/Check-Out judged evidence-based on single-case studies but group studies showed no demonstrated effects; tagged contested. |
| t11-v-03 | NEW | Ivy et al. 2017: six token-economy components; only 18 of 96 articles gave complete replicable descriptions. A reporting finding, not an effectiveness finding. |
| t11-v-04 | NEW | NICE CG170 recommendation 1.4.9: systematic measure of the target behaviour before and after the intervention, consistent across home and school. Tagged practitioner (evidence reviews behind it not opened). |
| t11-v-05 | NEW | OSEP practice guide on opportunities to respond: teacher self-monitoring routine (record 15+ minutes, code a 5-minute sample, graph weekly). Data about instruction, not student progress. |
| t11-v-06 | NEW | AFIRM visual supports packet: planning checklist asks for baseline data, monitoring checklist records support level and time on task. Practitioner forms with no reliability or validity data in the pages read. |

## Requested checks

**Co-teaching effect sizes.** Confirmed from the abstracts. King-Sears et al. 2021: 26 studies, 3,714 students with disabilities, g = 0.47 for co-taught classes compared with special education settings (not compared with a single gen ed teacher). Vembye, Weiss and Hamilton Bhat 2024: 76 studies analyzed after excluding 52 for critical risk of bias, 280 effect sizes, mean g = 0.11 (95% CI .035 to .184) against single-taught controls, with students described only as primary and secondary, not as students with disabilities. The two numbers are not comparable: different comparison groups and different populations. The authors of Vembye call 0.11 "moderate"; by usual conventions it is small, and the entry says so. Murawski and Swanson 2001 found 6 of 89 usable studies; the publisher abstract gives their effect sizes as 0.24 to 0.95 with a mean of 0.40 (now in x-08). Losinski et al. 2019 (cited in x-09's notes) is confirmed on ERIC: nine articles, secondary students, no significant effect.

**IRIS paraphrases.** None of the IRIS entries (008, 009, 014, 017, 018, 019) presents quoted text; every claim is prefixed "Paraphrase:". I re-read each page in full and every paraphrase is accurate.

**Confidence and freshness.** Tags follow the brief after the canon-001 change. Law (SCOTUS, eCFR) is tagged official and evidence-based, matching how team t10 tags the same sources. Freshness is consistent with the brief; the IRIS IEP module and the NCII IEP guides use the earlier 2027-01-07 date because they restate federal law, which is a defensible choice.

## Board posts addressed to t11

| From | Post | Disposition |
|---|---|---|
| t01 | Smart et al. 2026 (112 studies, 226,314 participants) | Verified from the Europe PMC abstract (PMC itself showed a reCAPTCHA). Not added: it concerns research reporting, and t01-x-09 already holds it. The "44 items (48.9%)" detail is not in the abstract and was not verified. |
| t02 | Neurodiversity review of the NCII behavior IEP guide | Quotes checked against the PDF and added to the notes of t11-x-04. |
| t03 | Daily report card, CDC page, Moore 2018 | Moore 2018 verified and added as t11-v-01. The CDC page was re-read (updated 21 October 2026): it says behavioral classroom management "uses a reward system or a daily report card"; mentioned in v-01's notes, not a separate entry (t03-canon-023 holds it). |
| t04 | Iznardo 2020 | Already in the ledger as t11-canon-024, now verified. |
| t05 | Ivy 2017 token economy; Caldarella praise ratios | Ivy verified and added as t11-v-03. Caldarella (t05-canon-118 and -218) not opened; left with t05. |
| t06 | CICO and Maggin 2015 | Maggin verified and added as t11-v-02. Hawken et al. 2020 not opened. |
| t07 | OTR practice guide, teacher self-monitoring | Verified and added as t11-v-05. |
| t08 | AFIRM packets | Visual supports packet verified and added as t11-v-06; the other packets the post mentions were not opened. |
| t10 | Regulations confirmed; 300.320(a)(3) assigns no data collection to a gen ed teacher | Confirmed in the 300.320 text read through the eCFR API; 300.321(a)(2), 300.323(d) and 300.324(a)(3) also confirmed. The OCR 2016 Section 504 guide (p. 24) could not be opened (ED server 403) and was not added. |
| t12 | NICE CG170 1.4.9; SEND Code paras 6.44 to 6.55 | NICE verified and added as t11-v-04. The SEND Code was not opened (England-specific, held by t12-x-14). |
| t12 | Acted on t11's post (myth registry cites t11-x-02, x-08, x-09, x-10) | All four ids are kept and verified, so those references stay valid. |

## Follow-ups for the orchestrator

1. `dossier.md` was not edited and now disagrees with the ledger in places: it repeats "g about .24 to .38" (should be .31 to .38); describes Friend and Cook's "8th ed. 2017" (not confirmed); says the IRIS case page and a companion activity give different interval lengths (the activity was not confirmed); and its classroom move "do not stop at collecting scores" for canon-003 is a reasonable reading but not something that abstract states. The dossier's per-source notes for canon-001 do not mention a confidence tag, but the ledger entry is now practitioner, so any roll-up that counts it as controlled evidence for CBM should use canon-003 and canon-004 instead.
2. Duplicate sources across teams: t11-x-05 and t11-x-07 repeat t10-canon-052 and t10-canon-050; t11-v-01, -02, -03, -05, -06 repeat t03-canon-007, t06-canon-114, t05-canon-418, t07-canon-004, t08-canon-001. The t11 versions carry data-collection framing; dedupe by URL if the merge requires it.
3. Not confirmed anywhere: OCR 2016 504 guide p. 24; Hawken et al. 2020; Caldarella 2019 and 2020; SEND Code 6.44 to 6.55; Partin et al. 2010 (cited by the OTR guide); the "44 of items (48.9%)" figure in Smart 2026.
4. Gaps stand: an ERIC title and abstract search found no DBR studies with autism (zero records, not exhaustive); no source addresses CBM ceiling effects for high-ability or twice-exceptional students; no gen ed K-8 data-burden study was found.
