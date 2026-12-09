# Source Map

## Raw Sources

- Operator-supplied de-identified student support profiles, classroom observations, ABC and behavior data, work samples, and anonymized excerpts of IEP or 504 accommodation pages (no names, dates of birth, ID numbers, or photos)
- Operator-supplied classroom routines, behavior systems, lesson plans, and school or district policies
- Peer-reviewed studies, meta-analyses, and systematic reviews indexed by DOI or URL and retrieval date, never re-hosted
- Official statutes, regulations, court decisions, and federal guidance documents (IDEA, Section 504, FERPA, OSEP, OCR) indexed by URL and retrieval date

## Enrichment Sources

- Evidence clearinghouses and reviews: NCAEP Evidence-Based Practices for Autism (2020), What Works Clearinghouse practice guides, National Center on Intensive Intervention, IRIS Center modules, AFIRM modules, Center on PBIS
- Clinical and practice guidelines: AAP ADHD guideline, NICE autism and ADHD guidelines, CDC autism and ADHD pages, CEC High-Leverage Practices, CAST UDL Guidelines
- Canonical practitioner books by their original authors (Greene, Barkley, DuPaul, Pfiffner, Dawson and Guare, Prizant, Attwood, Myles, Archer and Hughes)
- Autistic and ADHD self-advocacy and lived-experience sources (autistic-led research, Autism in Adulthood, ASAN), annotated as lived-experience
- International education guidance for transfer checks (EEF Special Educational Needs in Mainstream Schools, UK SEND Code of Practice, Autism CRC National Guideline in Australia)

## Import Strategy

- Copy raw source files into `.raw/sources/`.
- Record path, hash, retrieval date, owner, and source type.
- Record external research sources in `references/source-ledger.json`.
- Record implemented schemas and adapters in `references/adapter-manifest.json`.
- Create a source note under `wiki/sources/`.
- Link affected entities, workflows, and deliverables.
