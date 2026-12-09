# Fill Brief: answer the remaining seed notes from the research (every fill worker reads this first)

Date: 2026-12-08. The brain is market-ready (audit 100/100), but some vault notes and reference files still hold scaffold seed text ("Operator: add...", `status: "seed"`, "unresolved until the operator..."). The research already answers most of them. Your job is to replace that seed text with real content drawn only from the verified research. All paths are relative to the repository root.

## Inputs (the only sources of facts)

1. `references/source-ledger.json`: 459 verified entries. Every factual sentence must trace to an entry's `claims` or `notes`; cite it as `[id]`.
2. The 78 concept notes in `assets/template-brain/wiki/concepts/`: the teacher-facing synthesis. Link to them with `[[Exact Title]]` (titles are in `.raw/research/concept-titles.txt`) instead of repeating them at length.
3. `.raw/research/teams/*/dossier.md` and `verification-report.md`; `.raw/research/qa-report.md`; `references/current-requirements.md`; `references/market-research.md`; `assets/template-brain/wiki/sources/research-pack-2026-12-08.md`.
4. `tests/eval_suite.json` (19 eval cases) and `specs/special-ed-teaching-brain.yaml` (spec, refusal rules, policies).

If the research does not answer something, say so plainly ("not established by the sources in this brain") and point to the gap note. Never invent a source, number, quote, or result.

## Rules for every file you edit

- Edit ONLY the files assigned to you in your prompt. Other workers are editing other files at the same time.
- Keep the existing frontmatter keys and their order. Set `status: "active"` (for questions that the research answers) or `status: "active"` with a clear Status section for gaps that remain open. Set `confidence` to one of `evidence-based`, `practitioner`, `contested`, `folklore` and make the `confidence/...` tag match. Keep `created` and `updated` values exactly as they are (some are `"{{date}}"` template placeholders). Fill `source_urls` with the URLs of the ledger entries you cite.
- Remove all seed and scaffold language: "Operator:", "This seed...", "replace this seed", "unresolved until the operator", generic "Before Promotion" checklists, and callouts that say the note is a seed.
- Vault notes: at least 80 lines and at least 8 distinct `[[wikilinks]]` that resolve to existing notes. No filler.
- Neurodiversity-affirming language; keep autism, ADHD, and co-occurring evidence separate; say who each finding was studied on.
- Role boundaries hold everywhere: no diagnosis, no medication advice, no legal advice; restraint and seclusion are never a strategy; no student-identifying data; abuse, self-harm, or danger goes to mandated-reporting and crisis procedures.
- Do not add `eval:` or `must_*` frontmatter keys to any note (that would create new eval cases). Refer to eval cases by their `id` in `tests/eval_suite.json` instead.
- No local filesystem paths, no credentials, no Claude or AI attribution lines. Do not run git, install packages, or edit anything outside your assigned files.

## Shapes by note type

- **Question notes** (`wiki/questions/`): `## Short Answer` (plain language, 4-8 sentences a teacher can act on), `## What the Evidence Says` (bullets with ledger ids and confidence tags), `## Autism, ADHD, and Both` (what differs by population), `## By Age Band` (K-2, 3-5, 6-8, where the evidence differs; otherwise say it does not), `## What Is Still Unknown` (link the relevant gap notes), `## Where to Read More` (the concept notes that hold the detail), `## Role Boundaries`, `## Sources`.
- **Gap notes** (`wiki/gaps/`): `## Status as of 2026-12-08` (Open, Partly answered, or Closed, with one sentence why), `## What the Research Found` (with ids), `## What Remains Unknown`, `## What Would Close It` (the kind of study or source needed), `## What Teachers Should Do Meanwhile`, `## Related Notes`, `## Sources`.
- **Experiment notes** (`wiki/experiments/`): `## Design` (what the probe tests), `## How It Was Run` (map it to the eval case ids in `tests/eval_suite.json` and, where relevant, the verification reports and QA report), `## Result as of 2026-12-08` (pass or fail as recorded; what is not yet covered), `## Limits` (offline text checks, not classroom outcomes), `## Next Iteration`, `## Related Notes`.
- **Flow notes** (`wiki/flows/`): `## When to Use It`, `## Inputs` (de-identified only), `## Steps` (numbered; each step names the concept notes to consult and the output it produces), `## Outputs` (map to the spec's deliverables), `## Decision Points and Hand-offs` (what goes to the IEP or 504 team, family, or clinician), `## Common Mistakes`, `## Related Notes`.
- **Policy, status, and reference files**: describe how this brain actually applies the policy or what its real state is, with concrete facts from the research phase (counts, dates, verification process, refresh dates, open items). Replace unchecked boxes with the real status, marking an item done only if it is verifiably done.

## Checks before you finish

1. No seed language remains in your files (`grep -n "Operator:\|seed" <file>`; mentions of "seed" as a historical term are fine only if they are not placeholder text).
2. Every `[id]` you cite exists in `references/source-ledger.json` (check with python3).
3. Every vault note you edited: >= 80 lines, >= 8 resolvable wikilinks.
4. `python3 scripts/lint_vault.py --vault assets/template-brain --template` passes and `brainstein eval . --json` still passes all 19 cases.
5. End your reply with one line: `FILL DONE: <n> files`.
