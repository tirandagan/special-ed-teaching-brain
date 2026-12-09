# Special Ed Teaching Brain

<p align="center">
  <img src="assets/svg/hero-frontispiece.svg" alt="Special Ed Teaching Brain editorial frontispiece" width="100%"/>
</p>

Special Ed Teaching Brain is an evidence-gated Obsidian brain for Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education law (IDEA, Section 504, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives.

**Current maturity:** scaffolded. This repo is not market-ready until research,
domain adapters, demo verification, audit, and release gates pass.

It ships two artifacts:

- `assets/template-brain/` - the distributable Obsidian vault.
- `SKILL.md` plus `scripts/` - the agent-facing operating layer.

## Buyer

General education teachers in K-8 inclusion classrooms, plus the co-teachers, paraprofessionals, and instructional coaches who support them, who have autistic and ADHD students on IEPs or 504 plans and want practical, sourced, age-appropriate strategies for attention, motivation, behavior, academics, and progress data, with clear limits on what belongs to the special education team, the family, and clinicians.

## Outputs

- Student Strengths and Support Profile (de-identified)
- Attention and Engagement Plan
- Motivation and Reinforcement Plan with fading schedule
- Daily Report Card and Self-Monitoring Kit
- Behavior Problem-Solving Brief (ABC summary, function hypothesis, lagging skills, antecedent and replacement-skill strategies) for the IEP team
- Regulation and De-escalation Plan
- Accommodations Implementation Map (each IEP or 504 accommodation mapped to classroom routines)
- IEP and 504 Meeting Prep Brief for general education teachers
- Progress Monitoring Plan with data sheets, graphs, and decision rules
- Family Communication Drafts (strengths-based)
- Strategy Evidence Cards (practice, confidence tag, population, age band, setting, boundary conditions, sources)
- Myth-Check Report

## Quick Start

```bash
python3 -m pip install -e .
special-ed-teaching-brain demo
special-ed-teaching-brain lint --vault examples/sample-vault
special-ed-teaching-brain report --vault examples/sample-vault --html-only
```

To create a client vault:

```bash
special-ed-teaching-brain new acme --client-name "Acme Co" --owner "Tiran Dagan" --out-dir ~/special-ed-teaching-brain-vaults
special-ed-teaching-brain ingest --vault ~/special-ed-teaching-brain-vaults/acme --file tests/fixtures/sample-source.md
special-ed-teaching-brain synthesize --vault ~/special-ed-teaching-brain-vaults/acme
special-ed-teaching-brain visuals --vault ~/special-ed-teaching-brain-vaults/acme
special-ed-teaching-brain report --vault ~/special-ed-teaching-brain-vaults/acme --html-only
special-ed-teaching-brain next --vault ~/special-ed-teaching-brain-vaults/acme
```

## Boundaries

V1 is advisory and read-only. It does not mutate accounts, systems, books,
pipelines, publishing tools, customer records, or live production data.

Domain claims are release-blocked until `references/current-requirements.md`,
`references/market-research.md`, `references/source-map.md`, and
`references/source-ledger.json` contain dated source material from trustworthy
sources.

## Maturity Gates

1. Scaffolded: product shell, vault, source pack, scripts, tests, and demo exist.
2. Researched: dated trustworthy sources replace placeholder research.
3. Domain-adapted: real domain importer, synthesis, reports, fixtures, and tests exist.
4. Demo-verified: sample vault regenerates deterministically and reports cite sources.
5. Market-ready: audit score is at least 90 with no critical failures.

Scores are capped by maturity. A scaffold cannot become market-ready by edited
markdown alone.

## Research Policy

Use official, primary, or vendor documentation first. Use market or practitioner
sources only as supporting evidence. Do not treat blog roundups or AI summaries
as primary truth. Record evidence in `references/source-ledger.json`; prose-only
research notes do not satisfy the gate.

## Release

```bash
python3 scripts/package_release.py --version 0.1.0
python3 scripts/package_release.py --version 1.0.0 --release-type market-ready
```

Release packaging scans for secrets, local paths, symlinks, untracked drift,
and unsafe ZIP entries before writing `dist/RELEASE_MANIFEST.json` and
`dist/SHA256SUMS`. Market-ready packaging also runs `scripts/audit_brain.py`.
