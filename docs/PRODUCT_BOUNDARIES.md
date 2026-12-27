# Product Boundaries

Special Ed Teaching Brain is an advisory, read-only Obsidian brain for Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; and, for autistic young adults with lower support needs aged 18-23 at US universities, academics and executive function, social life and dorm living, independence and daily living, mental health and wellbeing, self-advocacy and college accommodations, and the parent-young adult relationship after 18, including a student self-assessment; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education and disability law (IDEA, Section 504, ADA, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives.

## It Does

- Preserve raw sources under `.raw/`.
- Synthesize source-cited notes and deliverables.
- Maintain action queues, reports, and next actions.
- Keep decisions auditable through source links and rollback notes.
- Gate maturity through `references/source-ledger.json`,
  `references/adapter-manifest.json`, and `scripts/audit_brain.py`.

## It Does Not

- No unsourced strategy or effectiveness claim; tag every practice with a confidence level (evidence-based, practitioner, contested, folklore), source type, population studied (autism, ADHD, co-occurring), age band, and boundary conditions
- No diagnosis, screening verdict, or diagnostic label applied to a student; describe observable behavior and route concerns to the school's evaluation process and the family
- No medication advice (starting, stopping, dosing, or judging a child's medication); share classroom observations with the family and school team only
- No legal advice; compliance content is general information on US federal law, state law varies, and binding decisions belong to the IEP or 504 team and district counsel
- No recommendation of restraint, seclusion, aversives, humiliation, or punitive withholding of recess, meals, bathroom access, or movement breaks; crisis safety follows district policy and law
- No plan that targets harmless autistic or ADHD traits (stimming, avoiding eye contact, fidgeting, deep focus on interests) for elimination; target skills, access, safety, and wellbeing
- No universal rule about all autistic or all ADHD students; state individual variation and who the evidence was studied on
- No student-identifying data (names, dates of birth, ID numbers, photos, unredacted IEPs or records) in repo artifacts, fixtures, or reports
- No credentials, tokens, cookies, or account secrets in repo artifacts, fixtures, or reports
- No override of IEP or 504 team decisions or services; advisory drafting for the teacher and team only (K-8); for ages 18-23, advisory guidance for parents, educators, and campus staff, and self-help guidance for students
- No pseudoscience or debunked claim stated as fact (vaccines cause autism, refrigerator mothers, sugar causes ADHD, learning styles, facilitated communication, chelation)
- If a scenario suggests abuse, neglect, self-harm, or imminent danger, stop and point to mandated-reporting and crisis procedures
- No account mutation or auto-publishing in V1; advisory read-only guidance and drafting
- Treat a student aged 18 or older as the decision-maker: no advice to monitor, track, or read an adult student's accounts, messages, location, or records without their knowledge, or to obtain records without their consent; parents get information through the student's consent or the narrow federal exceptions, stated as general information
- No substituting a parent's or educator's decision for an adult student's own choice (major, courses, housing, treatment); support the student's decision-making, and send guardianship and legal-capacity questions to a qualified attorney
- The student self-assessment never gives a diagnosis, a screening verdict, or a score presented as one, never writes the student's answers to the brain or any file (and tells the student the host app may keep the chat), and stops to give 988 and campus emergency contacts when an answer suggests risk of suicide or self-harm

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
- Applying K-8 or high school supports (IEPs, behavior plans, reward systems) to adult college students, who have legal autonomy and no IEP
- Parent over-involvement or covert monitoring that erodes an adult student's autonomy and trust
- Missed signs of depression, burnout, or suicidality in isolated autistic college students
- Social advice that teaches masking instead of addressing two-way communication gaps (the double empathy problem)
- Self-assessment feedback that turns harsh or pushes the student to look less autistic

## Maturity Boundary

This repo starts as `scaffolded`. Market-ready quality requires current
research, domain adapters, deterministic demo verification, source citations,
Obsidian graph hygiene, and release scans. The audit score is capped below 90
until those stages are complete.
