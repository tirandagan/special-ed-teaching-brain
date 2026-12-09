# t04 verification report (fresh-context verifier)

Date: 2026-12-08. Scope: `scout-fragment.json` (19 entries) and `checker-fragment.json` (12 entries), plus every post on `.raw/research/board/` addressed to t04. I did not write the entries and re-checked each against the source, not against the dossier.

## How each entry was checked

- Bibliographic data: Crossref record for every DOI (title, authors, venue, volume, issue, pages, date); PubMed esearch by DOI to confirm each PMID cited in the notes; NCBI ID converter to confirm each PMC ID cited in the notes. Every entry's DOI/PMID/PMC pairing matched except where noted below.
- Claims and numbers: PubMed or ERIC abstract opened for every journal entry and compared line by line against the claims. Full text was opened where a claim or quote depends on it: PMC4788789 (STP), PMC4167345 (Pfiffner & Haack), PMC4209597 (HOPS 2012), PMC4757442 (Gaastra), PMC12318974 (Yegencik), the full 40-page ED guide PDF (FDLP link), the WWC study page, the Google Books page, Open Library, and the NICE NG87 page.
- Quotes: all 24 double-quoted passages in claims were machine-compared against the opened texts. 22 matched; the other two (t04-canon-008 Key Points sentence, t04-v-02 final sentence) were confirmed verbatim by hand in the PMC XML and the ERIC abstract.
- Publisher blocks: the team recorded 403s from publisher pages; I tested one publisher DOI (Taylor & Francis), which only redirected, and did not try to work around any block. Publisher-only articles were confirmed through Crossref, PubMed, ERIC and PMC instead, as stated in each entry's `VERIFIER` note. ed.gov returns 403 to scripts; the FDLP permanent link served the PDF.
- Downloads and scratch files are under `/tmp/verify-t04/`; the original fragments are saved at `/tmp/verify-t04/backup/`.

## Results by entry

| id | verdict | reason |
|---|---|---|
| t04-canon-001 | FIXED | claims 4-5 tightened to what abstract and WWC page state; WWC counts and setting confirmed; unexplained 33/30 vs 32/28 gap no longer attributed to exclusions |
| t04-canon-002 | VERIFIED | abstract and all three full-text quotes confirmed in PMC4788789 |
| t04-canon-003 | VERIFIED | PubMed abstract matches all claims; DRC correctly not claimed |
| t04-canon-004 | FIXED | claim 3 trimmed to the abstract wording (dropped inferred "not uniform across classrooms"); metadata and counts confirmed |
| t04-canon-005 | VERIFIED | description-only entry; blurb quote, K-8 label, ISBN, pages confirmed in Google Books and Open Library; makes no procedure claims |
| t04-canon-006 | VERIFIED | PubMed abstract and quoted phrase match |
| t04-canon-007 | FIXED | claim 3 no longer says "response-cost style component" (abstract names only negative consequences) |
| t04-canon-008 | VERIFIED | Key Points quote, DRC quotes, response cost and generalization statement confirmed in PMC full text |
| t04-canon-009 | FIXED | claim 3 inference ("gap reflects design quality rather than failure") rephrased to what the abstract states |
| t04-canon-010 | FIXED | claim 3 no longer asserts the study was designed to test overjustification |
| t04-canon-011 | VERIFIED | full PDF read; all quotes and page numbers confirmed |
| t04-canon-012 | FIXED | a Crossref DOI exists (10.1080/02796015.2012.12087514), so the URL now uses it; all claims confirmed in PubMed and PMC full text |
| t04-canon-013 | VERIFIED | structured abstract matches all four claims |
| t04-canon-014 | VERIFIED | structured abstract matches all numbers and arms |
| t04-canon-015 | VERIFIED | PubMed abstract matches counts, effect sizes and quote |
| t04-canon-016 | VERIFIED | PubMed abstract matches all three claims |
| t04-canon-017 | FIXED | claim 2 said "limited generalization"; abstract only says critique focused on generalization and diversity |
| t04-canon-018 | VERIFIED | ERIC abstract matches all effect sizes and counts |
| t04-canon-019 | VERIFIED | ERIC abstract matches |
| t04-x-01 | VERIFIED | PubMed abstract and PMC full text match; quote verbatim |
| t04-x-02 | FIXED | claim 2 now explains that d = -0.20 means less disruption; all numbers match PubMed |
| t04-x-03 | FIXED | notes said behavioral interventions were "not WWC-evidence-based"; abstract only omits them; claims match ERIC |
| t04-x-04 | FIXED | all four claims match; added full-text-verified primary-vs-secondary claim and corrected methods in notes |
| t04-x-05 | VERIFIED | PubMed abstract matches all statistics; internal conflict in abstract correctly flagged |
| t04-x-06 | VERIFIED | ERIC abstract matches all claims; Mixon 2018 lead confirmed |
| t04-x-07 | VERIFIED | PubMed abstract matches |
| t04-x-08 | FIXED | claim 4 inference ("may nudge teachers toward more praise") removed from claim; abstract wording used |
| t04-x-09 | FIXED | setting statement in notes was not supported by the abstract; numbers and claims match |
| t04-x-10 | FIXED | claims confirmed with no percentages; notes corrected (79% male refers to the 255 who started; blinding not stated; PMC ID is embargoed) and the 37%/61% conflict documented with sources |
| t04-x-11 | VERIFIED | PubMed abstract matches counts and verbatim quote |
| t04-x-12 | VERIFIED | ERIC abstract matches; all three lead citations confirmed |
| t04-v-01 | NEW | verified from board post; opened and checked: Crossref publisher abstract (t03 post) |
| t04-v-02 | NEW | verified from board post; opened and checked: ERIC EJ1141302 abstract (t05 post) |
| t04-v-03 | NEW | verified from board post; opened and checked: PubMed abstract (t05 post) |
| t04-v-04 | NEW | verified from board post; opened and checked: PubMed abstract (t03 post) |
| t04-v-05 | NEW | verified from board post; opened and checked: NICE NG87 page text (t12 post) |

