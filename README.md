# Special Ed Teaching Brain

<p align="center">
  <img src="assets/svg/hero-frontispiece.svg" alt="Special Ed Teaching Brain editorial frontispiece" width="100%"/>
</p>

**A special education coach for your AI agent, built for the general education
teacher.** Ask it how to reach the autistic and ADHD students in your K-8
classroom, and it answers from research, not folklore: what to try on Monday,
who the evidence was studied on, where the evidence runs out, and which
decisions belong to the IEP team, the family, or a clinician.

It focuses on autistic students without intellectual disability (the profile
once called Asperger's), students with ADHD, students who are both, and
twice-exceptional learners, from early elementary through middle school.

### See it in 25 seconds

https://github.com/user-attachments/assets/f48849d8-adca-43e8-b4e7-afc029ec6c77

> **Status:** maturity `market-ready`. The Brainstein audit scores it 100
> (SSS+), and its 585 dated sources were verified fresh (459 on 2026-12-08 and
> 126 for the university extension on 2026-12-26). It is
> advisory and read-only: it explains and drafts, but it never diagnoses,
> gives medication or legal advice, stores student data, or publishes anything.

## What it does

- **Answers teacher questions with citations.** 78 K-8 topic notes cover autism,
  ADHD, co-occurring and twice-exceptional learners, attention, motivation,
  behavior, regulation, instruction, IEP and 504 law, progress data, and myths.
  Every claim carries a ledger id and a confidence tag.
- **Balances incentives and intrinsic motivation.** It shows when rewards help,
  when they backfire (expected, tangible rewards for tasks a student already
  enjoys), how to give praise as information, and how to fade a reward system
  toward self-management. It never trades away recess, meals, or movement
  breaks.
- **Gets and holds attention.** Opportunities to respond, active responding,
  explicit instruction, visual supports, interest-based hooks, and movement,
  each tagged with how strong the evidence is.
- **Keeps autism, ADHD, and "both" apart.** Every note says who the research
  was done on: age band, setting, and whether the students had an intellectual
  disability. It says plainly when no study covers high-ability autistic
  students in a general education class.
- **Knows the teacher's legal floor.** Your IEP team role and right to see the
  IEP, behavior supports, progress reporting, Section 504, discipline
  protections, and student privacy, cited to the regulation text, with federal
  status checked as of 2026-12-08. It is general information, not legal advice.
- **Catches myths and contested practices.** Vaccines and autism, sugar and
  ADHD, learning styles, and facilitated communication are labeled folklore
  with the research that debunks them. Practices like Zones of Regulation,
  weighted vests, and sensory diets are labeled contested, never evidence-based.
- **Covers the move to university (ages 18-23).** A second set of topic
  notes covers autistic young adults with lower support needs at US
  universities: the legal shift from an IEP to college accommodations,
  academics and executive function, loneliness and dorm life, daily living,
  mental health and burnout, the parent's role after 18, and what to do when
  the answer is always no. It treats the student as the decision-maker and
  never advises covert monitoring of an adult.
- **Offers students a guided self-assessment.** A student aged 18-23 can take
  a check-in that adapts to their age and living situation, asks about
  strengths, struggles, interests, and goals, and ends with candid, cited
  self-help steps. It never diagnoses or scores, saves nothing to the brain, and stops
  to give 988 and campus emergency contacts if an answer suggests risk.

## Quick start

### Claude Code (recommended)

Run these inside Claude Code:

```text
/plugin marketplace add tirandagan/special-ed-teaching-brain
/plugin install special-ed-teaching-brain@tirandagan-special-ed-teaching-brain
```

Then run `/reload-plugins` or restart Claude Code. The plugin adds the
`special-ed-teaching-brain` skill and its subagents: `special-ed-teaching-secretary`,
a grounded question-answerer, and twelve topic curators.

### Codex, Gemini CLI, and other agents

```bash
git clone https://github.com/tirandagan/special-ed-teaching-brain.git
cd special-ed-teaching-brain
./install.sh --target codex      # or: gemini, claude, all
```

To remove it, run `./uninstall.sh` with the same `--target`.

## Use it from your agent

In Claude Code, type `/special-ed-teaching-brain` (with the plugin:
`/special-ed-teaching-brain:special-ed-teaching-brain`), or just mention
"Special Ed Teaching Brain" in your request. In other agents, ask them to use
the `special-ed-teaching-brain` skill.

You get the best answers when you include three things, and never a student's
name or other identifying details:

1. **The student, de-identified:** grade, what you see in class, strengths and
   interests, and what you have already tried.
2. **The plan:** the accommodations or goals in the student's IEP or 504 plan
   that apply to your class, if there is one.
3. **The goal:** what you want to change, and by when.

### Example prompts

**Attention and engagement**

```text
Use Special Ed Teaching Brain. A 3rd grader with ADHD drifts off during
independent reading after about five minutes. What can I try this week, and
how strong is the evidence for each idea?
```

```text
How do I keep an autistic 5th grader engaged in whole-class discussion
without forcing eye contact or calling on them cold?
```

**Motivation and behavior**

```text
Design a reward system for a 4th grader with ADHD that fades toward
self-monitoring over six weeks. Show me where rewards can backfire.
```

```text
An autistic 7th grader shuts down at every transition. Walk me through a
function-first way to understand it before I think about consequences.
```

```text
Our school uses a public clip chart. What does the evidence say, and what
could I use instead?
```

**University and young adulthood (ages 18-23)**

```text
My 18-year-old is autistic, gets strong grades, and just moved into a dorm.
He isn't connecting with other students and says no to everything I suggest.
What does the evidence say, and what should I do and not do?
```

```text
I'm autistic and in my first year of college. Can you run the self-assessment
with me and help me figure out what to work on?
```

**The IEP and the data**

```text
I'm the general education teacher on this student's IEP team. What am I
responsible for, and what should I bring to the meeting?
```

```text
What progress data can I realistically collect for a behavior goal with 28
other students in the room?
```

**Ask the brain**

```text
Is Zones of Regulation evidence-based? Cite your sources.
```

```text
A parent asked me whether vaccines cause autism. What does the research say,
and what is my role in that conversation?
```

```text
What changes when a student is both autistic and has ADHD?
```

### What you get back

Here is part of a real note from the vault,
[`Rewards and Intrinsic Motivation The Overjustification Debate`](assets/template-brain/wiki/concepts/Rewards%20and%20Intrinsic%20Motivation%20The%20Overjustification%20Debate.md):

> **For the Teacher.** Rewards do not automatically destroy a student's
> motivation, and they are not automatically harmless either. The two
> meta-analytic camps that fight over this question agree on one risky
> combination: an expected, tangible reward offered for doing a task the
> student already finds interesting. Use that as your working rule. Skip
> pay-per-engagement prizes for activities students already like, and keep
> simple, reachable incentives (with a written fade plan) for behaviors and
> tasks students do not find interesting. Deliver praise as information about
> what the student did, not as pressure. The single most important caveat is
> that nothing in the ledger tests overjustification in high-ability autistic
> students or in students with ADHD in a general education classroom, so treat
> this as a cautious reading of contested lab research and not as a verdict.
>
> - Tangible rewards were more detrimental for children (d = -0.39, 57
>   studies) than for college students (d = -0.27, 38 studies).
>   [t05-canon-008] #confidence/contested

Every note follows the same shape: For the Teacher, What the Evidence Says,
Who It Was Studied On, Classroom Moves (by grade band), Motivation Balance,
What It Does Not Prove, Tensions and Contested Points, Role Boundaries,
Related Notes, and Sources.

## What's inside

| Component | Count | What it holds |
|---|---:|---|
| [Topic notes](assets/template-brain/wiki/concepts/_index.md) | 78 | The teacher-facing guidance, about 204,000 words, grouped by 12 themes |
| [University topic notes](assets/template-brain/wiki/concepts/_index.md) | 20 | Ages 18-23 at US universities, for parents, educators, and students, about 53,000 words, grouped by 6 themes |
| [Canon](examples/sample-vault/wiki/sources/canon/) | 585 | One readable note per verified source: what it says, its link, and its confidence tag |
| [Source ledger](references/source-ledger.json) | 585 | The master record of every source and every verified claim |
| [Legal floor](references/current-requirements.md) | 1 | IDEA, Section 504, and FERPA duties for general education teachers, dated |
| [Flows](assets/template-brain/wiki/flows/_index.md) | 13 | Step-by-step guides: new-student support, behavior problem-solving, motivation-system design and fading, IEP and 504 meeting prep, progress monitoring review, and the student self-assessment with its question bank |
| [Open questions](assets/template-brain/wiki/questions/_index.md) | 9 | The research questions the brain was built to answer |
| [Evidence gaps](assets/template-brain/wiki/gaps/_index.md) | 8 | Where the research runs out, stated plainly |
| [Agents](agents/) | 13 | The grounded secretary plus twelve topic curators |
| [Evals](tests/eval_suite.json) | 19 | Test cases the brain must pass, 16 written for this domain |
| [Research pack](assets/template-brain/wiki/sources/research-pack-2026-12-08.md) | 1 | How every source was found and checked |
| [Confidence tags](references/CONFIDENCE_TAGS.md) | 4 | What `evidence-based`, `practitioner`, `contested`, and `folklore` mean |
| [Safety gates](references/safety-gates.md) | 1 | What the brain refuses to do, and why |

To browse it all in Obsidian, open the `examples/sample-vault/` folder as a
vault and start at [`wiki/index.md`](examples/sample-vault/wiki/index.md). Its
1,050 notes are joined by about 9,700 links, so the graph view shows how topics
and sources connect.

### Where the facts live

Every fact traces back to one file, the
[source ledger](references/source-ledger.json). Each of its 585 entries is one
source, with:

- a title naming the authors, year, and journal or publisher;
- a link and the date it was retrieved;
- the source type (primary research, government, standards body, practitioner);
- a confidence tag;
- the specific claims verified against it, each with the section it came from;
- notes on who was studied and what the source does not prove.

Topic notes cite ledger entries by id, such as `[t05-canon-008]`, and the
[canon](examples/sample-vault/wiki/sources/canon/) turns each entry into a
note you can read.

## By the numbers

The brain was built on 2026-12-08 in about four hours, from the first spec to
the v0.2.0 release package. The university extension (ages 18-23) and the
student self-assessment were added on 2026-12-26 by six research teams and three
verifiers.

**Sources and citations**

- **585 verified sources**: 389 primary research, 56 government, 38 practitioner,
  37 authority, 31 official, 19 standards-body, 8 supporting, 7 market.
- **2,400 verified claims** recorded against those sources.
- **5,495 citations** inside the 78 K-8 topic notes, drawing on 438 of the
  original 459 sources (6,033 citations across the whole brain), counted at
  the v0.2.0 build.
- **Confidence mix:** 174 evidence-based, 300 practitioner, 99 contested, and
  12 folklore sources.
- **20 research teams**: 18 topic teams (six of them for the university
  extension), a market team, and a case-example team.

**Tokens used to build it**

| Who did the work | Model calls | Tokens |
|---|---:|---:|
| Claude Code lead agent (Claude Opus 5.5) | 328 | 109.4 million |
| Claude Code research and writing agents (Claude Sonnet 5.5) | 3,982 | 916.2 million |
| Antigravity research agents (Claude Sonnet 5.5) | 634 | 36.0 million |
| **Total** | **4,944** | **about 1.06 billion** |

About 97.6% of those tokens (1.04 billion) were cache reads: agents re-reading
context they had already loaded, which costs far less than new input. New
input came to about 20.9 million tokens and output to about 4.1 million. The
counts come from the local Claude Code and Antigravity session logs for the
build; later maintenance is not included.

## How it stays honest

- **Dated sources:** 585 sources sit in the
  [source ledger](references/source-ledger.json). Each has a URL, a retrieved
  date, a confidence level, notes on who was studied, and a refresh date for
  living documents.
- **Independent fact-check:** the original 14 research teams gathered the sources, and a
  fresh-context verifier then re-opened every link and checked every claim
  against the source. Nothing was dropped, and 244 of the 446 original entries
  were corrected: most corrections narrowed a claim to what the source showed,
  fixed a citation detail, or swapped a mirror link for the official one.
  For the university extension, three verifiers re-opened all 137 captured
  sources: none was dropped, 30 were corrected, 6 confidence tags were lowered,
  and 11 duplicates were merged, leaving 126 new entries.
- **Population labels:** every note says whether its evidence came from
  autistic, ADHD, or co-occurring students, at what age, in what setting.
- **Contested and folklore labels:** contested ideas and myths are marked as
  such, never stated as fact. The ABA debate and the rewards debate are shown
  from both sides.
- **Primary research over agency pages:** the vaccine myth rests on Hviid et al.
  (2019) and Taylor et al. (2014). A current US government web page that
  disputes the finding is recorded separately as government communication, not
  research.
- **Case examples are labeled:** Newmark School (Scotch Plains, NJ) appears in
  ten notes as a practitioner case example. No published framework by its
  founders and no outcome study of its model were found, and the notes say so.
- **Tests:** 49 offline evals and the pipeline test suite run in CI.

## Reference

### Buyer

General education teachers in K-8 inclusion classrooms, plus the co-teachers,
paraprofessionals, and instructional coaches who support them, who have
autistic and ADHD students on IEPs or 504 plans. They want practical, sourced,
age-appropriate strategies for attention, motivation, behavior, academics, and
progress data, with clear limits on what belongs to the special education
team, the family, and clinicians. The 18-23 university extension also serves parents of autistic young adults, college disability services, advisors and residence life staff, and autistic students themselves.

### Outputs

Your agent can draft these from the notes:

- Student Strengths and Support Profile (de-identified)
- Attention and Engagement Plan
- Motivation and Reinforcement Plan with a fading schedule
- Daily Report Card and Self-Monitoring Kit
- Behavior Problem-Solving Brief (ABC summary, function hypothesis, lagging skills, antecedent and replacement-skill strategies) for the IEP team
- Regulation and De-escalation Plan
- Accommodations Implementation Map (each IEP or 504 accommodation mapped to classroom routines)
- IEP and 504 Meeting Prep Brief for general education teachers
- Progress Monitoring Plan with data sheets, graphs, and decision rules
- Family Communication Drafts (strengths-based)
- Strategy Evidence Cards (practice, confidence tag, population, age band, setting, boundary conditions, sources)
- Myth-Check Report
- Student Self-Assessment Results and Self-Help Plan (ages 18-23)

### Boundaries

V1 is advisory and read-only. It does not diagnose students, advise on
medication, or give legal advice; those decisions belong to clinicians,
families, and IEP or 504 teams. It never recommends restraint, seclusion, or
taking away recess, meals, bathroom access, or movement breaks as punishment.
It stores no student-identifying data and no credentials. If a situation
suggests abuse, neglect, self-harm, or danger, it points to mandated-reporting
and crisis procedures. It does not re-host books or paywalled papers; it gives
summaries, links, and short verified quotes only. The full list is in
[Product Boundaries](docs/PRODUCT_BOUNDARIES.md).

### Maturity gates

1. Scaffolded: the product shell, vault, source pack, scripts, tests, and demo exist.
2. Researched: dated, trustworthy sources replace placeholder research.
3. Domain-adapted: domain-authored evals pass against the real notes.
4. Demo-verified: the sample vault regenerates deterministically, and notes cite sources.
5. Market-ready: the audit score is at least 90, with no critical failures.

Scores are capped by maturity, so a scaffold cannot become market-ready by
editing markdown alone.

### Research policy

Use official, primary, or publisher sources first. Use practitioner or market
sources only as supporting evidence. Every source goes in the
[source ledger](references/source-ledger.json); prose-only research notes do
not count. Federal law and guidance are re-checked monthly (next: 2027-01-07);
clearinghouses and practice guidelines quarterly (next: 2027-03-08). State law
varies and is never encoded as universal.

## Contributing and support

Special Ed Teaching Brain was created by Tiran Dagan (tdagan@stevens.edu).

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SUPPORT.md](SUPPORT.md), or open a
GitHub issue. Licensed under Apache-2.0; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for cited works.
