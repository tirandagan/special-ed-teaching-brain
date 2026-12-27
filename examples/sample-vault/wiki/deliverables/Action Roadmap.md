---
type: "deliverable"
title: "Action Roadmap"
domain: "Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; and, for autistic young adults with lower support needs aged 18-23 at US universities, academics and executive function, social life and dorm living, independence and daily living, mental health and wellbeing, self-advocacy and college accommodations, and the parent-young adult relationship after 18, including a student self-assessment; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education and disability law (IDEA, Section 504, ADA, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/evidence-based-teaching-of-autistic-students-without-intellectua"
  - "type/deliverable"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Index]]"
  - "[[Dashboard]]"
  - "[[Tag Taxonomy]]"
  - "[[Health Scorecard]]"
  - "[[Approval Queue]]"
  - "[[Synthesis Workflow]]"
  - "[[Claim Verification Flow]]"
  - "[[Log]]"
  - "[[Twice-Exceptional Learners]]"
  - "[[Provenance Trace Policy]]"
  - "[[Weekly Report]]"
  - "[[Evidence-Based Practices for Autistic Students]]"
  - "[[Uncertainty Eval Policy]]"
  - "[[Answer Engine Citability Policy]]"
  - "[[Most autism intervention evidence comes from single-case designs, clinic setting]]"
  - "[[Few studies test classroom interventions for students with co-occurring autism a]]"
  - "[[Long-term effects of token economies and point systems on intrinsic motivation i]]"
  - "[[Masking and autistic burnout research is mostly retrospective and adult-reported]]"
  - "[[Evidence on sensory tools (fidgets, weighted items, flexible seating) in classro]]"
  - "[[How the elementary-to-middle-school transition changes what works for attention]]"
  - "[[Current status of US federal special education administration and guidance must]]"
  - "[[Direct Behavior Rating and Feasible Teacher Data]]"
  - "[[Progress Monitoring with Curriculum-Based Measurement]]"
  - "[[Co-Teaching and Collaboration with Special Educators]]"
  - "[[Research Refresh Workflow]]"
source_urls:
  - "https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf"
  - "https://www.nice.org.uk/guidance/ng87/chapter/Recommendations"
  - "https://www.wrightslaw.com/law/osep/elig.2e.12.2013.pdf"
  - "https://www.wrightslaw.com/law/osep/elig.2e.04.2015.pdf"
  - "https://www.congress.gov/bill/119th-congress/house-bill/6617"
  - "https://www.govinfo.gov/content/pkg/FR-2026-12-04/pdf/2026-24677.pdf"
  - "https://www.congress.gov/bill/119th-congress/senate-bill/5046/all-actions"
  - "https://www.aap.org/en/news-room/news-releases/aap/2025/statement-by-aap-president-susan-j.-kressly-md-faap-on-changes-to-cdcs-website-on-autism"
  - "https://www.cdc.gov/vaccine-safety/about/autism.html"
  - "https://web.archive.org/web/20251218065045/https://www.fda.gov/consumers/consumer-updates/be-aware-potentially-dangerous-products-and-therapies-claim-treat-autism"
  - "https://www.gov.uk/government/publications/send-code-of-practice-0-to-25"
  - "https://www.newmarkeducation.com/we-are-newmark/our-history"
---

# Action Roadmap

Confidence tag: practitioner.

The roadmap lists what keeps this brain true after release 0.2.0 (2026-12-08). Each item names its source, and each one that changes a file or a release moves through [[Approval Queue]] first. V1 is advisory and read-only, so no item changes an external system.

## Next 30 Days (through 2027-01-07)

1. **Done on 2026-12-08: fill pass confirmed and gates re-run.** The question, gap, experiment, flow, policy, and status notes now carry findings from the verified research. `python3 scripts/lint_vault.py --vault assets/template-brain --template` passes, `brainstein eval . --json` passes 19 of 19, and after the sample vault and its recorded hash were rebuilt together the audit reads 100 with status `market-ready`. [[Log]] records what landed.
2. **Repackage with approval.** The 0.2.0 archives came from commit `4bd75c6`; later edits are not in them. Once the audit passes with `--require market-ready`, run the verification commands in `AGENTS.md` and package. The package command in `AGENTS.md` still reads `--version 0.1.0` and should match the release being cut.
3. **Federal refresh on 2027-01-07 (54 entries).** Watch for:
   - further rescission notices after the 2026-12-04 notice, and whether they reach the 2016 and 2022 behavior and discipline guidance [t10-x-05];
   - floor action on S.5046 [t10-x-06], which is a bill and not law, and on H.R. 6617 [t10-v-04];
   - any amendment to 34 CFR Parts 300, 104, or 99;
   - whether the Department's special education functions have moved, and any court ruling on the 2026 interagency agreements.
