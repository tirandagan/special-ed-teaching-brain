# t02 Verification Report (fresh-context verifier)

Date: 2026-12-08. Scope: `scout-fragment.json` (20 entries) and `checker-fragment.json` (12 entries) in this folder, plus 5 new entries (`t02-v-01` to `t02-v-05`) from board posts addressed to t02. All 37 entries are now `"verified": true`. Both files pass `python3 -m json.tool` and a schema check (enums, 2-5 claims, freshness fields, unique ids, canon coverage). Originals are backed up in `/tmp/verify-t02/backup/`.

## Verdict table

Verdicts: VERIFIED = checked and left unchanged in substance; FIXED = corrected in place; NEW = added from a board post after verification; DROPPED = none.

| Entry id | Verdict | Reason |
|---|---|---|
| t02-canon-001 | FIXED | claim 0 reworded to stay within the abstract; unsupported 'largely about adults' removed |
| t02-canon-002 | VERIFIED | Europe PMC full text matches design, N, matching, quotes, limits |
| t02-canon-003 | FIXED | 'jingle-jangle problem' corrected to 'fallacy' as in the abstract; claim tied to abstract wording |
| t02-canon-004 | FIXED | notes: unsupported 'presumed average or above' replaced by the authors' stated limit |
| t02-canon-005 | VERIFIED | abstract matches all claims; bibliographic data match Crossref/PubMed |
| t02-canon-006 | VERIFIED | Europe PMC full text matches triads, ages, schools, quotes |
| t02-canon-007 | VERIFIED | abstract matches N, percentages, quotes; cross-sectional caveat stated |
| t02-canon-008 | FIXED | notes overstated what the authors said about 'more testing'; replaced with their wording |
| t02-canon-009 | FIXED | notes updated: sample (n = 23) and procedure found in the Crossref abstract; 'distinct' claim now hedged as the authors hedge it |
| t02-canon-010 | FIXED | claim 3 conflated interests with predictable access and omitted that the 'must be avoided' practices come from autistic adults' accounts; reworded with section locations |
| t02-canon-011 | VERIFIED | abstract and objections described in Leadbitter text match |
| t02-canon-012 | FIXED | source_type primary -> market (publisher blurb is not the author's book); claims already limited to the description |
| t02-canon-013 | VERIFIED | quotes verbatim in Everand preview of the updated edition's introduction; edition caveat already stated |
| t02-canon-014 | FIXED | page title punctuation corrected; source_type practitioner -> market (university news item per brief mapping) |
| t02-canon-015 | FIXED | removed speculative 'typo for four' from notes |
| t02-canon-016 | FIXED | removed unsupported 'single-case style' design label from notes |
| t02-canon-017 | FIXED | notes said full text was silent on harmful stims; it is not. Added claim so the entry is not read as 'all stims are fine' |
| t02-canon-018 | FIXED | section labels corrected; ABA sentence given with ASAN's surrounding context so the critique is stated fairly; confidence practitioner -> contested (carries one side of the ABA dispute) |
| t02-canon-019 | FIXED | claim 1 attributed the report's narration to the participant; reworded; confidence practitioner -> contested (one side of the ABA dispute) |
| t02-canon-020 | FIXED | live page is 403 to scripted access; notes now state quotes were confirmed on a same-day Wayback snapshot |
| t02-x-01 | VERIFIED | Crossref abstract matches survey N, quotes, caveats; contested tag fits |
| t02-x-02 | FIXED | claim 1 wrongly said the research should be 'led' by non-analysts (paper: evaluators and authors other than behavior analysts); claim 4 quote capitalisation/section fixed |
| t02-x-03 | VERIFIED | BACB Ethics Code PDF text matches every quote and standard number |
| t02-x-04 | FIXED | notes called the design 'interviews'; the abstract says phenomenological qualitative study without naming the method |
| t02-x-05 | FIXED | claim 3 said authors 'accept as real' the listed criticisms; the Conclusion lists them as criticisms and says to listen 'whether we agree or not' |
| t02-x-06 | FIXED | effectiveness claims now state the preschool population in the claims, not only the notes |
| t02-x-07 | FIXED | notes asserted a specific explanation (unblinded parents vs blinded raters) that neither abstract states; replaced |
| t02-x-08 | VERIFIED | Crossref abstract and Europe PMC full text match design, N, themes, quotes |
| t02-x-09 | VERIFIED | Europe PMC full text matches N, ages, setting, quotes, limits |
| t02-x-10 | VERIFIED | Europe PMC full text matches N, ages, statistics, quotes, caveats |
| t02-x-11 | VERIFIED | Europe PMC full text matches Study 1 and Study 3 samples and quotes; related Sasson & Morrison paper confirmed via Crossref/PubMed |
| t02-x-12 | VERIFIED | abstract matches pooled figures and caveats; abstract-only status stated |
| t02-v-01 | NEW | Autism CRC guideline posted by t12; Rec 11/14/21 and GPP 27.6/28.2/29.2 plus scope checked in the PDF |
| t02-v-02 | NEW | Phung 2021 posted by t09; fills the school-age gap for burnout/meltdown/shutdown (canon 034); checked in PMC full text |
| t02-v-03 | NEW | Pavlopoulou 2025 posted by t09; only autism+ADHD lived-experience source; checked in PMC full text |
| t02-v-04 | NEW | Perrelet 2025 posted by t08; counts and consultation composition checked in PMC full text |
| t02-v-05 | NEW | Social Stories 10.4 criteria posted by t08; opened and quotes checked in the PDF |

## Totals

- Entries checked in the two fragments: 32
- VERIFIED: 13
- FIXED: 19
- DROPPED: 0
- NEW (t02-v-NN): 5
- Canon coverage after verification: 032 (3 entries), 033 (4), 034 (3), 035 (3), 036 (6), 077 (3). Nothing was dropped, so no canon_index was left empty.

## How each source was checked

- Every DOI was run through doi.org and Crossref (title, authors, volume/issue/pages, print and online dates all matched). Publishers that return 403 to scripted access (SAGE, Wiley, Taylor & Francis, APA, Emerald, ASHA) were not worked around; text came from Europe PMC (full text for open-access papers, abstract otherwise), PubMed/Crossref abstracts, or OpenAlex. Each entry's notes now end with a "VERIFIER" line naming the route used.
- Every double-quoted string in every claim was machine-matched against the source text I downloaded (full text where available), then the few misses were checked by hand (they were PDF line-wrap or column artefacts, not wrong quotes).
- Sample sizes, ages, settings, designs, and author limits stated in the notes were spot-checked against Methods, Results and Discussion text for each full-text source.

## Access limits and what stays abstract-only

- Abstract-only (full text not opened): Milton 2012 (OpenAlex + Crossref; T&F 403, Kent repository not retried), Livingston 2025, Cook 2021, Higgins 2021 (Crossref and lay abstracts), Prizant & Duchan 1981, Carr & Durand 1985, Kupferstein 2018 (Crossref abstract; Emerald 403; no Europe PMC record), Anderson 2023, Sandbank 2020, Maïano 2016.
- Prizant book: only the NetGalley publisher description and the Everand preview of the updated edition's introduction were read. No claim goes beyond them. The NetGalley entry's source_type is now `market` (promotional copy, not the author's book).
- ASAN: "What We Believe" and the 2017 Greater Boston PDF opened live (200). "About Autism" returned 403 to curl and to WebFetch; its quotes were confirmed on a Wayback Machine snapshot of the same URL dated 2026-12-08, and the notes say so. The ASAN restraint/seclusion and intervention-ethics briefs mentioned in the dossier were not opened by me either.

## What changed, by type

- Overstatements or unsupported detail removed: Hull notes ("presumed average or above"), Milton ("largely about adults"), Prizant & Duchan ("typo for four"), Carr & Durand ("single-case style"), Anderson ("interviews"), Sandbank notes (an explanation neither abstract gives), Raymaker ("needs more testing").
- ABA debate fairness: Mathur et al. no longer "accept as real" the listed criticisms (they list them and say to listen "whether we agree with the criticisms or not"); Leaf et al.'s call for research now says what the paper says (evaluators and authors other than behavior analysts, plus collaboration with other fields and autistic people) and quotes the punishment passage with its section; ASAN's ABA sentence is now given with its surrounding context (helpful therapies listed, "therapies with the same goals") and correct section names.
- ABA effectiveness population: Eckes et al. claims now say preschool-age children (mean intake age 2.2-5.5 years) in the claims themselves; Sandbank already stated ages 0-8.
- Contested tags: `t02-canon-018` (ASAN position page) and `t02-canon-019` (Greater Boston report) changed from practitioner to contested because they carry one side of the ABA dispute. `t02-x-03` (BACB code) and `t02-x-05` (Mathur) stay practitioner: they state what a code requires or propose untested guidance and make no effectiveness or harm claim.
- Source types changed to follow the brief's mapping: `t02-canon-012` (publisher blurb) primary to market; `t02-canon-014` (Brown University news Q&A) practitioner to market.
- Balance added: Kapp 2019 had no claim saying participants also described self-harming stims they did not want; one claim added so the entry is not read as "all stims are fine".
- Language: all claims use identity-first, non-pathologising wording; every deficit or disorder term that remains sits inside a verbatim quote or a source title.

## Board posts addressed to t02 (read all 12 files in `.raw/research/board/`)

Posts the team had already handled by cross-reference and I left alone: t01 terminology (Taboas, Czech, monotropism), t03 movement-as-regulation, t06 restraint and clip-chart request, t11 NCII behavior IEP guide (dossier review note), t05 Jaswal and Wood/Wong (ledgered by t05).

Posts the team cited but never opened or ledgered in t02; I opened each source, checked the claims, and added them:

| New id | Source | Posted by | Why it matters for t02 |
|---|---|---|---|
| t02-v-01 | Autism CRC national guideline 2022 (Rec 11, 14, 21; GPP 27.6, 28.2, 29.2; teachers out of scope) | t12 | Neurodiversity-affirming practice guideline used in the dossier but missing from the ledger (canon 035) |
| t02-v-02 | Phung et al. 2021, autistic youth on burnout, inertia, meltdown, shutdown | t09 | School-age evidence for canon 034, which had adults only |
| t02-v-03 | Pavlopoulou et al. 2025, adolescents with ADHD, autism or both | t09 | The only lived-experience source here with ADHD participants |
| t02-v-04 | Perrelet et al. 2025, systematic review of 233 inclusion studies with lived-experience consultation | t08 | Inclusion vs integration; the consultation was 18 mixed stakeholders, only 4 young autistic adults (t08's note said "including young autistic adults") |
| t02-v-05 | Social Stories 10.4 Criteria (developers' document) | t08 | "Social impairments are always shared" parallels double empathy; a practice standard, not evidence |

Posts about other teams' sources that I did not duplicate: t05's PRT guide and Stanford PRT page (t05 ledgered them).

## Open items for the dossier (not edited; outside my write scope)

`dossier.md` still says: all entries are unverified; Hull's sample is "presumed average or above"; Mathur "accepts as real" several criticisms; the ASAN ABA sentence without its context; `t02-canon-012/014` as primary/practitioner types; ASAN entries as practitioner. It also cites the Autism CRC guideline and the t08/t09 sources by cross-reference; they now have t02 ledger ids (t02-v-01 to t02-v-05). The orchestrator or the scout should update those lines.

## Remaining caveats a reader should know

- The double empathy idea stays contested: Crompton 2020 is one adult lab study (n = 72), Milton 2012 is an essay, and Livingston 2025 cautions against applying it. None involves children.
- No source in this ledger tests a teaching method with high-ability autistic K-8 students in general education; most evidence is adult or adolescent self-report.
- ABA effectiveness evidence here (Eckes, Sandbank) concerns preschool-age children, graded low quality or null under strict bias control. The harm and response sources (Kupferstein, Anderson, Leaf, BACB, Mathur) are self-selected surveys, small qualitative studies, commentary, an ethics code, and untested guidance.
