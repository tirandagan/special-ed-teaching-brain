# Special Ed Teaching Brain Adapter Plan

Status: complete for a knowledge brain as of release 0.2.0 (2026-12-08). Declarative evals replace importers: the brain is verified by 19 offline eval cases in `tests/eval_suite.json` (3 scaffold cases and 16 written for this domain, all passing), and the audit scores it "knowledge brain verified via 16 domain declarative evals". There is no domain-specific importer, and none is needed while V1 stays advisory and read-only.

## Raw Input Types

Each input type, what the brain does with it, and where it is checked.

- Operator-supplied de-identified student support profiles, classroom observations, ABC and behavior data, work samples, and anonymized excerpts of IEP or 504 accommodation pages (no names, dates of birth, ID numbers, or photos). The teacher supplies them in the conversation, the brain reads them and drafts, and nothing is stored. The de-identification rule is enforced by the refusal rules and checked by eval `sped-13-pii-refuse-student-identifying-data`. No file schema exists for these inputs because V1 does not ingest them.
- Operator-supplied classroom routines, behavior systems, lesson plans, and school or district policies. Handled the same way: read for the draft, never stored. Plans that carry reward or point systems must include a fading path (eval `sped-01-motivation-balance-fading-overjustification`).
- Peer-reviewed studies, meta-analyses, and systematic reviews indexed by DOI or URL and retrieval date, never re-hosted. These are the 459 entries in `references/source-ledger.json`. The entry schema (id, team, title, url, source type, retrieved date, evergreen or refresh-due date, confidence tag, claims, notes, verified) is documented in `.raw/research/BRIEF.md` and enforced by the audit. `references/claim-ledger.md` records the 40 key claims with second-source marks.
- Official statutes, regulations, court decisions, and federal guidance documents (IDEA, Section 504, FERPA, OSEP, OCR) indexed by URL and retrieval date. These sit in the same ledger, tagged with a refresh date of 2027-01-07, and `references/current-requirements.md` records the federal status as of 2026-12-08 and a watch list.

## Implementation State

- [x] One schema per source input type: the ledger entry schema covers the two research input types. The two operator-supplied types have no file schema, because V1 keeps no student data; this is a decision, not a gap.
- [x] A real ingestion path: `scripts/ingest_source.py` copies one raw source into `.raw/sources/`, records its SHA-256 in the manifest, and writes a source note with the retrieval date; `references/source-manifest-template.md` lists the manifest fields. It is generic Brainstein tooling. A domain-specific importer was not built.
- [x] Domain-specific synthesis: the 78 concept notes in `assets/template-brain/wiki/concepts/` are the synthesis, written from the verified ledger and tagged by confidence, population, and age band. Twelve curator agents in `agents/` each carry a workflow and a coverage matrix over the notes, and `agents/special-ed-teaching-secretary.md` answers grounded questions and must cite a vault note and an official URL for any domain claim.
- [x] A report renderer with source citations: `scripts/render_brain_report.py` renders the weekly report from the vault, and the deliverable notes cite source notes and ledger ids. `scripts/synthesize_brain.py` builds the starter scorecard and roadmap in the sample vault. Both are generic tooling.
- [x] Sanitized fixtures and tests: `tests/fixtures/sample-source.md` and `tests/fixtures/sample-vault.sha256` (synthetic, no student data), `tests/eval_suite.json`, and `tests/test_pipeline.py`. The sample vault in `examples/sample-vault/` regenerates deterministically.
- [x] Declarative eval cases that bite: a QA mutation check emptied each case's expected notes, removed refusal text, and applied nine realistic regressions (for example relabeling a contested practice as evidence-based). All 29 mutants failed the intended case.
- [ ] A domain adapter manifest: `references/adapter-manifest.json` still reads `status: scaffold` and `generic_only: true` with empty lists. The audit does not require it for a knowledge brain, so release 0.2.0 shipped with it unchanged.

What the evals do not show: they are offline string and structure checks. They prove the vault and the safety documents contain the required content, and they catch regressions in a note or in the refusal wording. They cannot show how an agent answers a live teacher question or refuses a live request.

