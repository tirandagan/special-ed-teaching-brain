# Special Ed Teaching Brain Research Plan

Status: required before researched or market-ready maturity.

## Source Targets

- Official product, platform, API, or vendor docs for Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education law (IDEA, Section 504, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives.
- Primary datasets or exports the buyer already controls.
- Standards-body, regulator, tax authority, accounting authority, legal, medical, security, or compliance sources when relevant.
- Dated practitioner sources only as supporting evidence.
- Market evidence: buyer pain, screenshots, communities, search demand, competitor products, and sales objections.

## Buyer Questions

- Who pays for this brain?
- What raw materials do they already have?
- What output saves time or reduces risk?
- What weekly or monthly workflow brings them back?
- What should the brain refuse to do?

## Official-Source Checklist

- [ ] Source URL recorded.
- [ ] Retrieval date recorded.
- [ ] Version, API version, or policy date recorded when available.
- [ ] Sunset/deprecation notes recorded when available.
- [ ] Confidence level assigned.
- [ ] Contradictions or gaps recorded.

## Market Evidence Checklist

- [ ] Buyer role and budget evidence.
- [ ] Recurring workflow evidence.
- [ ] Existing messy raw-source evidence.
- [ ] Deliverable examples or screenshot-worthy outputs.
- [ ] Competitor/template/license review.

## Safety Questions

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

## Adapter or Eval Requirements

- Define raw input types and schemas (or declarative eval cases for `brain_type: knowledge`).
- Define importer behavior and source manifest fields.
- Define synthesis rules that separate facts, interpretation, and recommendations.
- Define report sections and required citations.
- Define refusal rules, approval state, and rollback fields.
- Add fixtures and declarative eval cases (`tests/eval_suite.json` or `wiki/experiments/*.md`).

## Freshness Requirement

This is a high-stakes or fast-moving domain. Browse current official/primary sources before release.