## Totals

- Entries reviewed: 31 (19 scout, 12 checker).
- VERIFIED (unchanged claims, `verified` set true): 18
- FIXED (corrected in place, `verified` set true): 13
- DROPPED: 0
- NEW entries added from board posts (all opened and checked, `verified` true): 5 (`t04-v-01` to `t04-v-05`)
- Final ledger: 36 entries (19 scout, 17 checker), all `verified: true`. Both files pass `python3 -m json.tool`; a schema pass found no problems (required keys, enums, 2-5 claims, freshness fields, unique ids).

## Canon coverage after verification

006: 4 entries (t04-canon-001 to -004). 007: 6 (t04-canon-005 to -010). 064: 1 (t04-canon-011). 067: 3 (t04-canon-012 to -014). 074: 3 (t04-canon-015 to -017). 075: 2 (t04-canon-018, -019). Nothing was dropped, so no canon target needed a replacement.

## Flagged items

1. **JAMA Pediatrics trial (t04-x-10).** No claim contains a percentage. The PubMed abstract says medication and behavioral therapy cut rule-breaking "by 37% (RR 0.63) and 61% (RR 0.39), respectively", i.e. 37% medication, 61% behavior. PsyPost (Nov 19, 2026) and News-Medical (Nov 13, 2026) both report the reverse (37% behavioral intervention, 61% stimulant medication), and PsyPost's raw means (5.74 baseline, 3.96 behavior alone, 2.75 medication alone, 1.27 both) fit the press ordering. I could not read the full text (JAMA is subscription; the PMC record is embargoed, release date 2027-11-13), so I cannot say which is right. Do not quote either figure or any medication-versus-behavior comparison until the full text is read. Corrections made: 79% male refers to the 255 who started, not the 280 enrolled; the abstract does not say medication was blinded (it says placebo); the Guilford Press royalty disclosure is confirmed in the PubMed conflict-of-interest statement. The accommodation findings in the claims (no evidence any accommodation improved behavior or academics; summer-program classrooms, K-6) match the abstract.
2. **Pfiffner book (t04-canon-005).** Kept as VERIFIED for what it claims, which is only the publisher description: the "research-based, classroom-tested strategies" phrase, K-8 label, topic list, ISBN, 176 pages and 2011 date are confirmed on Google Books and Open Library (and a 1996 first edition exists, OL552698M). Neither the team nor I read the book, so the entry supports no statement about token economies, points or response cost. The concept note for canon 007 should cite t04-canon-006 to -010 for procedures and obtain the book before citing page-level content.
3. **HOPS 2012 (t04-canon-012).** The notes said Crossref had no DOI; a bibliographic search finds 10.1080/02796015.2012.12087514 with matching title, volume, issue and pages. The URL now uses it and the PMC copy stays in the notes.
4. **Single-case versus randomized effect sizes.** Confirmed in the sources: single-case effects (2.20, 3.08, 3.78) versus RCT-based effects (d about 0.2 to 0.4 in Veenman 2018 and Yegencik 2025; between-group 0.18 not significant in DuPaul 2012). The tags are defensible; the notes already warn against quoting the single-case numbers.
5. **Population limits confirmed.** Every source is ADHD or general behavior problems; none tests autistic students. Gaastra 2016 (t04-x-01) required teacher-delivered interventions with no parental involvement, so a home-reward daily report card is probably outside its pooled results. Fabiano 2010 involved special-education placements with consultant support, not unsupported gen ed teachers.

