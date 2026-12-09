# t10 verification report: IEP, 504, and the Law

Verifier: fresh-context agent, 2026-12-08. Files checked: `scout-fragment.json` (16 entries) and `checker-fragment.json` (12 entries), with `dossier.md` and `ASSIGNMENT.md` for context. Both JSON files were rewritten in place and validate with `python3 -m json.tool`. Originals are backed up in `/tmp/verify-t10/orig/`.

**This is not legal advice.** The report says what laws, regulations, court decisions, and agency documents say. Decisions about a child belong to the IEP or 504 team, the family, the district, and counsel.

## How I checked

- **Regulations (34 CFR 300, 104, 99; 28 CFR 35.160):** re-fetched every cited section from the eCFR versioner API (title 34 "up to date as of 2026-12-04"), checked each section's amendment history, and opened the human eCFR page in a real browser for the title check (it loads there, scripted fetchers get a bot check).
- **Federal Register / Congress:** read the full text of 91 FR 79690 (doc 2026-24677) and 91 FR 66840 from the federalregister.gov API; read S.5046, H.Res. 1391 and H.R. 6617 through Congress.gov's own public API and GPO bill text (Congress.gov serves a challenge page to scripts; I used the API rather than work around it).
- **Courts:** Endrew F. slip opinion (supremecourt.gov) and the official bound volume 580 (U.S. cite); Rowley from the Library of Congress U.S. Reports PDF.
- **ed.gov and sites.ed.gov:** these return HTTP 403 to scripted fetchers. I did not spoof anything. I (a) opened every ed.gov page and PDF in a real Chrome session (pages read there; PDFs confirmed to load as PDFs, with a deliberately nonexistent file used as a control that returns "404 — File not found"), and (b) read PDF/page text from Wayback Machine captures of the same official ed.gov URLs. The three documents the scout had read from mirrors (2016 OSERS letter, 2016 OCR 504 guide, OCR ADHD letter) were all re-read from the official files this way, and their official ed.gov URLs are the ones in the ledger.
- **IRIS, SPPO, EdWeek, ASHA:** fetched directly (HTTP 200).
- **Programmatic quote check:** every double-quoted span of 18+ characters in every claim was normalized and searched in the fetched source text (155 spans across 32 entries). All match. Two flagged items were checker artifacts (a dash-plus-line-break normalization, and a nested single-quote inside a double-quote); both confirmed by hand. Quotes in x-01, x-02, x-03, x-04 and x-07 (Chrome-read pages, no saved text) were compared by eye against the page text.

Verdict meanings: **VERIFIED** = nothing substantive wrong (verification notes appended). **FIXED** = something wrong, unsupported or imprecise was corrected in place. **DROPPED** = removed (none). **NEW** = added by me after checking the source; no second reader has checked these.

## Verdicts by entry

### Scout fragment (canon targets)

