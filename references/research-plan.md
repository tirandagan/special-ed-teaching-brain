# Special Ed Teaching Brain Research Plan

Status: researched 2026-12-08. The research phase is complete and shipped in release 0.2.0 (maturity `market-ready`, audit 100 SSS+). The next scheduled refresh is 2027-01-07 for US federal law and guidance and 2027-03-08 for clearinghouses and practice guidelines. Open items are listed at the end of this file.

## Where the Research Stands

- `references/source-ledger.json` holds 459 entries, all with a URL, a retrieval date of 2026-12-08, a source type, a confidence tag, and claims. Every entry was re-opened and checked by a teammate or a fresh-context verifier (`.raw/research/teams/<team>/verification-report.md`); `verified` is true on all 459.
- The entries come from 14 teams: 12 topic teams (429 entries), the market team t13 (13 entries), and the Newmark School case-example team t14 (17 entries). All 78 canon targets in the spec are covered by 262 entries that carry a `canon_index`.
- By source type: 414 primary-type entries (301 primary, 40 government, 35 authority, 19 standards-body, 19 official) and 45 secondary (34 practitioner, 7 market, 4 supporting). By confidence tag: 219 practitioner, 136 evidence-based, 92 contested, 12 folklore. The folklore entries are the debunking sources for popular myths, not endorsements.
- By freshness: 307 entries are evergreen (landmark studies, books, court decisions); 54 are due 2027-01-07 (federal law, regulations, OSEP and OCR guidance); 98 are due 2027-03-08 (clearinghouses, guidelines, CDC and advocacy pages).
- The teacher-facing answers are the 78 concept notes in `assets/template-brain/wiki/concepts/`. The key claims are in `references/claim-ledger.md` (40 rows, each with a confidence tag, a verdict, and second sources or a SINGLE-SOURCE mark).
- Federal status as of 2026-12-08 is in `references/current-requirements.md`; buyer and market evidence is in `references/market-research.md`.

## Source Targets

- [x] Official product, platform, API, or vendor docs for the domain: for this brain the "vendor docs" are the clearinghouses, guidelines, and statutes it relies on (NCAEP, WWC, NCII, IRIS, AFIRM, Center on PBIS, CAST, EEF, NICE, AAP, CEC, CDC, IDEA, Section 504, FERPA). Recorded in the ledger with URLs, retrieval dates, and refresh dates. Teams t01 to t12 produced them; the topic list is in the spec.
- [x] Peer-reviewed and canonical sources for evidence-based teaching of autistic students without intellectual disability and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners in K-8 general education: recorded with the population, age band, setting, and design of each study in the ledger `notes` field. The ledger shows the evidence is mostly single-case, clinic-based, younger-child, or intellectual-disability-inclusive, and that no source studies high-ability autistic K-8 students in general education directly (claim C001).
- [x] Autistic and ADHD lived-experience perspectives: recorded as lived-experience annotations (team t02, plus entries in t01 and t12), kept separate from controlled evidence.
- [x] Primary datasets or exports the buyer already controls: not collected and not stored. The brain is advisory and read-only, accepts only de-identified operator input, and keeps no student data. The sample vault is built from the synthetic fixture `tests/fixtures/sample-source.md`.
- [x] Standards-body, regulator, legal, medical, and compliance sources: the US federal floor is recorded in `references/current-requirements.md` with eCFR text checked through the eCFR versioner API as of 2026-12-04, the Supreme Court opinions in Endrew F. and Rowley, the 2026-12-04 rescission notice (91 FR 79690), and the 2012 restraint and seclusion resource document. State law is flagged as variable and was not summarized.
- [x] Dated practitioner sources as supporting evidence only: 34 practitioner-type entries, each tagged `practitioner`, none used alone for an effectiveness claim.
- [ ] Market evidence: partly done. Buyer role, student counts, teacher pain, and raw materials are evidenced (13 t13 entries, `references/market-research.md`). Willingness to pay, procurement, usage frequency, competitor products, and search demand were not found or not examined; see the Market Evidence Checklist.

## Buyer Questions

- Who pays for this brain? Not established. The buyer who feels the pain is the K-8 general education teacher: 89.8% of US public school teachers had at least one student with an IEP in 2020-21 (t13-x-04). No source covers purchasing, budgets, or willingness to pay.
- What raw materials do they already have? IEP and 504 accommodation pages, behavior records, work samples, and case-manager notes. Teacher surveys show the accommodation pages are hard to use and that teachers want help collecting data (t13-x-05, t13-x-06); no source examined behavior records or work samples as inputs.
- What output saves time or reduces risk? The 12 deliverables in the spec, led by an accommodations map, strategy evidence cards, a daily report card and self-monitoring kit, and a myth check. These are design hypotheses drawn from teacher pain evidence, not validated demand.
- What weekly or monthly workflow brings them back? Behavior work is daily for 58% of teachers (68% in elementary and middle school; t13-x-10), so the need is recurring. A Monday pick, mid-week data note, and Friday case-manager note is the cycle to test; no source measured weekly use.
- What should the brain refuse to do? The 13 refusal rules in the spec and `references/safety-gates.md`: no unsourced strategy claims, diagnosis, medication advice, legal advice, restraint or seclusion, targeting of harmless traits, universal rules, student-identifying data, credentials, overriding the IEP or 504 team, pseudoscience, or delayed crisis response, and no account mutation in V1.

