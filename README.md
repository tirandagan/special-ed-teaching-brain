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

> **Status:** maturity `market-ready`. The Brainstein audit scores it 100
> (SSS+), and its 459 dated sources were verified fresh on 2026-12-08. It is
> advisory and read-only: it explains and drafts, but it never diagnoses,
> gives medication or legal advice, stores student data, or publishes anything.

## What it does

- **Answers teacher questions with citations.** 78 topic notes cover autism,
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

## Quick start

You need Python 3.11 or newer. There are no runtime dependencies. Obsidian is
optional, for browsing the knowledge vault.

### Option A: Claude Code plugin (recommended)

Run these inside Claude Code:

```text
/plugin marketplace add tirandagan/special-ed-teaching-brain
/plugin install special-ed-teaching-brain@tirandagan-special-ed-teaching-brain
```

Then run `/reload-plugins` or restart Claude Code. The plugin adds the
`special-ed-teaching-brain` skill and its subagents: `special-ed-teaching-secretary`,
a grounded question-answerer, and twelve topic curators.

### Option B: the install script (Claude Code, Codex, Gemini CLI, and others)

```bash
git clone https://github.com/tirandagan/special-ed-teaching-brain.git
cd special-ed-teaching-brain
./install.sh                     # Claude Code: ~/.claude/skills/special-ed-teaching-brain
./install.sh --target codex      # Codex and .agents runtimes
./install.sh --target gemini     # Gemini CLI
./install.sh --target all        # every supported runtime
./install.sh --target custom --path <your-agent-skill-root>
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
`Rewards and Intrinsic Motivation The Overjustification Debate`:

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

## Run the tools directly

The agent runs these for you, but they also work on their own. Run them from
the repo or the installed skill folder:

```bash
# Run the offline evals (19 cases, 16 written for this domain)
python3 scripts/eval_brain.py --json

# Check the vault's notes, links, and frontmatter
python3 scripts/lint_vault.py --vault assets/template-brain --template

# Audit the brain and require market-ready maturity
python3 scripts/audit_brain.py --require market-ready
```

## Browse the knowledge in Obsidian

Open `examples/sample-vault/` in Obsidian and start at `wiki/index.md`. The
vault holds:

- the 78 topic notes, plus a source note generated for each captured ledger
  entry;
- 11 flows, including new-student support, behavior problem-solving,
  motivation-system design and fading, IEP and 504 meeting prep, and progress
  monitoring review;
- the open questions, evidence gaps, and experiments;
- the dated research pack that records how every source was checked.

The clean, distributable vault is `assets/template-brain/`. Every topic note
carries a confidence tag: `evidence-based`, `practitioner`, `contested`, or
`folklore`.

To start your own vault for a school or a team:

```bash
python3 -m pip install -e .
special-ed-teaching-brain new acme --client-name "Acme Elementary" --owner "Your Name" --out-dir ~/special-ed-teaching-brain-vaults
special-ed-teaching-brain ingest --vault ~/special-ed-teaching-brain-vaults/acme --file tests/fixtures/sample-source.md
special-ed-teaching-brain synthesize --vault ~/special-ed-teaching-brain-vaults/acme
special-ed-teaching-brain report --vault ~/special-ed-teaching-brain-vaults/acme --html-only
```

## How it stays honest

- **Dated sources:** 459 sources sit in `references/source-ledger.json`. Each
  has a URL, a retrieved date, a confidence level, notes on who was studied,
  and a refresh date for living documents.
- **Independent fact-check:** 14 research teams gathered the sources, and a
  fresh-context verifier then re-opened every link and checked every claim
  against the source. Nothing was dropped, and 244 of the 446 original entries
  were corrected: most corrections narrowed a claim to what the source showed,
  fixed a citation detail, or swapped a mirror link for the official one.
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
- **Tests:** 19 offline evals and the pipeline test suite run in CI.

## Reference

### Buyer

General education teachers in K-8 inclusion classrooms, plus the co-teachers,
paraprofessionals, and instructional coaches who support them, who have
autistic and ADHD students on IEPs or 504 plans. They want practical, sourced,
age-appropriate strategies for attention, motivation, behavior, academics, and
progress data, with clear limits on what belongs to the special education
team, the family, and clinicians.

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

### Boundaries

V1 is advisory and read-only. It does not diagnose students, advise on
medication, or give legal advice; those decisions belong to clinicians,
families, and IEP or 504 teams. It never recommends restraint, seclusion, or
taking away recess, meals, bathroom access, or movement breaks as punishment.
It stores no student-identifying data and no credentials. If a situation
suggests abuse, neglect, self-harm, or danger, it points to mandated-reporting
and crisis procedures. It does not re-host books or paywalled papers; it gives
summaries, links, and short verified quotes only.

### Maturity gates

1. Scaffolded: the product shell, vault, source pack, scripts, tests, and demo exist.
2. Researched: dated, trustworthy sources replace placeholder research.
3. Domain-adapted: domain-authored evals pass against the real notes.
4. Demo-verified: the sample vault regenerates deterministically, and notes cite sources.
5. Market-ready: the audit score is at least 90, with no critical failures.

Scores are capped by maturity, so a scaffold cannot become market-ready by
editing markdown alone. Check the current state with
`python3 scripts/audit_brain.py --require market-ready`.

### Research policy

Use official, primary, or publisher sources first. Use practitioner or market
sources only as supporting evidence. Record evidence in
`references/source-ledger.json`; prose-only research notes do not count.
Federal law and guidance are re-checked monthly (next: 2027-01-07);
clearinghouses and practice guidelines quarterly (next: 2027-03-08). State law
varies and is never encoded as universal.

### Release

```bash
python3 scripts/package_release.py --version 0.2.0
python3 scripts/package_release.py --version 1.0.0 --release-type market-ready
```

Release packaging scans for secrets, local paths, symlinks, untracked drift,
and unsafe ZIP entries before it writes `dist/RELEASE_MANIFEST.json` and
`dist/SHA256SUMS`. A market-ready release also runs `scripts/audit_brain.py`.

## Contributing and support

Special Ed Teaching Brain was created by Tiran Dagan (tdagan@stevens.edu).

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SUPPORT.md](SUPPORT.md), or open a
GitHub issue. Licensed under Apache-2.0; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for cited works.
