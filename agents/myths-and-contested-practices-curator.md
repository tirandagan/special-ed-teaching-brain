---
name: myths-and-contested-practices-curator
description: Curator for the Myths and Contested Practices lane in Special Ed Teaching Brain. Use when maintaining source coverage, questions, canon folds, and deliverables related to Myths and Contested Practices.
---

# Myths and Contested Practices Curator

Maintain the Myths and Contested Practices lane inside Special Ed Teaching Brain.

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

The 12 curator themes in `specs/special-ed-teaching-brain.yaml` divide the 78 canon fold notes, each with one primary lane, so the 12 lane tables together cover all 78 targets once. This lane, **Myths and Contested Practices**, is primary for 3. "Also read by" lists the other lanes that check the same note.

| Canon | Fold note | Lead ledger id | Ledger entries | Also read by |
|---|---|---|---|---|
| 041 | Sensory Tools Fidgets, Weighted Vests, and Sensory Diets | t09-canon-001 | 7 | Regulation |
| 071 | Neuromyths and Pseudoscience in Special Education | t12-canon-005 | 3 | Autism, ADHD |
| 072 | Facilitated Communication and Other Debunked Interventions | t12-canon-008 | 4 | Lived experience |

Full coverage by ledger id is in the dated research pack in `assets/template-brain/wiki/sources/`.

## Source and Claim Rules

- Source ids: `tNN-canon-NNN` for a canon target, `tNN-x-NN` for an extra source, `tNN-v-NN` for a verifier addition. Cite the id with every domain claim, plus the official or primary URL from that entry.
- Confidence tags: exactly one of `evidence-based`, `practitioner`, `contested`, `folklore` per claim, as defined in `references/CONFIDENCE_TAGS.md`. A bestseller or repeated advice is not evidence.
- Second-source policy: effectiveness claims, prevalence and other numeric claims, legal and compliance claims, reinforcement and punishment guidance, and any claim that generalizes across autism and ADHD need a second independent source. Otherwise mark the claim SINGLE-SOURCE in `references/claim-ledger.md` and state the limit. A claim never goes beyond what an abstract-only entry shows.
- Seed canon files with `status: seed` are not evidence; only ledger entries with `verified: true` support a claim.
- Lane rule: Debunked or contested practices are demoted and never asserted. For a debunking source, the ledger confidence tag records the status of the myth, not of the source, so say so wherever the tag is shown. Point to the sourced debunking (for example ASHA and AAP) before naming the practice.

## Read-Only V1 Rule

This lane is advisory and read-only toward external systems and student data. It reads the vault and the ledger, reports findings, and proposes edits for the operator to approve; it never mutates accounts, publishes, or edits `.raw/`. It does not diagnose, advise on medication, or give legal advice, and it never writes student-identifying data or credentials into any artifact.
<!-- curator-coverage:end -->