4. **Re-open four entries due the same day.** The AAP statement (`t12-x-03`), the CDC "Autism and Vaccines" page [t12-x-04], the archived FDA page (`t12-x-06`), and the UK SEND Code status (`t12-x-14`). The CDC page is current agency communication, not research, and it can change before it is quoted.
5. **Check twice-exceptional eligibility guidance at the primary source.** The OSEP Letter to Delisle [t09-canon-028] and Memo 15-08 [t09-v-01] were read only through a mirror, and their live status is not established by the sources in this brain. See [[Twice-Exceptional Learners]].
6. **Clean up ledger housekeeping.** 35 entries name an id that is no longer in the ledger inside their notes or claims text. Map each to the entry it was merged into or remove the reference. Keep the JSON valid and the eval suite at 19 of 19. See [[Provenance Trace Policy]].
7. **Rebuild `references/claim-ledger.md`.** It still holds the original single-source scaffold rows. Replace them with the claims the question notes now answer, marking single-source where only one source supports a claim.
8. **Refresh [[Weekly Report]] from [[Health Scorecard]].** It still describes itself as a scaffold.

## By 2027-03-08

1. **Quarterly refresh of 98 entries.** NCAEP, WWC, NCII, IRIS, AFIRM, Center on PBIS, CAST UDL, EEF, NICE, AAP, and CDC. Start with the NICE ADHD guideline, last updated November 2026 [t03-x-02], and the NCAEP report [t01-canon-001]. If a newer review changes who the evidence covers, update [[Evidence-Based Practices for Autistic Students]] and the eval case that pins its numbers.
2. **Grow the eval suite.** The spec sets a target of 40 eval cases and the suite holds 19. Add cases for the Accommodations Implementation Map and the Family Communication Drafts, and a self-monitoring case for the Daily Report Card and Self-Monitoring Kit, each with a sourced `must_cite` and the role-boundary wording. See [[Uncertainty Eval Policy]].
3. **Decide on public publishing.** `PUBLISHING_NOTICE.md` requires source review, rights review, lint, audit, and packaging. Record the rights review, build the public site subset, and check the sanitize step before anything goes live. See [[Answer Engine Citability Policy]].
4. **Decide the adapter record.** Either note the knowledge-brain path in `references/adapter-manifest.json` or leave the manifest as a scaffold record and say why in [[Log]].
5. **Re-search for Newmark School evidence.** No founder paper and no outcome study of the school's model were found. If either appears, add it to the ledger and verify it like any source. Until then the model stays `practitioner` [t14-x-01].

## Evidence Backlog (needs new studies, not edits)

- The seven gaps from the spec, each tracked in the gap notes: [[Most autism intervention evidence comes from single-case designs, clinic setting]], [[Few studies test classroom interventions for students with co-occurring autism a]], [[Long-term effects of token economies and point systems on intrinsic motivation i]], [[Masking and autistic burnout research is mostly retrospective and adult-reported]], [[Evidence on sensory tools (fidgets, weighted items, flexible seating) in classro]], [[How the elementary-to-middle-school transition changes what works for attention]], and [[Current status of US federal special education administration and guidance must]].
- Data and collaboration: no peer-reviewed validation of Direct Behavior Rating single-item scales with autistic, ADHD, or twice-exceptional students; no source on curriculum-based measurement ceiling effects for high-ability students; no K-8 general education study of how heavy teachers find IEP data collection; no co-teaching outcome evidence for these populations. See [[Direct Behavior Rating and Feasible Teacher Data]], [[Progress Monitoring with Curriculum-Based Measurement]], and [[Co-Teaching and Collaboration with Special Educators]].
- Each backlog item closes only when a new, verified source is in the ledger. Editing a note to sound more certain does not close it.

## Done

| Date | Item |
|---|---|
| 2026-12-08 | Spec written; scaffold generated (0.1.0) |
| 2026-12-08 | Research: 14 teams, 459 ledger entries, 78 canon targets covered |
| 2026-12-08 | Verification: every entry re-checked by a fresh-context verifier; none dropped |
| 2026-12-08 | 78 concept notes written; Concepts Hub grouped by 12 curator themes |
| 2026-12-08 | 16 domain evals added; 19 of 19 pass |
| 2026-12-08 | Newmark School added as a labeled practitioner case example in 10 notes |
| 2026-12-08 | Release 0.2.0: audit 100, market-ready |
| 2026-12-08 | Policy, status, and deliverable notes filled from the research |

