# Research Brief: Special Ed Teaching Brain (all teams read this first)

> **Status: completed 2026-12-08.** This is the shared assignment given to the 12 topic research teams and the market team; its questions are the task, not open items. The findings are in `teams/<team>/dossier.md`, each team's sources were re-checked in `teams/<team>/verification-report.md`, and the verified entries are in `references/source-ledger.json` (459 entries). The teacher-facing answers to the owner's questions are the 78 concept notes in `assets/template-brain/wiki/concepts/`.

Date: 2026-12-08. You are one of 24 research agents in 12 two-agent teams. Each team has a SCOUT and a CHECKER.
The orchestrator (Claude) coordinates, relays between teams, and merges your output into the brain.

## What the brain is for

A knowledge base for **general education teachers in K-8 inclusion classrooms** who teach:
- autistic students without intellectual disability (the profile once called "Asperger's", now DSM-5-TR autism with lower support needs),
- students with ADHD,
- students with both, and twice-exceptional (gifted + disability) students.

The owner's core questions (every team should help answer the ones that touch its theme):
1. Which teaching methods do high-ability autistic students respond to best, and why?
2. How do you get and hold the attention of autistic and ADHD students in a general education classroom?
3. What ADHD issues show up in class, and which classroom interventions address them?
4. How do you balance incentives with intrinsic motivation instead of carrot-and-stick control, for behavior AND academics?
5. How should that change from early elementary through middle school?
6. What is a gen ed teacher responsible for under an IEP or 504 plan, and what progress data can they realistically collect?

Full spec: `specs/special-ed-teaching-brain.yaml`. Canon seed stubs: `references/canon/NNN-*.md` (index NNN = canon_index).

## Your files (write ONLY inside these paths)

- `.raw/research/teams/<team>/scout-fragment.json` (scout) or `checker-fragment.json` (checker): ledger entries, a JSON array.
- `.raw/research/teams/<team>/scout-dossier.md` or `checker-dossier.md`: findings for teachers (see Dossier below).
- `.raw/research/teams/<team>/review-of-scout.md` / `review-of-checker.md`: cross-check reports (phase B).
- `.raw/research/board/<agent-name>.md`: your posts to other teams (append only to YOUR OWN board file).

Do NOT edit any other file in the repo. Do not install anything, do not run git, do not delete files.

## Ledger entry schema (strict; the audit rejects bad entries)

```json
{
  "id": "t05-canon-008",
  "canon_index": 8,
  "team": "t05",
  "title": "Extrinsic rewards and intrinsic motivation: A meta-analytic review, Deci, Koestner & Ryan, Psychological Bulletin 125(6), 1999",
  "url": "https://doi.org/10.1037/0033-2909.125.6.627",
  "source_type": "primary",
  "retrieved": "2026-12-08",
  "evergreen": true,
  "confidence": "contested",
  "claims": [
    "Concrete, checkable claim this source supports, written for a teacher. One idea per claim.",
    "Second claim..."
  ],
  "notes": "Authors, year, venue, DOI/ISBN. POPULATION studied (autism / ADHD / co-occurring / general / ID), AGE BAND, SETTING (clinic, special class, gen ed), DESIGN (RCT, single-case, meta-analysis, guideline, law, practitioner book), BOUNDARY CONDITIONS, and any lived-experience or emerging-evidence annotation. Say if you only saw the abstract.",
  "verified": false
}
```

Rules:
- `id`: `<team>-canon-<NNN>` for canon targets, `<team>-x-<NN>` for extra sources. Unique.
- `canon_index`: only on entries that fulfil a canon target from your ASSIGNMENT. Omit otherwise.
- `url`: a real, resolving URL you actually opened. Prefer DOI (`https://doi.org/...`), official .gov/.edu pages, eCFR, publisher pages, PubMed/PMC. **Never invent a URL, DOI, page number, or quote.** If you cannot find it, say so in your dossier instead.
- `source_type` must be one of: `official`, `primary`, `government`, `regulator`, `standards-body`, `authority` (primary types) or `practitioner`, `supporting`, `market` (secondary). Mapping:
  - peer-reviewed study, meta-analysis, systematic review, original author's book -> `primary`
  - statute, regulation (eCFR), court decision -> `official`; federal agency guidance (ED, OSEP, OCR, CDC) -> `government`
  - clinical/practice guideline bodies (AAP, NICE, ASHA, APA DSM) -> `standards-body`; clearinghouses and national centers (WWC, NCAEP, NCII, IRIS, AFIRM, Center on PBIS, CAST, EEF, Autism CRC) -> `authority`
  - advocacy orgs, teacher-practitioner resources -> `practitioner`; news/magazines -> `market`
