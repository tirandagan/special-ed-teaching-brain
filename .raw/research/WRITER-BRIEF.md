# Note Writer Brief (every writer reads this first)

> **Status: completed 2026-12-08.** This is the assignment given to the 12 note writers. All 78 concept notes in `assets/template-brain/wiki/concepts/` were rewritten to this contract and passed QA (see `qa-report.md`).

Date: 2026-12-08. You turn verified research into teacher-facing Obsidian notes for the Special Ed Teaching Brain at
this repository (all paths below are relative to its root). Twelve writers work in parallel, one per research team. Each writer owns only the notes listed for its team in `.raw/research/note-map.json`.

## Who reads these notes

General education teachers in K-8 inclusion classrooms who teach autistic students without intellectual disability (the profile once called "Asperger's") and students with ADHD, including students who are both and twice-exceptional students. The owner's questions:
1. Which methods do high-ability autistic students respond to, and why?
2. How do you get and hold the attention of autistic and ADHD students in a gen ed class?
3. What ADHD issues show up in class, and what helps?
4. How do you balance incentives with intrinsic motivation instead of carrot-and-stick, for behavior and academics?
5. How should that change from early elementary through middle school?
6. What is a gen ed teacher responsible for under an IEP or 504 plan, and what data can they realistically collect?

## Inputs (read in this order)

1. `references/source-ledger.json`: the VERIFIED ledger (442 entries, all `verified: true`). This is the only source of facts. Every factual sentence in a note must trace to an entry's `claims` or `notes`.
2. Your team's `.raw/research/teams/<team>/verification-report.md`: what was fixed or narrowed. If the dossier and the ledger disagree, the ledger wins.
3. Your team's `dossier.md` (and `scout-dossier.md` / `checker-dossier.md` if present): use for synthesis, structure, tensions, and classroom moves, but re-check every fact against the ledger.
4. Other teams' dossiers and the board (`.raw/research/board/`) when your topic overlaps theirs. Link to their notes instead of duplicating them.
5. `specs/special-ed-teaching-brain.yaml` for refusal rules and safety risks.

## Files

- Edit ONLY the notes listed for your team in `.raw/research/note-map.json`, in `assets/template-brain/wiki/concepts/<note>.md`. Rewrite each one completely; replace all scaffold/seed text.
- Do not create, rename, or delete any other file. Do not edit hubs, the ledger, scripts, or other teams' notes. If another note needs a change, append a request to `.raw/research/board/<your-agent-name>.md`.
- Do not run git, install packages, or edit anything outside the repo.

## Note format

Keep the frontmatter keys and their order. Set:
- `status: "active"`
- `confidence:` one of `evidence-based`, `practitioner`, `contested`, `folklore`: the level of the note's central claim. Make the `confidence/...` tag match it.
- Keep `created: "{{date}}"` and `updated: "{{date}}"` exactly as they are (the vault is a template; dates are filled at scaffold time).
- `source_urls:` the URLs of the ledger entries you cite (YAML list of double-quoted strings).
- `related:` keep the existing entries and add the most relevant concept notes as `"[[Note Title]]"`.

Body sections, in this order (headings exactly as below):

1. `# <Title>` then a one-line `Confidence tag: <level>.`
2. `## For the Teacher`: 3-6 sentences in plain language: what to do and why, and the single most important caveat.
3. `## What the Evidence Says`: bullet claims, each ending with the ledger id(s) in square brackets and an inline confidence tag, e.g. `... improved on-task behavior. [t04-canon-001] #confidence/evidence-based`. Effect sizes and numbers only if they are in the ledger entry.
4. `## Who It Was Studied On`: population (autism without ID / autism with ID / ADHD / both / general), age band, setting (gen ed, special class, clinic, lab), design. Say plainly when no study covers high-ability autistic K-8 students in gen ed.
5. `## Classroom Moves`: concrete moves a gen ed teacher can make, grouped by `### K-2`, `### 3-5`, `### 6-8` where the evidence differs by age (otherwise one list), each tagged with confidence. Mark moves that are your synthesis rather than a source finding with `(synthesis)`.
6. `## Motivation Balance`: only where relevant: rewards, praise, choice, natural consequences, response cost, and the fading path toward self-management. Never recommend punitive withholding of recess, meals, bathroom access, or movement breaks.
7. `## What It Does Not Prove`: boundary conditions, population mismatches, design limits.
8. `## Tensions and Contested Points`: name the opposing sources by ledger id.
9. `## Role Boundaries`: what belongs to the IEP or 504 team, clinicians, or the family. No diagnosis, no medication advice, no legal advice; restraint and seclusion are never a strategy; abuse, self-harm, or danger goes to mandated-reporting and crisis procedures.
10. `## Related Notes`: at least 8 distinct `[[wikilinks]]` to existing concept notes (exact titles from `.raw/research/concept-titles.txt`), each with a one-line reason. You may also link `[[CONVENTIONS]]`, `[[Claim Verification Flow]]`, `[[wiki/concepts/_index|Concepts Hub]]`.
11. `## Sources`: one line per cited ledger entry: `- [<id>] <title>, <url>`.

Minimum per note: 80 lines and 8 distinct wikilinks to existing notes. Depth over padding: no filler lines, no repeated boilerplate.

## Hard rules

- Never invent a source, number, page, or quote. Double-quoted text must be copied verbatim from a ledger claim that is itself a verbatim quote.
- Separate autism, ADHD, and co-occurring evidence. Do not generalize across them without a source.
- Neurodiversity-affirming language. Do not frame harmless traits (stimming, avoiding eye contact, fidgeting, intense interests) as targets for elimination. Report the ABA debate and other contested points fairly, citing both sides.
- Use "Asperger's" only as a historical or family-used term; say the current term (autism, lower support needs) and why.
- No student-identifying data, no credentials, no local filesystem paths in notes.
- Folklore and myths (vaccines-autism, sugar-ADHD, learning styles, facilitated communication, refrigerator mothers) are named as such with the debunking source ids.

## Checks before you finish

1. Every note: >= 80 lines, >= 8 distinct wikilinks that resolve to existing notes, valid frontmatter.
2. Every `[t..-..]` id you cite exists in `references/source-ledger.json` (check with python3).
3. Run `python3 scripts/lint_vault.py --vault assets/template-brain --template` and fix any issue in YOUR notes.
4. End your reply with one line: `WRITE DONE: <n> notes, <total lines> lines, <ids cited> ledger ids cited`.
