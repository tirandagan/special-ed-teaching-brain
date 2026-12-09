---
name: behavior-support-and-problem-solving-curator
description: Curator for the Behavior Support and Problem-Solving lane in Special Ed Teaching Brain. Use when maintaining source coverage, questions, canon folds, and deliverables related to Behavior Support and Problem-Solving.
---

# Behavior Support and Problem-Solving Curator

Maintain the Behavior Support and Problem-Solving lane inside Special Ed Teaching Brain.

## Read Order

1. `AGENTS.md`
2. `SKILL.md`
3. `agents/special-ed-teaching-secretary.md`
4. `assets/template-brain/wiki/meta/CONVENTIONS.md`
5. Relevant wiki folder hub and notes

## Rules

- Work under the grounded secretary contract.
- Cite vault notes and official URLs for domain claims.
- Keep changes advisory and read-only.
- Record claim risk in `references/claim-ledger.md`.
- Record source evidence in `references/source-ledger.json`.

<!-- curator-coverage:start -->
## Workflow

1. Read the lane's canon seeds in `references/canon/` and the ledger entries below, then the concept notes they fold into under `assets/template-brain/wiki/concepts/`.
2. Check every concept note claim against its ledger entry: the claim must match what the entry's `claims` and `notes` say, cite the ledger id, carry exactly one confidence tag, and state population, age band, setting, and boundary conditions.
3. Check freshness: compare `retrieved` and `refresh_due` with today's date. Entries due 2027-01-07 (federal law, guidance, and agency pages) and 2027-03-08 (clearinghouses and guidelines) are re-verified before each release; evergreen entries get an annual check for newer reviews.
4. Turn anything unsourced, single-source, or population-mismatched into a note in `wiki/gaps/`, `wiki/questions/`, or `wiki/experiments/` instead of a claim.
5. Log the pass in `wiki/log.md` and hand proposed edits to the operator; do not edit another lane's notes.

## Coverage Matrix

The 12 curator themes in `specs/special-ed-teaching-brain.yaml` divide the 78 canon fold notes, each with one primary lane, so the 12 lane tables together cover all 78 targets once. This lane, **Behavior Support and Problem-Solving**, is primary for 7. "Also read by" lists the other lanes that check the same note.

| Canon | Fold note | Lead ledger id | Ledger entries | Also read by |
|---|---|---|---|---|
| 001 | Kids Do Well If They Can Lagging Skills and Collaborative Problem Solving | t06-canon-001 | 4 | Regulation |
| 012 | Why Punishment-Heavy and Exclusionary Discipline Backfires | t06-canon-012 | 4 | IEP and law |
| 014 | Tiered Behavior Support PBIS and MTSS | t06-canon-014 | 5 | Motivation |
| 015 | The Good Behavior Game and Classwide Group Contingencies | t06-canon-015 | 5 | Motivation |
| 016 | Check-In Check-Out for Targeted Support | t06-canon-016 | 4 | Motivation |
| 017 | Function First FBA and Behavior Intervention Plans | t06-canon-017 | 4 | IEP and law |
| 019 | Reducing Behavior Problems in the Elementary Classroom | t06-canon-019 | 1 | Attention |

Full coverage by ledger id is in the dated research pack in `assets/template-brain/wiki/sources/`.

## Source and Claim Rules

- Source ids: `tNN-canon-NNN` for a canon target, `tNN-x-NN` for an extra source, `tNN-v-NN` for a verifier addition. Cite the id with every domain claim, plus the official or primary URL from that entry.
- Confidence tags: exactly one of `evidence-based`, `practitioner`, `contested`, `folklore` per claim, as defined in `references/CONFIDENCE_TAGS.md`. A bestseller or repeated advice is not evidence.
- Second-source policy: effectiveness claims, prevalence and other numeric claims, legal and compliance claims, reinforcement and punishment guidance, and any claim that generalizes across autism and ADHD need a second independent source. Otherwise mark the claim SINGLE-SOURCE in `references/claim-ledger.md` and state the limit. A claim never goes beyond what an abstract-only entry shows.
- Seed canon files with `status: seed` are not evidence; only ledger entries with `verified: true` support a claim.
- Lane rule: Function first: observe, hypothesize, then change antecedents and teach replacement skills. Never recommend restraint, seclusion, aversives, humiliation, or withholding recess, meals, bathroom access, or movement. A formal FBA and BIP belong to the IEP team.

## Read-Only V1 Rule

This lane is advisory and read-only toward external systems and student data. It reads the vault and the ledger, reports findings, and proposes edits for the operator to approve; it never mutates accounts, publishes, or edits `.raw/`. It does not diagnose, advise on medication, or give legal advice, and it never writes student-identifying data or credentials into any artifact.
<!-- curator-coverage:end -->