## Board posts addressed to t04

| from | post | action |
|---|---|---|
| t03 | Yegencik 2025, primary stronger than secondary, unblinded assessors | Already t04-x-04; confirmed in full text (assessors aware of group in 20 included studies; academic skills QM = 5.48, p = 0.01); added as claim 5 and notes |
| t03 | Moore 2018 RCT review, DRC median g = 0.62 | Verified in Crossref abstract; added as `t04-v-01` |
| t03 | Kofler 2016 movement/executive demand; Graziano fidget spinners | Kofler verified on PubMed and Crossref; added as `t04-v-04`. Graziano (J Atten Disord 24(1), PMID 29676193) confirmed as a lead in t04-x-12's notes; not re-entered because t09 already ledgered it |
| t05 | Soares 2016, Regnier 2022 (fading), Kim 2022 | Soares verified on ERIC, added as `t04-v-02`; Regnier verified on PubMed, added as `t04-v-03` with the caveat that the abstract names no population or setting; Kim already `t04-x-07`. The "only two true fading studies" and Ivy 2017 "19% of 96 articles" figures were not in anything I opened, so they were not used |
| t06 | Good Behavior Game is not an ADHD attention intervention | No action; nothing in t04 presents it as one |
| t07 | DuPaul 1998 peer tutoring; OTR rate folklore | Not opened by me; t07 holds it (t07-x-20). t04 makes no per-minute OTR claim |
| t08 | Reid, Trout & Schartz 2005 self-regulation meta-analysis | Not opened by me; t08 holds it (t08-canon-017). The Pyle 2018 dissertation (ERIC ED585581) is confirmed as the lead already described in t04 notes |
| t09 | Graziano 2020 | Covered above |
| t10 | Plan-listed supports bind regardless of evidence | Consistent with t04-x-10 and t04-x-11 notes; no change |
| t11 | Iznardo 2020 | Already `t04-x-05` |
| t12 | NICE NG87 environmental modifications; Cortese 2015 | NICE verified (the definition sits in "Terms used in this guideline" within the Recommendations chapter; the separate chapter URL 404s); added as `t04-v-05`, practitioner, UK guidance. Cortese 2015 is cognitive training, not a classroom intervention; not added |

## Items for the orchestrator (dossier is stale in these places; I did not edit it)

- `dossier.md` header says all `verified` flags are false and counts 19 + 12 entries; it is now 19 + 17, all verified.
- Section 5 says no source tested response cost against reward in a classroom. That still holds for ADHD gen ed, but Soares 2016 (`t04-v-02`) now reports no difference with or without response cost across single-case token studies, and McGoey & DuPaul 2000 (ERIC EJ614400, four preschoolers with ADHD, a lead only) found both effective with teachers preferring response cost.
- Section 8's gap on fading is partly addressed by Regnier 2022 (`t04-v-03`), but that review is not classroom- or ADHD-specific.
- Section 8's PsyPost note should add that News-Medical reports the same reversed attribution and that the discrepancy is unresolved without the full text.
- HOPS 2012 now has a DOI (see item 3).
