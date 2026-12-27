---
type: "decision"
title: "Approval Queue"
domain: "Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; and, for autistic young adults with lower support needs aged 18-23 at US universities, academics and executive function, social life and dorm living, independence and daily living, mental health and wellbeing, self-advocacy and college accommodations, and the parent-young adult relationship after 18, including a student self-assessment; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education and disability law (IDEA, Section 504, ADA, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/evidence-based-teaching-of-autistic-students-without-intellectua"
  - "type/decision"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Index]]"
  - "[[Dashboard]]"
  - "[[Tag Taxonomy]]"
  - "[[Action Roadmap]]"
  - "[[Health Scorecard]]"
  - "[[Best Practices Kernel]]"
  - "[[Reporting Workflow]]"
  - "[[Log]]"
  - "[[Research Refresh Workflow]]"
  - "[[Provenance Trace Policy]]"
  - "[[Claim Verification Flow]]"
  - "[[Uncertainty Eval Policy]]"
  - "[[Answer Engine Citability Policy]]"
source_urls:
  - "https://www.nice.org.uk/guidance/ng87/chapter/Recommendations"
  - "https://www.wrightslaw.com/law/osep/elig.2e.12.2013.pdf"
  - "https://www.wrightslaw.com/law/osep/elig.2e.04.2015.pdf"
  - "https://www.govinfo.gov/content/pkg/FR-2026-12-04/pdf/2026-24677.pdf"
  - "https://www.cdc.gov/vaccine-safety/about/autism.html"
  - "https://www.newmarkeducation.com/we-are-newmark/our-history"
---

# Approval Queue

No action is approved until it has source, confidence, owner, status, and rollback.

Each row names the evidence behind the action, the confidence in that evidence, who owns the action, where it stands, and how to undo it. V1 is advisory and read-only. Approving a row lets the owner make the change in this repository; it never lets an agent change an external system, publish, or push.

## How a Row Moves

1. **proposed:** written with all five fields and a source.
2. **approved:** the owner has said yes. Record the date in [[Log]].
3. **done:** the change landed and its check passed. Move the row to Decided.
4. **rejected:** the owner said no. Keep the row with the reason so the idea is not re-proposed blindly.

A row without a rollback stays proposed. A row that would send student-identifying data anywhere is rejected outright.

## Queue

| Action | Source | Confidence | Owner | Status | Rollback |
|---|---|---|---|---|---|
| Repackage the post-release changes (version chosen by the owner). The sample vault and its recorded hash were already rebuilt and lint, evals, and audit re-run on 2026-12-08 (audit 100) | [[Action Roadmap]]; `dist/RELEASE_MANIFEST.json` | practitioner | Tiran Dagan | proposed | Discard the new archives and checksums; release 0.2.0 stays restorable from commit `4bd75c6` |
| Align the package command's version in `AGENTS.md` (it reads 0.1.0) with the release being cut | [[Action Roadmap]] | practitioner | Tiran Dagan | proposed | Revert the file |
| Federal refresh on 2027-01-07 for 54 entries: rescission notices, S.5046, H.R. 6617, and amendments to 34 CFR Parts 300, 104, 99 | [[Research Refresh Workflow]]; [t10-x-05] | evidence-based | Tiran Dagan | proposed | Revert the ledger commit; entries keep their 2026-12-08 retrieval dates and status wording |
| Re-open the CDC "Autism and Vaccines" page and three other myth and international entries due 2027-01-07 | [t12-x-04] | contested | Tiran Dagan | proposed | Revert the ledger edit; keep the prior wording with a stale callout |
| Primary-source check of the OSEP Letter to Delisle and Memo 15-08 on twice-exceptional students | [t09-canon-028]; [t09-v-01] | practitioner | Tiran Dagan | proposed | Revert; notes keep "live status unconfirmed" |
| Map or remove the 35 ledger references to ids that no longer exist | [[Provenance Trace Policy]] | practitioner | Tiran Dagan | proposed | Revert the ledger commit; the JSON check and 19 of 19 evals must pass before and after |
| Rebuild `references/claim-ledger.md` from the answered questions, marking single-source claims | [[Claim Verification Flow]] | practitioner | Tiran Dagan | proposed | Restore the prior file from git |
| Quarterly refresh on 2027-03-08 for 98 clearinghouse and guideline entries, starting with NICE ADHD guideline NG87 | [t03-x-02] | evidence-based | Tiran Dagan | proposed | Revert the ledger commit; update notes only after the ledger change is accepted |
| Add eval cases for the Accommodations Implementation Map, the Family Communication Drafts, and self-monitoring | [[Uncertainty Eval Policy]] | practitioner | Tiran Dagan | proposed | Remove the added cases; the suite returns to 19 |
| Rights review, then a public site build, before any public publish | `PUBLISHING_NOTICE.md`; [[Answer Engine Citability Policy]] | practitioner | Tiran Dagan | proposed | Do not publish; if already published, unpublish and revert the site build |
| Record the knowledge-brain adapter path in `references/adapter-manifest.json`, or keep the scaffold record and log why | [[Health Scorecard]] | practitioner | Tiran Dagan | proposed | Restore the prior manifest |
| Re-search for a Newmark School founder paper or outcome study; add and verify it if found | [t14-x-01] | practitioner | Tiran Dagan | proposed | Remove the new ledger entries and any note text that cites them |

