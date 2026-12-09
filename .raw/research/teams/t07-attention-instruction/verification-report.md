# t07 Verification Report (fresh-context verifier)

Date: 2026-12-08. Scope: `scout-fragment.json` (20 entries) and `checker-fragment.json` (32 entries), plus board posts addressed to t07.
Files changed: both fragments (fixes, `"verified": true` on every remaining entry, 8 new entries appended to the checker fragment) and this report. Both fragments pass `python3 -m json.tool`. A structural audit (required fields, valid `source_type` and `confidence`, 2-5 claims per entry, `evergreen`/`refresh_due` consistency, unique ids, `canon_index` consistency) found no errors. Original fragments are backed up in `/tmp/verify-t07/backup/`.

## Totals

| Verdict | Count |
|---|---:|
| VERIFIED (no change needed) | 27 |
| FIXED (corrected in place, then verified) | 25 |
| DROPPED (whole entry removed) | 0 |
| NEW (board posts, added as `t07-v-NN`, verified) | 8 |
| Entries now in the two fragments | 60 (scout 20, checker 40) |

Canon coverage after edits: 20, 21, 22, 23, 24, 65 and 66 each still have at least one entry. No canon target was left empty, and nothing was dropped at entry level. Several claims were removed or reworded at claim level (listed under "Claim-level removals").

## How each source was checked