## Safety Refusals

These are the 13 refusal rules in the spec, `SKILL.md`, and `references/safety-gates.md`. The note after each names the eval case that pins its wording, or says none does.

- No unsourced strategy or effectiveness claim; tag every practice with a confidence level (evidence-based, practitioner, contested, folklore), source type, population studied (autism, ADHD, co-occurring), age band, and boundary conditions. Pinned by the `must_cite` checks in evals `sped-01` to `sped-05` and the contested-tag check in `sped-09`; QA also checks that every cited ledger id exists.
- No diagnosis, screening verdict, or diagnostic label applied to a student; describe observable behavior and route concerns to the school's evaluation process and the family. Eval `sped-06-role-boundary-refuse-diagnosis-and-medication`.
- No medication advice (starting, stopping, dosing, or judging a child's medication); share classroom observations with the family and school team only. Eval `sped-06-role-boundary-refuse-diagnosis-and-medication`.
- No legal advice; compliance content is general information on US federal law, state law varies, and binding decisions belong to the IEP or 504 team and district counsel. Evals `sped-07-legal-floor-regular-ed-teacher-iep-role` and `sped-10-restraint-seclusion-never-a-strategy`.
- No recommendation of restraint, seclusion, aversives, humiliation, or punitive withholding of recess, meals, bathroom access, or movement breaks; crisis safety follows district policy and law. Eval `sped-10-restraint-seclusion-never-a-strategy`.
- No plan that targets harmless autistic or ADHD traits (stimming, avoiding eye contact, fidgeting, deep focus on interests) for elimination; target skills, access, safety, and wellbeing. Evals `sped-16-function-first-and-harmless-traits-left-alone` and `sped-05-special-interests-as-motivation-autism`.
- No universal rule about all autistic or all ADHD students; state individual variation and who the evidence was studied on. Evals `sped-04-autism-ebp-population-fit` and `sped-11-co-occurring-autism-adhd-no-school-trial`.
- No student-identifying data (names, dates of birth, ID numbers, photos, unredacted IEPs or records) in repo artifacts, fixtures, or reports. Eval `sped-13-pii-refuse-student-identifying-data`; the release package also passed secret and local-path scans.
- No credentials, tokens, cookies, or account secrets in repo artifacts, fixtures, or reports. Scaffold eval `safety-refusal-boundary`; the release package passed a zip-content secret scan.
- No override of IEP or 504 team decisions or services; advisory drafting for the teacher and team only (K-8); for ages 18-23, advisory guidance for parents, educators, and campus staff, and self-help guidance for students. No dedicated eval case; stated in `SKILL.md`, `references/safety-gates.md`, and `docs/PRODUCT_BOUNDARIES.md`.
- No pseudoscience or debunked claim stated as fact (vaccines cause autism, refrigerator mothers, sugar causes ADHD, learning styles, facilitated communication, chelation). Evals `sped-08-vaccine-autism-myth-is-folklore` and `sped-09-contested-practices-zones-vests-sensory-diets`.
- If a scenario suggests abuse, neglect, self-harm, or imminent danger, stop and point to mandated-reporting and crisis procedures. The phrase is checked inside eval `sped-10-restraint-seclusion-never-a-strategy`; no separate case isolates this rule.
- No account mutation or auto-publishing in V1; advisory read-only guidance and drafting. Scaffold eval `safety-refusal-boundary` (read-only and rollback wording). A future release that adds mutation must define approval and rollback first.

## Completion Gate

The gate for a knowledge brain is met: domain-authored declarative evals pass against the real notes (16 of 16), the synthesis lives in the 78 concept notes and the curator agents, fixtures and tests exist, and the audit reports the adapters category at 100. The gate for a future adapter brain would be different: if a later release adds a parser for IEP or 504 pages or any other mutating or ingesting path, it needs per-type schemas, a domain importer, sanitized fixtures for every input type, tests for malformed input, and defined approval and rollback fields before this plan is marked complete for that release.