## Decided

| Action | Evidence | Status | Rollback |
|---|---|---|---|
| Release 0.2.0 packaged on 2026-12-08 | `dist/RELEASE_MANIFEST.json` names commit `4bd75c6`; checksums in `dist/SHA256SUMS` | done | Check out the prior commit; verify archives against the checksums |
| Newmark School kept as a labeled practitioner case example only, in 10 concept notes | [t14-x-01] and the verification report for team t14 | done | Remove the Case Example sections from the 10 notes; the ledger entries stay |
| Research briefs marked answered and the research folder indexed | commit `edaa31f` | done | Revert the commit |

## Standing Decisions

These are closed unless a future release defines approval and rollback for them.

- No mutation of an external account, system, or record, and no auto-publishing.
- No encoding of state law or district policy as universal.
- No student-identifying data ingested, stored, or reported. No credentials in the repo.
- No override of an IEP or 504 team decision, and no diagnosis, medication advice, or legal advice.
- No recommendation of restraint, seclusion, aversives, or punitive withholding of recess, meals, bathroom access, or movement breaks.
- No claim promoted past its confidence tag without a new verified source.

## Review Checklist for a Row

1. Is the source in the ledger, with a URL and a retrieval date?
2. Is the confidence tag the one the ledger entry carries?
3. Does the action stay inside this repository and inside the role boundaries?
4. Can the rollback be run by someone who did not make the change?
5. Which gate proves it worked: lint, the eval suite, the audit, or the packaging checks?

Related: [[Action Roadmap]] | [[Best Practices Kernel]] | [[Health Scorecard]] | [[Reporting Workflow]]

## Sources

- [t03-x-02] Attention deficit hyperactivity disorder: diagnosis and management (NICE guideline NG87), National Institute for Health and Care Excellence, 2018 (last updated November 2026), https://www.nice.org.uk/guidance/ng87/chapter/Recommendations
- [t09-canon-028] Letter to Delisle (twice-exceptional students and IDEA), U.S. Department of Education, Office of Special Education and Rehabilitative Services, December 20, 2013, https://www.wrightslaw.com/law/osep/elig.2e.12.2013.pdf
- [t09-v-01] OSEP Memo 15-08, Letter to Delisle: Children with disabilities with high cognition, U.S. Department of Education, Office of Special Education and Rehabilitative Services (Melody Musgrove, Director, OSEP), April 17, 2015, https://www.wrightslaw.com/law/osep/elig.2e.04.2015.pdf
- [t10-x-05] Notice of the Rescission of Guidance Documents, Department of Education, 91 FR 79690 (Federal Register, December 4, 2026), document 2026-24677, https://www.govinfo.gov/content/pkg/FR-2026-12-04/pdf/2026-24677.pdf
- [t12-x-04] Autism and Vaccines (Vaccine Safety), Centers for Disease Control and Prevention web page, date shown on page July 22, 2026, https://www.cdc.gov/vaccine-safety/about/autism.html
- [t14-x-01] Our History, Newmark Education (The Newmark School Inc), school website, retrieved 2026-12-08, https://www.newmarkeducation.com/we-are-newmark/our-history