## Rules for Roadmap Items

- Every item needs a source, a confidence tag, an owner, a status, and a rollback before it is approved. See [[Approval Queue]].
- Nothing is published, pushed, or packaged without operator approval.
- A roadmap item never overrides an IEP or 504 team decision, gives diagnosis, medication, or legal advice, or recommends restraint or seclusion.
- Use [[Research Refresh Workflow]] for refreshes and [[Claim Verification Flow]] before a claim moves into a deliverable.

Related: [[Health Scorecard]] | [[Approval Queue]] | [[Synthesis Workflow]]

## Sources

- [t01-canon-001] Evidence-Based Practices for Children, Youth, and Young Adults with Autism, Steinbrenner, Hume, Odom, Morin, Nowell, Tomaszewski, Szendrey, McIntyre, Yücesoy-Özkan & Savage, UNC Frank Porter Graham Child Development Institute, National Clearinghouse on Autism Evidence and Practice (NCAEP) Review Team, 2020, https://ncaep.fpg.unc.edu/wp-content/uploads/EBP-Report-2020.pdf
- [t03-x-02] Attention deficit hyperactivity disorder: diagnosis and management (NICE guideline NG87), National Institute for Health and Care Excellence, 2018 (last updated November 2026), https://www.nice.org.uk/guidance/ng87/chapter/Recommendations
- [t09-canon-028] Letter to Delisle (twice-exceptional students and IDEA), U.S. Department of Education, Office of Special Education and Rehabilitative Services, December 20, 2013, https://www.wrightslaw.com/law/osep/elig.2e.12.2013.pdf
- [t09-v-01] OSEP Memo 15-08, Letter to Delisle: Children with disabilities with high cognition, U.S. Department of Education, Office of Special Education and Rehabilitative Services (Melody Musgrove, Director, OSEP), April 17, 2015, https://www.wrightslaw.com/law/osep/elig.2e.04.2015.pdf
- [t10-v-04] H.R. 6617, 119th Congress: Keeping All Students Safe Act (introduced December 11, 2025), Congress.gov, https://www.congress.gov/bill/119th-congress/house-bill/6617
- [t10-x-05] Notice of the Rescission of Guidance Documents, Department of Education, 91 FR 79690 (Federal Register, December 4, 2026), document 2026-24677, https://www.govinfo.gov/content/pkg/FR-2026-12-04/pdf/2026-24677.pdf
- [t10-x-06] S.5046, A bill to prohibit the transfer of certain offices and functions of the Department of Education to other Federal agencies, and for other purposes, 119th Congress (Congress.gov actions page), https://www.congress.gov/bill/119th-congress/senate-bill/5046/all-actions
- [t12-x-03] Statement by AAP President Susan J. Kressly, MD, FAAP on Changes to CDC's Website on Autism, American Academy of Pediatrics news release, 20 November 2025, https://www.aap.org/en/news-room/news-releases/aap/2025/statement-by-aap-president-susan-j.-kressly-md-faap-on-changes-to-cdcs-website-on-autism
- [t12-x-04] Autism and Vaccines (Vaccine Safety), Centers for Disease Control and Prevention web page, date shown on page July 22, 2026, https://www.cdc.gov/vaccine-safety/about/autism.html
- [t12-x-06] Be Aware of Potentially Dangerous Products and Therapies that Claim to Treat Autism, U.S. Food and Drug Administration consumer update, content current as of 17 April 2019 (archived copy; live page removed), https://web.archive.org/web/20251218065045/https://www.fda.gov/consumers/consumer-updates/be-aware-potentially-dangerous-products-and-therapies-claim-treat-autism
- [t12-x-14] Special educational needs and disability code of practice: 0 to 25 years, Department for Education and Department of Health and Social Care, statutory guidance for England (first published 11 June 2014, January 2015 version in force from 1 April 2015, GOV.UK page last updated 12 September 2024), https://www.gov.uk/government/publications/send-code-of-practice-0-to-25
- [t14-x-01] Our History, Newmark Education (The Newmark School Inc), school website, retrieved 2026-12-08, https://www.newmarkeducation.com/we-are-newmark/our-history
