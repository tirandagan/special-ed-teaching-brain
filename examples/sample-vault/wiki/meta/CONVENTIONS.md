---
type: "meta"
title: "CONVENTIONS"
domain: "Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; and, for autistic young adults with lower support needs aged 18-23 at US universities, academics and executive function, social life and dorm living, independence and daily living, mental health and wellbeing, self-advocacy and college accommodations, and the parent-young adult relationship after 18, including a student self-assessment; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education and disability law (IDEA, Section 504, ADA, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives"
status: "evergreen"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/evidence-based-teaching-of-autistic-students-without-intellectua"
  - "type/meta"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Start Here]]"
  - "[[Index]]"
  - "[[Dashboard]]"
  - "[[Tag Taxonomy]]"
  - "[[Source Intake Workflow]]"
  - "[[Claim Verification Flow]]"
  - "[[Corpus Scope Policy]]"
  - "[[Memory Governance Policy]]"
source_urls: []
---

# Conventions

This is the master vault operating contract. Agent harness files summarize it, but this note owns note shape, frontmatter, tags, confidence, and release hygiene.

## Layers

- `.raw/` stores immutable source material with sha256 provenance in `.raw/.manifest.json`.
- `wiki/` stores curated notes, hubs, flows, concepts, questions, gaps, experiments, deliverables, and reports.
- `references/` stores source ledgers, adapter manifests, claim ledgers, canon, and release evidence.
- `agents/` stores grounded operating roles.

## Frontmatter Contract

Use flat YAML. Required fields for wiki notes: type, title, domain, status, created, updated, tags, confidence, related, and source_urls. Use ISO dates after client vault creation. Keep titles unique across the vault.

Tags are quoted YAML list items written without the leading `#` (`"type/concept"`, not `"#type/concept"`). Each note has exactly one domain tag, one type tag, and one confidence tag. In search and graph queries they read as:

- `#domain/evidence-based-teaching-of-autistic-students-without-intellectua`
- `#type/<type>`
- `#confidence/evidence-based`, `#confidence/practitioner`, `#confidence/contested`, or `#confidence/folklore`

See [[Tag Taxonomy]] before adding a new tag family or graph color.

## Body Contract

Start with an answer-first summary. Then include sources, related links, confidence, caveats, and next action where relevant. Deliverables and reports must cite a wiki source note, `.raw/` path, or sha256.

## Confidence Contract

Confidence policy: evidence-based | practitioner | contested | folklore. Every claim uses exactly one lowercase confidence value and matching `#confidence/<level>` tag. Ledger confidence maps high -> evidence-based, med -> practitioner, and low -> contested. SINGLE-SOURCE rows stay visibly marked in `references/claim-ledger.md`.

## Quote And Paraphrase Contract

Prefer paraphrase with a source URL or source note. When exact words matter, use a short attributed quote, keep it visibly sourced, and do not copy long passages into wiki notes.

## Link Contract

Prefer resolving wikilinks to wiki notes. Use plain markdown links or code paths for reference files when a vault linter cannot resolve them.

## Publish Contract

Public publishing follows `PUBLISHING_NOTICE.md`, the `site/` sanitizer, and public exclusions. `.raw/` is never public.

## Related

- [[Start Here]]
- [[Index]]
- [[Dashboard]]
- [[Tag Taxonomy]]
- [[Source Intake Workflow]]
- [[Claim Verification Flow]]
- [[Corpus Scope Policy]]
- [[Memory Governance Policy]]