- `retrieved`: `2026-12-08`.
- Freshness: landmark studies, meta-analyses, books, court decisions -> `"evergreen": true` (no refresh_due).
  Clearinghouses, guidelines, CDC/advocacy pages -> `"refresh_due": "2027-03-08"`.
  Federal law, regulations, OSEP/OCR guidance, and anything about current federal administration -> `"refresh_due": "2027-01-07"`.
- `confidence` must be exactly one of: `evidence-based`, `practitioner`, `contested`, `folklore`.
  - evidence-based: replicated controlled evidence or a systematic review/meta-analysis/guideline built on it.
  - practitioner: expert or field consensus, books, single studies, or lived experience without controlled evidence.
  - contested: real evidence on more than one side, or a construct/practice under active dispute (e.g. ABA debate, PDA, Zones of Regulation, overjustification for ADHD, weighted vests).
  - folklore: popular claim that is unsupported or debunked (state the debunking source in notes).
- `claims`: 2-5 per source. Plain-language paraphrase is the default. If a claim contains quoted words they must be verbatim from the source, in double quotes, with a location (page, section, or paragraph). Prefix paraphrases of contested material with "Paraphrase:" only if it could be mistaken for a quote.
- Valid JSON only (double quotes, no trailing commas, no comments). Validate with `python3 -m json.tool <file>` before you finish.

## Dossier (markdown, for the teacher-facing notes that come next)

For each source and for your theme overall:
- **What it says** (key findings, effect sizes or numbers only if you saw them in the source)
- **What it does NOT prove** (population, age, setting, design limits; is it about high-ability autistic K-8 students in gen ed, or something else?)
- **Classroom moves** a gen ed teacher could actually use, each tagged `[evidence-based|practitioner|contested|folklore]`
- **Autism vs ADHD vs both**: say which population each finding applies to; do not generalize across them without evidence
- **Motivation balance** (where relevant): what the source implies about rewards, praise, choice, natural consequences, punishment, and fading
- **Tensions** with other sources (name them)
- **Answers** to any of the 6 owner questions your theme touches, with source ids

## Collaboration protocol (you are a team, and the 12 teams are a network)

- Phase A (now): SCOUT covers the canon targets in the team ASSIGNMENT. CHECKER, in parallel, hunts the EXTRA sources listed in the ASSIGNMENT: recent (2018-2026) systematic reviews/meta-analyses, second sources for high-stakes claims, and counter-evidence. Peek at your teammate's files as they grow to avoid duplicating sources.
- Board: when you find something another team should know (a source that belongs to their theme, a contradiction, a debunking, a better review), append a short post to YOUR OWN `.raw/research/board/<agent-name>.md`:
  `- [to: t03] <one line> (source: <url>)`. Before finishing each phase, read every file in `.raw/research/board/` and act on posts addressed to your team.
- Phase B (the orchestrator will tell you when): each teammate independently re-opens every URL in the OTHER teammate's fragment, checks the URL resolves, the title/authors/year are right, each claim is actually supported, quotes are verbatim, and the confidence tag is defensible. Write the review file, then fix entries in YOUR OWN fragment only; post requested fixes for your teammate's fragment in the review file. Set `"verified": true` only on entries a teammate has checked.
- When you finish a phase, end your reply with one line: `PHASE <A|B> DONE: <n> entries, <n> board posts`.

## Hard rules for this domain

- No diagnosis, medication advice, or legal advice in claims or dossiers. Describe what sources say; route those decisions to clinicians, families, IEP/504 teams.
- Never include student-identifying data.
- Neurodiversity-affirming language: do not frame harmless traits (stimming, avoiding eye contact, intense interests) as targets for elimination. Report contested ABA/compliance critiques fairly, with sources on both sides.
- Prefer primary and official sources. Practitioner sources are fine but must be tagged as such.
- When evidence was studied on a different population (clinic, preschool, intellectual disability, adults), say so explicitly.
