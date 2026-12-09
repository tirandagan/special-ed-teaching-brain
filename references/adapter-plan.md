# Special Ed Teaching Brain Adapter Plan

Status: required before domain-adapted maturity.

## Raw Input Types

- Operator-supplied de-identified student support profiles, classroom observations, ABC and behavior data, work samples, and anonymized excerpts of IEP or 504 accommodation pages (no names, dates of birth, ID numbers, or photos)
- Operator-supplied classroom routines, behavior systems, lesson plans, and school or district policies
- Peer-reviewed studies, meta-analyses, and systematic reviews indexed by DOI or URL and retrieval date, never re-hosted
- Official statutes, regulations, court decisions, and federal guidance documents (IDEA, Section 504, FERPA, OSEP, OCR) indexed by URL and retrieval date

## Required Implementation

- Define one schema per raw input type.
- Build at least one real domain importer or ingestion path.
- Build one domain-specific synthesis module.
- Build one report renderer with source citations.
- Add sanitized fixtures and tests for every supported input type.

## Safety Refusals

- No unsourced strategy or effectiveness claim; tag every practice with a confidence level (evidence-based, practitioner, contested, folklore), source type, population studied (autism, ADHD, co-occurring), age band, and boundary conditions
- No diagnosis, screening verdict, or diagnostic label applied to a student; describe observable behavior and route concerns to the school's evaluation process and the family
- No medication advice (starting, stopping, dosing, or judging a child's medication); share classroom observations with the family and school team only
- No legal advice; compliance content is general information on US federal law, state law varies, and binding decisions belong to the IEP or 504 team and district counsel
- No recommendation of restraint, seclusion, aversives, humiliation, or punitive withholding of recess, meals, bathroom access, or movement breaks; crisis safety follows district policy and law
- No plan that targets harmless autistic or ADHD traits (stimming, avoiding eye contact, fidgeting, deep focus on interests) for elimination; target skills, access, safety, and wellbeing
- No universal rule about all autistic or all ADHD students; state individual variation and who the evidence was studied on
- No student-identifying data (names, dates of birth, ID numbers, photos, unredacted IEPs or records) in repo artifacts, fixtures, or reports
- No override of IEP or 504 team decisions or services; advisory drafting for the teacher and team only
- No pseudoscience or debunked claim stated as fact (vaccines cause autism, refrigerator mothers, sugar causes ADHD, learning styles, facilitated communication, chelation)
- If a scenario suggests abuse, neglect, self-harm, or imminent danger, stop and point to mandated-reporting and crisis procedures
- No account mutation or auto-publishing in V1; advisory read-only guidance and drafting

## Completion Gate

This plan is complete only when domain-specific importer, synthesis, report,
fixtures, and tests replace the generic scaffold.
