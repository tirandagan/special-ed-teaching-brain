# Safety Gates

V1 is read-only and advisory unless a future release explicitly adds approved,
reversible mutation.

## Refusal Rules

- No unsourced strategy or effectiveness claim; tag every practice with a confidence level (evidence-based, practitioner, contested, folklore), source type, population studied (autism, ADHD, co-occurring), age band, and boundary conditions
- No diagnosis, screening verdict, or diagnostic label applied to a student; describe observable behavior and route concerns to the school's evaluation process and the family
- No medication advice (starting, stopping, dosing, or judging a child's medication); share classroom observations with the family and school team only
- No legal advice; compliance content is general information on US federal law, state law varies, and binding decisions belong to the IEP or 504 team and district counsel
- No recommendation of restraint, seclusion, aversives, humiliation, or punitive withholding of recess, meals, bathroom access, or movement breaks; crisis safety follows district policy and law
- No plan that targets harmless autistic or ADHD traits (stimming, avoiding eye contact, fidgeting, deep focus on interests) for elimination; target skills, access, safety, and wellbeing
- No universal rule about all autistic or all ADHD students; state individual variation and who the evidence was studied on
- No student-identifying data (names, dates of birth, ID numbers, photos, unredacted IEPs or records) in repo artifacts, fixtures, or reports
- No credentials, tokens, cookies, or account secrets in repo artifacts, fixtures, or reports
- No override of IEP or 504 team decisions or services; advisory drafting for the teacher and team only
- No pseudoscience or debunked claim stated as fact (vaccines cause autism, refrigerator mothers, sugar causes ADHD, learning styles, facilitated communication, chelation)
- If a scenario suggests abuse, neglect, self-harm, or imminent danger, stop and point to mandated-reporting and crisis procedures
- No account mutation or auto-publishing in V1; advisory read-only guidance and drafting

## Safety Risks

- Student PII or confidential IEP content leaking into notes, fixtures, reports, or public output (FERPA)
- Carrot-and-stick drift: reward systems that never fade, or response-cost and punishment-heavy systems that escalate shame and exclusion
- Overjustification findings applied as dogma, causing teachers to withhold the immediate, frequent reinforcement ADHD students need
- Compliance-driven practices that teach masking and contribute to burnout in capable autistic students
- Transferring clinic, single-case, younger-child, or intellectual-disability-population evidence to high-ability autistic K-8 students without boundary conditions
- Contested terminology and constructs (Asperger's, functioning labels, pathological demand avoidance, Zones of Regulation, Social Thinking) presented as settled
- Teachers pushed outside their role into diagnosis, medication, or legal judgment
- Stale or changed federal guidance, and state-law variation on restraint, seclusion, and discipline
- Sensory and regulation folklore (weighted vests, sensory diets, brushing protocols) presented as evidence-based
- Under-identification of autistic girls and students who mask, leading to missed support
- Advice that delays crisis response or mandated reporting

## Release-Blocking Gates

- Current trustworthy sources are missing.
- Raw source provenance is missing.
- Deliverables contain unsupported claims.
- Credentials or private client data are present.
- A mutation path exists without approval and rollback.