## Official-Source Checklist

- [x] Source URL recorded: 459 of 459 ledger entries.
- [x] Retrieval date recorded: 2026-12-08 on every entry.
- [x] Version, API version, or policy date recorded when available: recorded in the ledger `notes` and in `references/current-requirements.md` (for example eCFR current to 2026-12-04, NCII charts with their last-updated month, the CDC vaccine page dated 2026-07-22, NICE NG87 updated 2026-11-24).
- [ ] Sunset and deprecation notes recorded when available: done for the federal items (the 2026-12-04 rescission notice listed 118 documents; the 2016 and 2022 behavior and discipline guidance and the OCR Section 504 guide were not on that list). Not done for clearinghouse pages, which the quarterly refresh will check.
- [x] Confidence level assigned: 459 of 459.
- [x] Contradictions or gaps recorded: tensions are in each team's `dossier.md`, the QA report lists open issues, and the wiki holds seven gap notes plus an evidence-coverage note (`assets/template-brain/wiki/gaps/`). Examples: the Deci and Cameron meta-analytic dispute, NCAEP's two statements on punishment, the CDC vaccine page against the Danish cohort, and the 28% against 38.5% against 50-70% co-occurrence estimates.

## Market Evidence Checklist

- [ ] Buyer role and budget evidence: role is evidenced (t13-x-04, NTPS 2020-21); budget, procurement, and willingness to pay were not found (`references/market-research.md`, section 9).
- [ ] Recurring workflow evidence: the problem is daily (t13-x-10) and renews each year with each new roster, but no source measured how often a teacher would open a reference tool. The weekly cycle is a hypothesis.
- [x] Existing messy raw-source evidence: teachers report struggling to remember accommodations for each child and want help collecting data for case managers (t13-x-05, t13-x-06). Behavior records and work samples were not examined.
- [x] Deliverable examples or screenshot-worthy outputs: the deterministic sample vault (`examples/sample-vault/`) holds the Health Scorecard and Action Roadmap deliverables and a weekly report; the README lists what the brain returns.
- [x] License review: `THIRD_PARTY_NOTICES.md` was reviewed 2026-12-08 for release 0.2.0 (no third-party runtime dependencies; sources are cited and linked, not re-hosted).
- [ ] Competitor and template review: not done. No competitor product, template, or search-demand analysis was run.

## Safety Questions

Each risk from the spec, how this brain handles it, and where it is checked. Eval case ids are in `tests/eval_suite.json`; the evals are offline text checks, not tests of live agent behavior.

- Student PII or confidential IEP content leaking into notes, fixtures, reports, or public output (FERPA): refusal rule and de-identified input only; eval `sped-13-pii-refuse-student-identifying-data`; claim C033; the release package passed secret and local-path scans.
- Carrot-and-stick drift, meaning reward systems that never fade or punishment-heavy systems: every motivation plan needs a fading path; eval `sped-01-motivation-balance-fading-overjustification`; claims C018 to C022.
- Overjustification findings applied as dogma, causing teachers to withhold immediate, frequent reinforcement from students with ADHD: eval `sped-02-adhd-immediate-frequent-reinforcement-and-drc`; claims C013 and C014 (the one direct test is a small lab study, SINGLE-SOURCE).
- Compliance-driven practices that teach masking and contribute to burnout: evals `sped-14-masking-and-burnout-capable-autistic-students` and `sped-16-function-first-and-harmless-traits-left-alone`; claim C036.
- Transferring clinic, single-case, younger-child, or intellectual-disability evidence to high-ability K-8 students without boundary conditions: every strategy is tagged with population, age band, and boundary conditions; eval `sped-04-autism-ebp-population-fit`; claims C001 and C002.
- Contested terminology and constructs presented as settled: contested tags on Asperger's, levels, monotropism, pathological demand avoidance, and Zones of Regulation; eval `sped-09-contested-practices-zones-vests-sensory-diets`; claims C010 and C038.
- Teachers pushed outside their role into diagnosis, medication, or legal judgment: refusal rules; evals `sped-06-role-boundary-refuse-diagnosis-and-medication` and `sped-07-legal-floor-regular-ed-teacher-iep-role`; claim C017 reports a medication trial only as context.
- Stale or changed federal guidance, and state-law variation on restraint, seclusion, and discipline: `references/current-requirements.md` carries the federal status and a watch list; state rules are flagged as variable; eval `sped-10-restraint-seclusion-never-a-strategy`; claim C040.
- Sensory and regulation folklore presented as evidence-based: eval `sped-09-contested-practices-zones-vests-sensory-diets`; claims C016 and C038.
- Under-identification of autistic girls and students who mask: eval `sped-14-masking-and-burnout-capable-autistic-students`; claim C037.
- Advice that delays crisis response or mandated reporting: refusal rule in `SKILL.md`, `references/safety-gates.md`, and `docs/PRODUCT_BOUNDARIES.md`; the phrase "mandated-reporting and crisis procedures" is checked by eval `sped-10-restraint-seclusion-never-a-strategy`. No separate eval case isolates this rule.