| id | canon | Verdict | Reason |
|---|---:|---|---|
| t10-canon-025 | 25 | FIXED | IRIS pages read directly; scout's paraphrases mis-cited pages (expectation point is Page 2, four categories Page 4). Claims rewritten with verbatim quotes and correct pages. |
| t10-canon-050 | 50 | VERIFIED | 34 CFR 300.320 quotes verbatim vs eCFR; 300.8(c)(1)/(c)(9) notes confirmed. |
| t10-canon-101 | 50 | FIXED | 300.321 quotes fine; excusal claim omitted agency consent and the (a)(2)-(a)(5) scope; "which general educator attends is a district decision" is not in the regulation, reworded as a reading of the text. |
| t10-canon-102 | 50 | VERIFIED | 300.323 quotes verbatim; cross-reference to the 2016 OSERS letter p. 12 confirmed. |
| t10-canon-103 | 50 | FIXED | 300.324 quotes fine; (a)(4) claim wrongly said "agree in writing to amend"; text says agree not to convene a meeting and instead develop a written document. |
| t10-canon-104 | 50 | VERIFIED | govinfo CFR 2025 vol. 2 Part 300 (168 pp.) opened; quoted text present; edition revised as of 2025-07-01. |
| t10-canon-051 | 51 | VERIFIED | 104.33-104.36 quotes verbatim; 2026 changes (104.35 editorial fix 10/8/2026; Appendix B removed 7/23/2026, 91 FR 46285) confirmed. |
| t10-canon-105 | 51 | FIXED | Switched to official ed.gov URL (old URL redirects), read official file via Wayback, dropped mirror; mitigating-measures eyeglasses wording is p. 7 not p. 6; added the guide's footnote 83 basis. |
| t10-canon-052 | 52 | FIXED | Quotes and slip pages correct; added the reporter citation 580 U.S. 386 (2017) the scout could not source, with U.S. pin cites, from the official bound volume. |
| t10-canon-106 | 52 | VERIFIED | Rowley quotes verbatim at U.S. pp. 192, 200, 201, 204, 206-207; facts and authorship correct. |
| t10-canon-053 | 53 | VERIFIED | 300.114-300.120 and 300.42 quotes verbatim. |
| t10-canon-054 | 54 | VERIFIED | OSEP Q&A 22-02 quotes (A-3, A-5, B-3, F-1) verbatim; 72 questions confirmed; page live; not on the rescission list. |
| t10-canon-055 | 55 | FIXED | Official PDF read via Wayback (not the Minnesota mirror); title corrected (three official names, all documented); "not trained" now "not adequately trained". All five quotes verbatim at pp. 1, 3, 7, 12. |
| t10-canon-056 | 56 | FIXED | Part 99 quotes fine; fifth claim paraphrased 99.33(a)(1) and 99.7(a)(3)(iii) without their conditions, now quoted with the "if the agency has a policy" condition. |
| t10-canon-107 | 56 | VERIFIED | SPPO FAQ, /ferpa note to 99.2 and home-page items (08/26/2026 notices; Dec. 15, 2026 webinar) confirmed. |
| t10-canon-108 | 56 | VERIFIED | 300.622 and 300.623 quotes verbatim. |

### Checker fragment (extras)

| id | Verdict | Reason |
|---|---|---|
| t10-x-01 | FIXED | Press release quotes verbatim (read in Chrome); notes removed an unopened "Forbes commentary" lead; H.Res. 1391 now ledgered from primary text (v-03); agreement read (v-01). |
| t10-x-02 | VERIFIED | "Returning Education to the States" quotes verbatim; 14 partnerships counted; noted the "do not change funding..." sentence sits under the U.S. Territories heading. |
| t10-x-03 | VERIFIED | McMahon letter (June 16, 2026) quotes verbatim. |
| t10-x-04 | VERIFIED | Nov. 18, 2026 release quotes verbatim, including the OSERS "continues to lead" sentence. |
| t10-x-05 | VERIFIED | 91 FR 79690 read in full: 118 documents; OESE/OSERS table is three alternate-assessment-cap memos; OCR-00098 present; none of the five target documents listed; DOJ-ED 91 FR 66840 also checked. |
| t10-x-06 | FIXED | Committee action understated (ordered reported with amendment 7/30, reported 8/4); dropped unverified "tracker" line; 13-9 vote confirmed from Sen. Collins's release; four offices from the CRS summary; House companion H.R. 10232 added. |
| t10-x-07 | FIXED | Anxiety/Depression/Bipolar fact sheets are dated September 2024 (not December); discipline page's only row is labeled May 15, 2012 but its link is the Dec. 2016 OCR restraint letter (new entry v-05). |
| t10-x-08 | FIXED | ADHD letter quotes verbatim at PDF pp. 11, 17, 35, 2; read from official file (not Wrightslaw); dropped unverified "2017 deregulatory review" sentence. |
| t10-x-09 | FIXED | 300.530 and 300.536 quotes verbatim; notes mis-cited the 504 guide (significant change in placement is p. 22, manifestation example p. 23, not pp. 24-25). |
| t10-x-10 | FIXED | Quotes verbatim; the "no later statement" on FBA consent is superseded by the Nov. 2024 OSERS-OESE FBA guidance (v-07); "not required by law" quote was about OSEP resources generally, not UDL/PBIS/MTSS specifically. |
| t10-x-11 | FIXED | Landing-page claims verbatim; added Q15 and Q18 from the Q&A text (the scout had not read the questions). |
| t10-x-12 | FIXED | EdWeek article read in full (not a summary): critics and Congress quotes confirmed; claim 1 reworded to the article's own words ("will move to the Administration on Disabilities"), which differs from the agreement's wording (v-01). |

