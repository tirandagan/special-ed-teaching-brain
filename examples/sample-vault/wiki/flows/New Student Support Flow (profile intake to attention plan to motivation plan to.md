---
type: "flow"
title: "New Student Support Flow (profile intake to attention plan to motivation plan to"
domain: "Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education law (IDEA, Section 504, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives"
status: "seed"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/evidence-based-teaching-of-autistic-students-without-intellectua"
  - "type/flow"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Index]]"
  - "[[Dashboard]]"
  - "[[Source Intake Workflow]]"
  - "[[Best Practices Kernel]]"
source_urls: []
---

# New Student Support Flow (profile intake to attention plan to motivation plan to

Confidence tag: practitioner.

## Trigger

A recurring workflow needs a repeatable operating path.

## Prerequisites

- Read [[CONVENTIONS]].
- Read [[Hot]], [[Index]], and the relevant folder hub.
- Confirm `.raw/` remains immutable.
- Confirm the task is advisory and read-only under advisory-read-only-v1.

## Steps

1. Gather context from wiki notes and source ledgers.
2. Name the claim, change, or decision being handled.
3. Check source coverage and confidence tags.
4. Record gaps in [[wiki/gaps/_index|Gaps Hub]] or questions in [[wiki/questions/_index|Questions Hub]].
5. Produce the smallest useful output.
6. Verify the output against source notes, raw hashes, or official URLs.
7. Update [[Log]] and [[Hot]] when the run changes vault state.

## Outputs

- A sourced note, claim-ledger row, deliverable update, or next-action record.
- Confidence tags attached to every claim.
- Clear no data wording when evidence is missing.

## Gates

- No unsupported domain claim.
- No public release without `PUBLISHING_NOTICE.md` review.
- No external mutation without explicit approval and rollback.
- No deliverable or report without a source citation.

## Failure Modes

- Source is stale or absent: say no data and open a question note.
- Claim has only one source: keep SINGLE-SOURCE visible.
- Evidence conflicts: tag contested and keep both sides visible.
- Context is polluted: update [[Hot]] and [[Log]] and restart in a clean session.

## Sources

- [[CONVENTIONS]]
- [[Source Intake Workflow]]
- [[Research Refresh Workflow]]
- [[Best Practices Kernel]]

## Rollback

Return to the last verified local state and update the log.

## Related

- [[Index]]
- [[Dashboard]]
- [[Source Intake Workflow]]
- [[Best Practices Kernel]]
