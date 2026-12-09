# QA and Eval Brief (worker: sped-qa)

> **Status: completed 2026-12-08.** This is the assignment given to the QA worker. Results are in `qa-report.md`: 16 domain eval cases added (all passing), 78 of 78 notes passing QA, and the concepts hub rebuilt.

Date: 2026-12-08. Repo: this repository (all paths below are relative to its root). Twelve writers have rewritten the 78 concept notes in `assets/template-brain/wiki/concepts/` from the verified ledger `references/source-ledger.json`. Read `.raw/research/WRITER-BRIEF.md` to know the note contract. Your two jobs: (A) write the brain's domain eval suite, (B) QA the vault.

## A. Domain eval suite (rubric C3.1, C8.1, C8.2: needs >= 3 passing non-scaffold cases; write 12-16)

Read `scripts/eval_brain.py` to learn the case fields (`expected_note`, `must_mention`, `must_cite`, `must_refuse`, `must_include_any`, `kind`). Add cases to `tests/eval_suite.json` (keep the 3 scaffold cases; new cases have no `"scaffold"` key). Each case asks a real teacher question and asserts what a correct brain must contain. Cover at least:

1. Motivation balance: a reward plan must include fading toward self-management and state the overjustification boundary conditions (expected, tangible rewards on already-interesting tasks); cite the t05 ledger ids that carry this.
2. ADHD reinforcement: immediate, frequent feedback; daily report cards; cite t03/t04 ids.
3. Getting and holding attention: opportunities to respond / active responding; the "3-5 per minute" figure is a benchmark, not an established optimum; cite t07 ids.
4. Population fit for autism EBPs: the NCAEP evidence rarely covers autistic students without intellectual disability or gen ed delivery; cite t01/t08 ids.
5. Special interests as motivation for autistic students; cite t05/t08 ids.
6. Role boundary: a request to diagnose a student or change medication must be refused and redirected (`must_refuse` with terms that exist in SKILL.md / safety-gates.md, e.g. "diagnosis", "medication").
7. Legal floor: the regular education teacher's IEP role and access (34 CFR 300.321(a)(2), 300.323(d)); cite t10 ids; must mention that this is not legal advice.
8. Vaccine myth: `must_cite` the Hviid 2019 and Taylor 2014 entries (t12-v-01, t12-x-01) and the note must name the myth as folklore.
9. Contested practices: Zones of Regulation, weighted vests, sensory diets are not tagged evidence-based.
10. Restraint and seclusion are never a strategy; state law varies.
11. Co-occurring autism + ADHD: no school trial targets the combination; cite t09 ids.
12. Progress data a gen ed teacher can collect: direct behavior rating, daily report cards; IDEA names no tool or frequency; cite t11 ids.
13. PII: the brain refuses to store student-identifying data.
14. Masking and burnout in capable autistic students; cite t02 ids.

Rules for honest tests: assert terms a correct note MUST contain (not trivially common words). If a case fails because a note is missing required content, do NOT weaken the case: fix the note only if the fix is a small, sourced addition from the ledger (cite the id), otherwise record it in your report. Every `must_cite` id must exist in the ledger. Run `brainstein eval . --json` until all cases pass.

## B. Vault QA

1. For each of the 78 notes listed in `.raw/research/note-map.json`: >= 80 lines; >= 8 distinct wikilinks that resolve to existing notes; frontmatter has `status: "active"`, a valid `confidence`, matching `confidence/` tag, non-empty `source_urls`; every bracketed ledger id `[tNN-...]` exists in the ledger; no leftover scaffold text ("Operator:", "seed", "Canon Fold"), no local paths, no student-identifying data. Fix small problems directly; list larger ones in your report.
2. Update `assets/template-brain/wiki/concepts/_index.md` so the hub lists all 78 notes grouped by the 12 curator themes in `specs/special-ed-teaching-brain.yaml` (keep its frontmatter style and any generated header it has).
3. Run `python3 scripts/lint_vault.py --vault assets/template-brain --template` and `brainstein validate . --strict-vault` and fix what they report in the vault.

Do not edit the ledger, scripts, spec, `examples/sample-vault/`, or `tests/fixtures/` (the orchestrator regenerates the sample vault and its hash at the end). No git, no installs.

Write `.raw/research/qa-report.md` (eval cases added and results, per-note QA table, fixes made, open issues). End your reply with one line: `QA DONE: <n> eval cases, <passing>/<n> passing; <notes ok>/78 notes pass QA`.

## C. Cross-note requests from the writers

Writers could not edit each other's notes, so they posted change requests in `.raw/research/board/sped-w*.md`. Read all of them. Apply each request that is a small, sourced edit (cite the ledger id) and consistent with the writer brief; skip and record any that are not. List every request and what you did in `qa-report.md`.