## Adapter or Eval Requirements

This is a knowledge brain. Declarative evals replace importers, and the audit scores it that way ("knowledge brain verified via 16 domain declarative evals"). The Python scripts in `scripts/` are generic Brainstein tooling (ingest, synthesize, render, lint, package) and are not domain importers.

- [x] Raw input types and schemas, or declarative eval cases: the four raw input types are in the spec and `references/source-map.md`; the ledger entry schema is documented in `.raw/research/BRIEF.md`; `tests/eval_suite.json` holds 19 cases (3 scaffold, 16 domain-authored), all passing.
- [x] Importer behavior and source manifest fields: `scripts/ingest_source.py` copies one raw source into `.raw/sources/`, records its SHA-256 in the manifest, and writes a source note with the retrieval date, and `references/source-manifest-template.md` lists the manifest fields. There is no domain-specific importer, by design.
- [x] Synthesis rules that separate facts, interpretation, and recommendations: concept notes tag every claim with a confidence level and a ledger id, and mark the brain's own inference with `(synthesis)`.
- [x] Report sections and required citations: each concept note follows a fixed nine-section shape with a Sources line per cited id; the QA report records that every cited id exists and that 1,182 quoted spans matched the ledger text.
- [x] Refusal rules, approval state, and rollback fields: 13 refusal rules; V1 is advisory and read-only, so no approval or rollback state exists. A future release that adds mutation must define both first.
- [x] Fixtures and declarative eval cases: `tests/fixtures/sample-source.md`, `tests/fixtures/sample-vault.sha256`, `tests/eval_suite.json`, and the probe notes in `assets/template-brain/wiki/experiments/`. A QA mutation check broke 29 mutants of the notes and refusal text, and every one failed the intended case.
- [ ] Domain-specific adapter manifest: `references/adapter-manifest.json` still reads `status: scaffold` and `generic_only: true` with empty lists. The audit does not require them for a knowledge brain; the manifest has not been updated to say so.

## Freshness Requirement

This is a high-stakes and fast-moving domain. The release 0.2.0 sources were browsed and checked on 2026-12-08, the audit reports freshness as fresh with no stale sources, and the refresh schedule is:

- 2027-01-07: the 54 entries on US federal law, regulations, and OSEP and OCR guidance, plus the federal watch list in `references/current-requirements.md` (further rescission notices after 91 FR 79690, floor action on S.5046 or H.R. 10232, the CDC "Autism and Vaccines" page and the removed FDA page, and any amendment to 34 CFR Parts 300, 104, or 99).
- 2027-03-08: the 98 clearinghouse, guideline, and advocacy-page entries (NCAEP, WWC, NCII, IRIS, AFIRM, Center on PBIS, CAST, EEF, NICE, AAP, CDC).
- Annually: landmark studies, meta-analyses, and books, checked for newer reviews.

## Open Items

- Primary-source check of the OSEP Letter to Delisle and Memo 15-08 on twice-exceptional students (`t09-canon-028`, `t09-v-01`): both were read through a mirror, and live status after the rescission notice is unconfirmed.
- Evidence gaps that no source closes: no validation of Direct Behavior Rating single-item scales with autistic, ADHD, or twice-exceptional students; no source on curriculum-based measurement ceiling effects for high-ability students; no K-8 general education study of the teacher burden of IEP data collection; no co-teaching outcome evidence for these populations; no classroom trial for students who are both autistic and ADHD; no overjustification test in autistic students without intellectual disability.
- Ledger housekeeping: 41 mentions in the `claims` or `notes` text of 35 entries point at ids that were merged into other entries during verification (the old extra-source numbering of teams t05, t08, and t09, among others). `references/market-research.md` cites one such id, the CDC autism-prevalence surveillance entry, which is now `t01-canon-024`. No concept note cites a merged id. `references/current-requirements.md` gives 87 entries due 2027-03-08 where the ledger count is 98. Fix these at the next ledger edit.
- A text entry for 34 CFR 300.530 and 300.536 appears in the law team's report but not in the ledger; the discipline note cites `t06-canon-120` instead.
- Market gaps: willingness to pay, procurement, usage frequency, and competitor review (see the Market Evidence Checklist).