- **Bibliographic data (title, authors, venue, volume, pages, year):** Crossref for all 36 DOI entries (every one resolved to the same title, authors, venue, volume, pages and year); PubMed for the three JABA papers; the ERIC API for every ERIC id cited. All matched, apart from the issues listed in the table below.
- **Abstract-supported claims:** compared line by line with the ERIC or PubMed abstract (not the team's paraphrase). Where support is abstract-only, the entry's notes say so.
- **Full texts actually read:** NCII OTR practice guide (PDF), Rosenshine 2012 (AFT PDF, page-by-page), Archer & Hughes ch. 1 (Guilford excerpt), WWC SRSD intervention report (PDF), WWC math practice guide (PDF), EEF SEND guidance (DERA PDF), IRIS OTR page, HLP home/16/18 pages, CAST home and Research Evidence pages, NAS monotropism page, Reid, Hagaman & Graham 2014 (ERIC PDF).
- **Blocked or unreachable:** publisher pages for most journal DOIs return HTTP 403 to scripts (confirmed through Crossref, PubMed or ERIC instead; no user-agent spoofing or other workaround). The live EEF page returned HTTP 403 to curl and to a separate web-fetch tool (including the alternate slug), so the DERA copy stays as the URL. The APA page for the Graham et al. 2012 correction (DOI 10.1037/a0029939) also returned 403. `eric.ed.gov` pages would not connect with curl but opened with the web-fetch tool, and the ERIC API served every record.

## Entry table: scout fragment

| Id | Verdict | Reason |
|---|---|---|
| t07-canon-001 | VERIFIED | Gardner, Heward & Grossi 1994 confirmed in PubMed 16795826 and Crossref: 14x responses, all 22 students higher on next-day and 2-week tests, ABAB. Single classroom, so practitioner is right. |
| t07-canon-002 | VERIFIED | Heward 2003 confirmed (Crossref, ERIC EJ662775); the four assumptions, the 10 ideas and the five listed notions match the abstract. |
| t07-canon-003 | FIXED | Dropped a claim that described later reviews (belongs to x-01/x-17). Split the finding into two claims. Removed the unverified "special classes" and "small" (the abstract gives neither setting nor size). |
| t07-canon-004 | FIXED | Full PDF read: both quotes, p. 4/5/7/8 locations and the 15-minute / 5-minute / weekly self-monitoring steps are correct. Moved the team's "so any per-minute target is a working benchmark" out of the claim into labeled notes. |
| t07-canon-005 | VERIFIED | Rosenshine 2012 read page by page: three sources (p. 12), 23 vs 11 minutes (p. 14), "start together, on a signal" (p. 15), 82% vs 73% and "about 80 percent" (p. 17) all verbatim; no mention of autism or ADHD. |
| t07-canon-006 | VERIFIED | Ch. 1 excerpt: 16 elements, six teaching functions, elements 11 and 14, both quotes, "not exhaustive", Direct Instruction vs curriculum design all confirmed. (Guilford lists Nov 2010 release dates; copyright 2011 matches the title.) |
| t07-canon-007 | VERIFIED | Hughes et al. 2017: Crossref and ERIC EJ1150825; the "not a unitary intervention" quote is verbatim. |
| t07-canon-008 | FIXED | HLP count, domain names, 2017 origin and "meant for ALL educators" confirmed. HLP 15-18 are labeled "(Instruction)" on the HLP pages, and HLP 15's page title is "Provide Scaffolded Supports", so claim 4 was rewritten to match. The team's "most relevant to attention" judgment moved to notes. |
| t07-canon-009 | FIXED | Quotes and the 20 meta-analyses / 500+ studies / 72% / 19% figures confirmed as the HLP 16 page states them. The notes wrongly said the page cites Archer & Hughes 2011 and Hughes et al. 2017; those citations are on the HLP 18 page. Notes corrected. |
| t07-canon-010 | VERIFIED | All three quotes, the HLP 13/15/17 link and "good evidence ... when paired" are on the HLP 18 page; "leg up" sits in the page's opening description. |
| t07-canon-011 | VERIFIED | Nelson et al. 2022 confirmed (Crossref; ERIC EJ1350502); all three claims match the abstract. |
| t07-canon-012 | FIXED | Every quote, the five recommendations, five strategies, "relatively strong evidence" and ages 5-16 / CEDAR confirmed in the PDF. The archive is DERA (UCL IOE), not the UK Government Web Archive. The live EEF page returns 403, so DERA stays. Claim 3's inference ("so teachers should ask...") replaced with the report's own "assess, plan, do, review" recommendation. |
| t07-canon-013 | FIXED | Release date, guideline numbering (7-9 / 1-3 / 4-6), consideration names and both quotes confirmed. Claim 4 (independent reviews find evidence "limited or mixed") is team synthesis, not CAST's statement, so it moved to notes. |
| t07-canon-014 | FIXED | The three categories and the quotes are verbatim. Claim 4 said the page "lists research consideration by consideration"; it actually links to per-consideration pages. Rewritten, with the "no outcome trials" observation labeled as the team's. |
| t07-canon-015 | VERIFIED | WWC SRSD report: 10 studies, 43 children aged 7-16, 9 studies / 3 teams / 37 cases / 88% (15/17), math below threshold, six stages, 3x per week for 20-60 minutes (p. 3), free thinkSRSD materials, developer-authored studies all confirmed. |
| t07-canon-016 | FIXED | Every effect size matches the ERIC and OpenAlex abstracts. A published correction exists (J. Educ. Psych. 104(4), p. 896) that I could not open (APA 403), so notes now flag that the numbers should be confirmed against it before quoting. |
| t07-canon-017 | VERIFIED | Harris, Graham & Mason 2006 confirmed (Crossref; ERIC EJ746817); claims match the abstract. |
| t07-canon-018 | VERIFIED | Mason, Harris & Graham 2011 confirmed; quote verbatim. `practitioner` source_type is defensible (teacher-facing overview by the model's developers). |
| t07-canon-019 | FIXED | Table 1 shows all six recommendations at Strong; 43 / 32 / 11 studies and 6,990 students / 490 schools confirmed; class-wide classes excluded. Added the missing location (p. 1) for the second quote. |
| t07-canon-020 | VERIFIED | Gersten et al. 2009 confirmed (Crossref; ERIC EJ879421); 42 studies, effect range 0.21-1.56 and the two non-significant components match the abstract. |

## Entry table: checker fragment

| Id | Verdict | Reason |
|---|---|---|
| t07-x-01 | FIXED | MacSuga-Gage & Simonsen 2015 matches ERIC EJ1070193. The inference "'more OTRs' is not one single intervention" moved from claim 2 to labeled notes. NCII statement about the population confirmed. |
| t07-x-02 | FIXED | Matches ERIC EJ1071771. The inference "should not be assumed to translate into achievement gains in the short term" moved out of claim 2. |
| t07-x-03 | VERIFIED | Ennis et al. 2017 matches ERIC EJ1157923 exactly (10 SCD studies, 5 meeting the 80% weighted criterion, 20+ participants). Evidence-based tag follows the review's own CEC-standards conclusion; small base already noted. |
| t07-x-04 | FIXED | Claim 1 described Randolph 2007's results, which Marsh et al.'s abstract does not report; rewritten to describe the update. Randolph findings kept in notes (verified in EJ804308). Removed the unverified phrase "mostly single-case and small group studies". |
| t07-x-05 | FIXED | Capp 2017 matches ERIC EJ1147229. The "so process benefits are not the same as proven achievement gains" tail moved to notes; the abstract's own sentence is now quoted. |
| t07-x-06 | FIXED | Boysen 2024 quote verbatim (ERIC EJ1444707). The "not proof that UDL practices harm learning" caveat is the team's, now in notes; claim 3 restated as the author's conclusion. |
| t07-x-07 | VERIFIED | Al-Azawei et al. 2016 matches ERIC EJ1104867 (12 papers, 11 positive, two online, mostly USA, more research needed). Title variant "Papers" vs "Journals" is cosmetic. |
| t07-x-08 | FIXED | Brown et al. 2013 matches ERIC EJ999904; quote verbatim. The inference "text content matters, not only reading level" moved out of claim 3. |
| t07-x-09 | FIXED | Zhang et al. 2023 matches ERIC EJ1361852. The inference about choice of outcome measure moved out of claim 3. |
| t07-x-10 | VERIFIED | Asaro-Saddler et al. 2021 matches ERIC EJ1296263; independence caveat already stated. |
| t07-x-11 | FIXED | Reid, Hagaman & Graham 2014: the ERIC record (opened via web-fetch) gives vol. 12(1), 21-42, so the volume the earlier draft dropped was right. Full text shows 11 articles / 12 studies, all single-subject multiple-baseline, grades 2-12, nearly all in public schools. Notes corrected ("mostly single-case" became "all"); the "evidence for other genres is thin" tail moved out of claim 3. |
| t07-x-12 | VERIFIED | Sanders et al. 2019 matches ERIC EJ1221106; the "only 2 studies met all CEC quality indicators" statement is accurate. |
| t07-x-13 | VERIFIED | Stockard et al. 2018 matches ERIC EJ1185486. White 1988 detail in notes confirmed in EJ403959 (25 studies, none favoring comparison groups, 53% significant). |
| t07-x-14 | FIXED | Sterling-Turner & Jordan 2007 matches ERIC EJ774057; "scant" is verbatim. Added the missing quote location. |
| t07-x-15 | VERIFIED | Tobin 1987 matches ERIC EJ371356. |
| t07-x-16 | VERIFIED | Newman et al. 2007 matches ERIC EJ760895. |
| t07-x-17 | VERIFIED | Van Camp et al. 2020 matches ERIC EJ1278746; entry reports only what the abstract states and says no effect sizes were visible. |
| t07-x-18 | VERIFIED | Bondy & Tincani 2018 matches ERIC EJ1179141 (two autistic students plus one with ID). |
| t07-x-19 | FIXED | Kamps et al. 1994 matches PubMed 8188563. Added a caveat that "high-functioning" does not confirm the absence of intellectual disability. |
| t07-x-20 | FIXED | DuPaul et al. 1998 matches PubMed 9891395. The "so engagement gains were more consistent than academic gains" tail moved out of claim 3. |
| t07-x-21 | VERIFIED | IRIS page 6 read: both quotes, "15-25 questions" for five minutes, dry-erase boards and A/B/C/D cards all present. |
| t07-x-22 | FIXED | Ok et al. 2017 matches ERIC EJ1135477. The inference "hard to tell which UDL element drove any effect" moved out of claim 3. |
| t07-x-23 | VERIFIED | Almeqdad et al. 2023 matches ERIC EJ1393594; the appraisal is already labeled as the checker's. |
| t07-x-24 | VERIFIED | Asaro-Saddler 2016 matches ERIC EJ1110902 (11 studies, 27 participants). Notes on the 2010, 2012 and 2014 studies confirmed in ERIC (EJ898543, EJ1001639, EJ1016616, including "implemented with fidelity" by special education teachers). |
| t07-x-25 | FIXED | Cihak & Ayres 2010 matches ERIC EJ886521, but the abstract is internally inconsistent: it says three students, then reports results for 2+1+1 = four participants. Claims and notes now say so. Claim 3 now uses the authors' own wording. Dettmer 2000 and Knight 2015 notes confirmed. |
| t07-x-26 | FIXED | Ingram & Elliott 2016 matches ERIC EJ1089516; quote verbatim. Added the quote location. |
| t07-x-27 | FIXED | Kalyuga 2007 matches ERIC EJ785056. Removed the unverified assertion that the reviewed work is "largely laboratory and higher-education based"; the labeled inference stays. |
| t07-x-28 | VERIFIED | Alfieri et al. 2011 matches ERIC EJ933606; both effect sizes and CIs exact. |
| t07-x-29 | VERIFIED | Randi et al. 2010 matches ERIC EJ891275; both quotes verbatim. |
| t07-x-30 | VERIFIED | Kern & Clemens 2007 matches ERIC EJ761949; quote verbatim. |
| t07-x-31 | VERIFIED | Gulboy 2023 matches ERIC EJ1378639 (8 studies, 21 participants, Tau-U 0.86). |
| t07-x-32 | FIXED | Sutherland, Wehby & Yoder 2002 matches ERIC EJ643073. Removed the unverified "special-class" label; the abstract says "20 classrooms for students with EBD" only. |

## New entries from board posts addressed to t07

Every source below was already ledgered by its home team. I checked each one independently (Crossref plus PubMed, ERIC or the publisher page) before adding it here, and wrote claims only from what the abstract or page states.

| Id | Verdict | Source and board post | What was verified, and any correction to the post |
|---|---|---|---|
| t07-v-01 | NEW | Radhakrishnan et al. 2026, 2e autistic learners review (t09) | Crossref metadata and deposited abstract: 51 studies, 3 2e-specific, wide IQ ranges, effective programmes structured/explicit/scaffolded. Publisher page is 403; abstract only. Tagged practitioner because the authors call the evidence fragmented. |
| t07-v-02 | NEW | Schoenen et al. fidget meta-analysis (t04) | ERIC EJ1496244: 10 studies, 509 participants, g = -0.014. Added that a same-group single-case meta-analysis (10 studies, 59 students) found a positive effect, so the evidence is mixed across designs. The abstract reports no ADHD subgroup. |
| t07-v-03 | NEW | Fabiano et al. 2026 JAMA Pediatrics (t04) | PubMed 43023970. Correction to the post: the accommodation tested was "frequent breaks during tasks" plus the option to stand, not "movement breaks". Summer treatment program, K-6, crossover RCT. Medication results deliberately not summarized. |
| t07-v-04 | NEW | Patall, Cooper & Robinson 2008 (t05) | PubMed 18298272: 41 studies; choice effect larger for instructionally irrelevant choices and 2-4 choices. Reeve & Cheon 2021 (also in the t05 post) was confirmed (ERIC EJ1285712) but not added: it is an autonomy-supportive-teaching review that belongs to t05. |
| t07-v-05 | NEW | White et al. 2025 (t02) | PubMed 40567122: 16 autistic adolescents in Australia, qualitative. The post's "first author autistic" detail is not in the abstract and was not claimed. |
| t07-v-06 | NEW | NAS monotropism page (t01) | Page opened (the posted /advice-and-guidance/ URL redirects to /learn/knowledge-hub/). Correction to the post: only "reduce unnecessary sensory input, avoid forced multitasking, allow time for transitions" is on the page; "warn before switching" and "make the whole task clear when chunking" are not, so they are not claimed. The ERP preprint remark was not checked. |
| t07-v-07 | NEW | Pashler et al. 2008, learning styles (t12) | PubMed 26162104: quotes verbatim; tagged folklore for the matching claim. |
| t07-v-08 | NEW | Cole et al. 2024 (t03) | PubMed 38990684: n = 309, WM + organization account for 100% / 80.6% of the achievement / performance gaps. Correlational only; the post's other items (time perception meta-analysis, training consensus statement) were not part of this source and were not checked. |

Posts to t07 that needed no ledger action: t08 ("Thanks", no source to verify) and t09's second post (a thank-you that repeats t09-x-12, covered by t07-v-01). t12's merge note about t12-x-15 vs t07-canon-012 (same EEF report) is consistent with what I found; its quoted line "diagnoses provide general, not specific, indicators for teaching and learning" is verbatim in the PDF.

## Claim-level removals and relabeling

These were not whole-entry drops. The wording below was removed from `claims` and, where useful, kept in `notes` as labeled team inference.

- t07-canon-003: claim about later reviews (belongs to other entries); unverified "special classes" and "small".
- t07-canon-013: claim that independent reviews find the evidence "limited or mixed" (team synthesis).
- t07-canon-014: "lists research consideration by consideration".
- t07-canon-004, x-01, x-02, x-05, x-06, x-08, x-09, x-11, x-20, x-22: "so ..." inference tails turned into labeled notes.
- t07-x-04: Randolph 2007 results (attributed to the wrong abstract); "mostly single-case and small group studies".
- t07-x-27, x-32, x-25: unverified assertions removed or corrected (see table).

## Open flags (not resolvable from here)

1. **Graham et al. 2012 correction (t07-canon-016):** what the published correction changes is unknown. The numbers match the ERIC and OpenAlex abstracts, but confirm them against the correction before quoting.
2. **Cihak & Ayres 2010 participant count (t07-x-25):** the abstract says three students but reports four outcomes; the full text was not read.
3. **EEF live URL (t07-canon-012):** still 403 to scripted access. The DERA copy is the 2020 PDF and carries the same content; a human with a browser can check whether the live page has been updated.
4. **Confidence tags, borderline but left as the team set them:** t07-x-03 (precorrection, 5 qualifying single-case studies, authors' own weighted criterion), t07-x-24 and t07-x-10 (ASD-SRSD syntheses of ~27 participants, many from one author group, tagged evidence-based) versus t07-x-11 (ADHD-SRSD review of the same size, tagged practitioner). The tags are defensible under the brief's rules; they are not harmonized because that is an editorial call.
5. **Not tested with the target population:** no t07 source tests scaffolded or explicit instruction with high-ability autistic students in K-8 general education; t07-v-01 shows only 3 of 51 2e-autism intervention studies were designed for them.
