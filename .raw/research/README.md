# Research Workspace

This folder is the provenance for the brain's research phase (2026-12-08). Nothing here is read by the brain at run time; it records how the sources and notes were produced.

| Path | What it is |
|---|---|
| `BRIEF.md` | Assignment for the 12 topic research teams and the market team: ledger schema, confidence tags, freshness rules, and the owner's six questions. |
| `NEWMARK-BRIEF.md` | Assignment for team t14 (Newmark School), with the verified short answers at the top. |
| `WRITER-BRIEF.md`, `QA-BRIEF.md`, `HYGIENE-BRIEF.md` | Assignments for the note writers, the QA worker, and the release-hygiene worker. |
| `teams/<team>/ASSIGNMENT.md` | Each team's canon targets and extra-source list. |
| `teams/<team>/*-fragment.json` | The team's ledger entries, as fixed by the verifier. They are merged into `references/source-ledger.json`. |
| `teams/<team>/dossier.md` | The team's findings: what each source says and does not prove, classroom moves, tensions, and answers to the owner's questions. |
| `teams/<team>/verification-report.md` | A fresh-context verifier's check of every entry: verified, fixed, or dropped, with reasons. |
| `board/` | Cross-team posts: sources and corrections one team passed to another. |
| `note-map.json`, `concept-titles.txt` | Which concept notes each writer owned, and the list of valid note titles. |
| `qa-report.md` | The QA worker's eval cases, per-note checks, fixes, and open issues. |

Briefs are task instructions, so their questions are the assignment. The answers are in the dossiers, the verification reports, the ledger, and the concept notes. Where a dossier and the ledger disagree, the ledger (as corrected by the verifier) wins.
