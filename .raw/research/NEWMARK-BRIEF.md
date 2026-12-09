# Research Brief: Newmark School and its founder's framework (team t14)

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