### New entries added by the verifier

| id | Verdict | What it is and why added |
|---|---|---|
| t10-v-01 | NEW | ED-HHS Interagency Agreement (signed June 15, 2026), the wording the scout never read. |
| t10-v-02 | NEW | ED fact sheet for the HHS special education partnership (grants administration, G5 versus HHS systems, "completely preserve"). |
| t10-v-03 | NEW | H.Res. 1391 text: primary source for the claim that the HHS agreement's legality is disputed (replaces scout's unopened leads). |
| t10-v-04 | NEW | H.R. 6617 Keeping All Students Safe Act: bill status (t06 post). |
| t10-v-05 | NEW | OCR Dec. 28, 2016 Dear Colleague Letter on restraint and seclusion (found behind OCR's mislabeled "2012" link). |
| t10-v-06 | NEW | ED May 2012 Restraint and Seclusion Resource Document (t06 post). |
| t10-v-07 | NEW | OSERS-OESE Nov. 2024 FBA guidance: answers the FBA-consent question left open in the 2022 guide. |
| t10-v-08 | NEW | OSERS-OESE Jan. 16, 2025 Dear Colleague Letter on Inclusive Educational Practices: second source for canon 053 (LRE). |
| t10-v-09 | NEW | 28 CFR 35.160 (ADA Title II effective communication), the legal text behind the ASHA FAQ question from t12. |

## Totals

- Entries in the two original fragments: 28. **13 VERIFIED, 15 FIXED, 0 DROPPED.**
- New entries added: **9** (t10-v-01 to t10-v-09). Fragments now hold 37 entries, all `"verified": true`; the 9 new ones were checked only by the agent that added them.
- Canon coverage: indices 25, 50, 51, 52, 53, 54, 55, 56 all still covered. Nothing was dropped, so no replacement was needed.

## Federal status as verified on 2026-12-08

### Confirmed (with the official source I opened)

- **The regulations did not change.** eCFR title 34 is up to date as of 2026-12-04. None of 34 CFR 300.320, .321, .323, .324, .114-.120, .530, .536, .622, .623 or Part 99 sections 99.3, .7, .30, .31, .33 has been amended since 2016-12-19 (300.115 and 300.324 since 2017-06-30, technical). Part 104: Appendix B removed 2026-07-23 (91 FR 46285) and an editorial correction to 104.35(a) on 2026-10-08; sections 104.33, .34, .36 unchanged. A Federal Register API search found no ED rule or proposed rule citing 34 CFR Part 300 or Part 99 since 2025-01-01, and one for Part 104 (the Appendix B rescission).
- **Federal Register notice 91 FR 79690 (Dec. 4, 2026, doc 2026-24677)** exists as cited: 118 rescinded guidance documents, signed by Secretary McMahon, pages 79690-79702, with the "will no longer rely on these documents" sentence and a closing promise of "additional announcements". The only OSERS-attributed items are three joint OESE-OSERS memoranda on one-percent alternate-assessment-cap waivers (2021-22, 2022-23, 2023-24). The one OCR item touching special education is the 2016 Dear Colleague Letter *Preventing Racial Discrimination in Special Education* [OCR-00098]. The ed.gov Archive of Rescinded Guidance page shows "Showing 1 to 10 of 118 entries".
- **Not on the 91 FR 79690 list (full-text search, zero hits):** the Aug. 1, 2016 OSERS behavior letter; OSEP Q&A 22-02 (July 19, 2022); OSEP guide 22-01; OCR's July 2016 ADHD letter; OCR's Dec. 2016 Section 504 resource guide. Also absent: the Dec. 2016 OCR restraint and seclusion letter, the 2012 ED Resource Document, the Delisle (2013) twice-exceptional letter, the Dec. 2017 Endrew F. Q&A, the Nov. 2024 FBA guidance, and the Jan. 2025 inclusive-practices letter. A separate joint DOJ-ED notice (91 FR 66840, Oct. 23, 2026) made seven joint documents non-enforceable; none concerns IDEA or Section 504 behavior supports.
- **Those documents are still posted.** I opened each in a real browser on 2026-12-08: the 2016 OSERS letter PDF and its IDEA-site landing page ("OSEP Dear Colleague Letter on Supporting Behavior of Students with Disabilities (August 1, 2016)", last modified Oct. 24, 2023); Q&A 22-02 and guide 22-01 landing pages (still tagged "Discipline/Behavioral Supports"); the OCR 504 guide (the old URL redirects to `/sites/ed/files/...`); the OCR ADHD letter (still listed on OCR's Specific Illnesses page with "Know Your Rights: Students with ADHD"); the Delisle letter PDF; the Endrew F. Q&A PDF.
- **ED-HHS interagency agreement.** ED's June 16, 2026 release says "HHS will partner with ED on special education and rehabilitative services." The agreement itself (8 pages, signatures dated June 15, 2026 for HHS Chief Counselor Chris Klomp and ED Chief of Staff Madison Biedermann) says: OSERS' components OSEP and RSA "will partner with HHS"; HHS "commits to carry out the following services in coordination with and at the direction of ED-OSERS," beginning with services "to support the administration of" IDEA Part B, C and D formula and discretionary grant components, and including support for "enforcement, compliance, and monitoring activities" (3.A.1, 3.A.10). ED-OSERS keeps "Resolution of matters requiring the exercise of final and conclusive authority that has been assigned by statute to the Secretary of Education, including making final determinations with respect to any enforcement decisions, programs, policies, practices, personnel decisions" (3.B.15) and the clearance of "non-regulatory guidance, Federal Register notices, budget justifications, and legislation, including circulation to HHS" (3.B.3). Work "will be primarily carried out by personnel detailed from ED to HHS" (Sec. 4); either party may end it on 90 days' agreed written notice (5.C); "This Agreement is not intended to confer any right upon any person" (5.G). The fact sheet adds that the partnership "will completely preserve the independent statutory functions of OSERS" and that FY2026 awards go through ED's G5 system and later awards through HHS's GrantSolutions and Payment Management System.
- **ED's latest statements (Nov. 18, 2026):** OSERS "continues to lead all special education policy, oversight, compliance, and enforcement while HHS contributes administrative capacity and expertise," and IDEA protections "remain completely unchanged." The Secretary's June 16 letter: "No partnership can alter OSERS' or OCR's legal responsibilities."
- **S.5046** (Kaine; Collins and Murkowski original cosponsors; 6 cosponsors in all): introduced 2026-07-21; HELP Committee ordered it reported with an amendment 2026-07-30 (13-9 per Sen. Collins's release) and Sen. Cassidy reported it 2026-08-04; latest action that day: placed on the Senate calendar, No. 541. No floor action; not law. It would bar interagency agreements for OSERS, OPE, OIE and OESE functions. A House companion, H.R. 10232 (Rep. Mannion), was referred to House Education and Workforce on 2026-09-02.
- **The legality is disputed in the legislative record:** H.Res. 1391 (impeaching the Secretary, introduced 2026-06-25, referred to Judiciary, no later action) alleges the June 15, 2026 IDEA/HHS agreement "represents a willful violation of the Department of Education Organization Act." Education Week (June 16) quotes critics saying IDEA is "fundamentally an education law—not a healthcare law."

### Unclear or not established

- **Whether OSERS staff or functions have physically moved, and when.** The agreement says work is "primarily carried out by personnel detailed from ED to HHS"; Education Week says OSEP and RSA "will move to the Administration on Disabilities" and gives no date; a "Sept. 10, 2026" staff start date seen in search snippets was not confirmed by any page I opened.
- **Whether any court has ruled on the June 2026 agreements.** I found none. Secondary reports describe a consolidated suit (New York v. McMahon, D. Mass. No. 1:25-cv-10601) in which plaintiffs amended their complaint to challenge interagency agreements; I did not open the docket, and GovInfo holds only the May 22, 2025 preliminary-injunction opinion.
- **Whether this administration endorses, plans to rescind, or has quietly retired the 2016 OSERS letter, the 2022 OSEP Q&A and guide, or the OCR 504/ADHD documents.** No page says. Signals pointing both ways: the IDEA site's Topic Areas page now lists six topics with no Discipline topic (the documents still carry that tag), OCR's FAPE page lists no Policy Guidance, and the 91 FR 79690 notice promises more rescissions; against that, all are still posted and unlisted. OCR's Discipline, Restraint, and Seclusion page labels its single row "May 15, 2012" but links the Dec. 2016 OCR letter.
- **The IDEA statute itself.** Neither the scout nor I checked for 2025-2026 amendments to the statute (20 U.S.C. 1400 et seq.); I checked regulations and pending bills only.
- **Whether the House ten-bill package and the Senate "Less Bureaucracy, Better Education Framework" mentioned in ED's Nov. 18 release exist as described.** Not looked up.
- **Practical effect of the OCR-DOJ agreement on Section 504 complaint handling.** ED says enforcement continues "without interruption"; Education Week reports staffing details undecided. Not verifiable from the documents.
- **Row-by-row scan of the ed.gov rescinded-guidance page.** The page's pager could not be driven reliably, so the absence findings rest on the Federal Register notice text (which has the same 118-document count).

## Board posts addressed to t10 and what I did

| From | Post | Disposition |
|---|---|---|
| t01 | CDC ADDM case definition (school eligibility vs clinical diagnosis) | No legal claim to verify; not ledgered here. |
| t02 | ASAN restraint pages 403; P&A pointers | ASAN pages unopened and unverified leads; nothing added. |
| t03 | AAP 2019 on ADHD, 504 and OHI | Legal side handled in the dossier; I confirmed 300.8(c)(9) text. AAP guideline not evaluated here. |
| t04 (x2) | Accommodation evidence thin; DRC from IEP goals | Handled in the dossier (obligation does not depend on effectiveness evidence; 300.320(a)(4) "peer-reviewed research to the extent practicable" verified). |
| t06 (x3) | 2012 Restraint and Seclusion Resource Document; H.R. 6617; 300.530 reply; CRDC 2023-24 numbers | The dossier missed the first two. Added v-06 (2012 document), v-04 (H.R. 6617) and v-05 (OCR 2016 letter found while checking x-07). 300.530 text re-verified (x-09). The CRDC first-look figures belong to t06 and were not opened. |
| t08 | NCAEP COMPASS | Not a legal source; no action. |
| t09 | Delisle letter live status | Live status confirmed: the sites.ed.gov PDF loads as a PDF in a real browser, and 91 FR 79690 has no "Delisle", "twice", or "13-008520" hit. I did not read the letter; t09 owns its content. |
| t11 (x3) | Regs read; Endrew Q&A Q15/Q18; IRIS IEP module | Q15 and Q18 read from the official Q&A and added to x-11. IRIS IEP module is t11's source; not checked. |
| t12 (x3) | ASHA FC/RPM FAQ legal statements; England SEND code; reply | ASHA's "implement the IEP as written" is consistent with 34 CFR 300.17(d) and 300.323(c)(2), but IDEA also lets parent and agency amend an IEP without a meeting (300.324(a)(4)); ASHA's Title II "primary consideration" language matches 28 CFR 35.160(b)(2) (v-09). England's SEND Code is outside this theme; not checked. |

## Things the orchestrator should know

1. **Confidence tag convention for law.** The brief does not say how to tag statutes and regulations. t10 uses `evidence-based` (primary legal text, explained in each entry's notes), t11 does the same, and t06 uses `practitioner` for its official entries. This needs one rule before merge; I left t10's convention as is.
2. **ed.gov cannot be scripted.** Anyone re-checking ed.gov links later should use a real browser; the Wayback captures I used are of the official URLs and are cited in each entry's notes.
3. **Three entries that matter most for teacher-facing text:** canon-102 (the district must make the IEP accessible and tell each responsible teacher their duties, 300.323(d)); canon-105 (OCR says the regular teacher "is responsible for implementing" aids and changes the teacher can implement, p. 24, OCR's reading and non-binding); and canon-103 (regular education teacher takes part "to the extent appropriate" in writing and reviewing the IEP, 300.324(a)(3), (b)(3)). No federal regulation assigns progress-data collection to a general educator; the IEP's own "how progress will be measured" description does.
4. **The new `t10-v-` entries were checked only by me.** They carry `"verified": true` because every quote was matched to the opened source, but they have had no independent second reader.
5. No file outside `.raw/research/teams/t10-law-iep-504/` and `/tmp/verify-t10/` was changed; nothing was installed, no git was run, no file was deleted, and no board posts were written.
