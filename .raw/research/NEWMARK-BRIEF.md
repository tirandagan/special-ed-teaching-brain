# Research Brief: Newmark School and its founder's framework (team t14)

> **Status: answered and verified on 2026-12-08.** This file is the assignment given to the research worker; the questions below are the task, not open items. The full answers are in [`teams/t14-newmark/dossier.md`](teams/t14-newmark/dossier.md), every source was re-checked in [`teams/t14-newmark/verification-report.md`](teams/t14-newmark/verification-report.md) (17 entries: 8 verified as written, 9 corrected, 0 dropped), and the entries `t14-x-01` to `t14-x-17` are in `references/source-ledger.json`. The brain uses Newmark as a labeled practitioner case example in 10 concept notes (search the vault for "Case Example: Newmark School").
>
> **Short answers (verified):**
> 1. **The school:** Newmark K-8 School and Newmark High School ("Newmark Education"), state-approved private not-for-profit schools at one campus in Scotch Plains, NJ. Students ages 5-21 are placed by their home districts; classes have 10-12 students with a certified teacher and a paraprofessional. Founded in 2001 by Dr. Regina M. Peter and Cynthia Allman, the co-executive directors (t14-x-01, t14-x-02, t14-x-07, t14-x-16, t14-x-17).
> 2. **The founders' publications:** no published paper, chapter, book, or conference paper by either founder on a framework for educating neurodiverse students was found in ERIC, Crossref, OpenAlex, PubMed, or Google Scholar, by the researcher or by the independent verifier. The only scholarly item is a 1998 Seton Hall dissertation by Regina Marie Peter on emotionally disturbed students' perceptions of teacher effectiveness; that this author is the Newmark co-founder is probable from name and institution but not stated by any source (t14-x-15).
> 3. **The framework:** no named framework with defined components exists in any source opened. The school describes "a unique teaching model" built on structure, relationship connections, a school-wide point-based behavior system, student self-assessment and goal setting, counseling with a social-thinking curriculum, and mindfulness (t14-x-01, t14-x-03 to t14-x-06, t14-x-12).
> 4. **The evidence:** no outcome study of the Newmark model was found. Two peer-reviewed studies were run at the school, both testing outside programs rather than the model and neither authored by a founder: an 8-week mindfulness pre-post study with 27 autistic students ages 10-17 (Juliano et al., 2020; t14-x-13) and a virtual-reality job-interview pilot trial with 14 autistic students ages 16-19 (Genova et al., 2021; t14-x-14). Confidence for the model: `practitioner`.
> 5. **Fit with the brain:** it agrees with the evidence on predictable structure, self-monitoring, and looking for what drives behavior; it sits in tension with the rewards debate (an undescribed point system), with neurodiversity-affirming practice (behavior-modification language), and with least-restrictive-environment inclusion (a separate special school with class sizes a general education teacher cannot reproduce). See the dossier's "Q5" and "How it fits the brain" sections.
>
> If you have a title, year, or venue for a paper by either founder, it can be added and verified like any other source.

Date: 2026-12-08. The brain owner asked: "look at Newmark School and its founder who has published papers on her unique framework for educating neurodiverse students."

Read `.raw/research/BRIEF.md` first: it defines the ledger entry schema, source_type mapping, confidence tags, freshness rules, and domain hard rules. Follow it exactly.

## Questions to answer, from primary sources you open

1. What is Newmark School (location, grades, students served: autism, ADHD, learning differences), when and by whom was it founded, and what does the school say about its approach? Use the school's official site and official records (state approval lists, nonprofit filings) where available.
2. Who is the founder, and what has the founder published? Find every paper, chapter, book, or conference presentation on the founder's framework for educating neurodiverse students. Prefer the publisher, DOI, journal, ERIC, Google Scholar listing, or the school's own publications page. Record full citations.
3. What is the framework: its named components, principles, and classroom practices, described in the founder's own words (verbatim short quotes with location) or as clearly labeled paraphrase.
4. What is the evidence? Is the framework tested in any peer-reviewed outcome study, by the founder or independently? What design, sample, ages, and outcomes? If there is no outcome evidence, say so plainly. Tag the framework `practitioner` unless controlled evidence exists.
5. How does the framework relate to what the brain already holds: motivation and reinforcement (t05), behavior support (t06), attention and instruction (t07), autism classroom supports (t08), regulation (t09)? Name agreements and tensions with specific ledger ids from `references/source-ledger.json`.

If you cannot find the school or the founder's papers, say exactly what you searched and what you found; do not guess at names, titles, or claims. If several schools share the name, identify which one matches "founder with published papers on a framework for neurodiverse students" and say how you decided.

## Output (write only inside `.raw/research/teams/t14-newmark/` and your board file)

- `checker-fragment.json`: ledger entries with ids `t14-x-NN` (no canon_index), schema per the brief. The school's own pages use `source_type` "practitioner" (or "primary" for the founder's own published papers), `refresh_due` "2027-03-08" for web pages, `evergreen: true` for published papers. Validate with `python3 -m json.tool`.
- `dossier.md`: answers to the five questions, a "Framework at a glance" table (component, what it means, classroom practice, evidence level, ledger id), and a section "How it fits the brain" naming the concept notes it should feed (exact titles from `.raw/research/concept-titles.txt`).
- Board posts to other teams' writers in `.raw/research/board/sped-newmark.md` if the framework bears on their notes.

Use WebSearch and WebFetch (or curl via Bash, downloads under /tmp/sped-t14/). Do not spoof user agents or work around blocks. Then re-open every URL once more and confirm each claim before you finish (self-verification), and set `"verified": false` (the orchestrator runs a separate verification).

End your reply with one line: `NEWMARK DONE: <n> entries; founder papers found: <n>; outcome studies found: <n>`.
