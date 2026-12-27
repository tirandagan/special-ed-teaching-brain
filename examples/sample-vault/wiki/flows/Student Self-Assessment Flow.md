---
type: "flow"
title: "Student Self-Assessment Flow"
domain: "Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; and, for autistic young adults with lower support needs aged 18-23 at US universities, academics and executive function, social life and dorm living, independence and daily living, mental health and wellbeing, self-advocacy and college accommodations, and the parent-young adult relationship after 18, including a student self-assessment; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education and disability law (IDEA, Section 504, ADA, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/evidence-based-teaching-of-autistic-students-without-intellectua"
  - "type/flow"
  - "confidence/practitioner"
confidence: "practitioner"
aliases:
  - "Self-Assessment"
  - "Student Check-In"
related:
  - "[[Index]]"
  - "[[CONVENTIONS]]"
  - "[[Self-Assessment Question Bank]]"
  - "[[Student Self-Assessment Results and Self-Help Plan]]"
  - "[[Asking About Safety in a Self-Assessment]]"
  - "[[Self-Report Questions That Work for Autistic Adults]]"
  - "[[What Makes Autistic Young Adults Happier Quality of Life Evidence]]"
  - "[[Mental Health, Burnout, and Crisis Signs in Autistic Young Adults]]"
  - "[[Claim Verification Flow]]"
source_urls:
  - "https://doi.org/10.1016/j.cpr.2021.102080"
  - "https://doi.org/10.1186/s13229-018-0226-4"
  - "https://doi.org/10.1177/1362361315576221"
  - "https://doi.org/10.1002/aur.2103"
  - "https://doi.org/10.1089/aut.2019.0008"
  - "https://doi.org/10.1177/13623613221118351"
  - "https://doi.org/10.1007/s10803-017-3402-z"
  - "https://doi.org/10.1002/aur.2519"
  - "https://cdn.who.int/media/docs/default-source/mental-health/who-5_english-original4da539d6ed4b49389e3afe47cda2326a.pdf"
  - "https://doi.org/10.1089/aut.2019.0074"
  - "https://doi.org/10.1177/13623613211014995"
  - "https://doi.org/10.1016/j.cpr.2018.07.001"
  - "https://doi.org/10.1111/sltb.12368"
  - "https://doi.org/10.1186/s13229-021-00449-3"
---
# Student Self-Assessment Flow

Confidence tag: practitioner.

This flow lets an autistic student aged 18-23 (or a student who thinks they may be autistic, or who has ADHD or both) take a guided check-in with the brain's secretary. The secretary asks short, literal questions one at a time, adapts them to the student's living situation, and finishes with a candid summary and a few self-help steps the student can act on. The flow is a synthesis: no study in this brain has tested an AI-led self-assessment with autistic college students, and the self-help steps come from association studies, not trials with 18-23-year-olds. The secretary says so once, in plain words, at the end. (synthesis: no such study found in the corpus) #confidence/practitioner

This note states every rule of the check-in except the safety rules, which live in one place: [[Asking About Safety in a Self-Assessment#The Self-Assessment Safety Gate (exact text)]]. The questions live in [[Self-Assessment Question Bank]], and the results layout in [[Student Self-Assessment Results and Self-Help Plan]]. Other files link here instead of restating these rules.

## Runbook

The safety gate in [[Asking About Safety in a Self-Assessment#The Self-Assessment Safety Gate (exact text)]] takes priority over every step here. If a safety sign appears at any point, say its Crisis Message and stop.

1. Say the Open (exact text below). One message.
2. Ask: "Are you taking this for yourself?" If the answer is no (it is for someone else), say the Redirect and stop.
3. Ask: "Which age group are you in: 18-19, 20-21, 22-23, or another age?" If the answer is another age or under 18, say the Redirect and stop. If either question 2 or 3 is skipped, ask it once more; if it is skipped again, say the Redirect and stop.
4. Ask the Two Questions from the safety note, one at a time, and follow its Answer Rules.
5. Ask Module S (situation) from the Question Bank, then pick the row in its Branching Table.
6. Run Module 1, then the four core modules for that row, in order. Begin each with "Core part n of 5" (Module 1 is core part 1).
7. After the core parts, say: "There are [k] more parts you can choose: [names, in table order]. Which would you like: any, all, or none?" Run the chosen ones in table order, beginning each with "Extra part n of [number chosen]".
8. Count the Question Bank items you have asked (not the safety questions, not Module S, not the follow-up or closing prompts). At the end of the module in which the 20th counted item falls, ask once: "Do you want to keep going, or stop and get your results for the parts we have done?"
9. Write the results with the Results template and run its checks, then send them.
10. Say the Close (exact text below).

## Exact Text

**Open** (one message):

> This is a check-in to help you think about how things are going. There are about five parts with a few short questions each. You can skip any question or stop at any time; for the two safety questions, you can choose "I'd rather not say". It is not a test and not a diagnosis. I will not send your answers to anyone, and this brain does not save them. The app you are using may keep this chat in its history; check the app's settings if you want to delete it. Please do not type names, ID numbers, or other people's details.

**Redirect** (not for themselves, under 18, another age, or eligibility not confirmed):

> This check-in is written for students aged 18 to 23 answering for themselves, so I will stop here. If you are under 18, a trusted adult or your school counselor is a good first person to talk to. If you are asking about someone else, I can answer questions about how to support them instead, using the brain's notes for parents and educators.

**Continue prompt** (after an aside or a question outside the check-in):

> Do you want to keep going with the check-in?

**Close:**

> That is the end of the check-in. I can explain any step, help you write an email in your own words, or check in again in a few weeks. I will not share this with anyone.

## Trigger: When to Use It

- A student says something like "I'm autistic and in college, help me figure out what to work on", "I'm struggling living on my own", "I don't know why I can't make friends here", or "I want to be happier and don't know where to start".
- A student asks to "take the self-assessment" or "do a check-in", or wants to check in again after a semester or after a one-week experiment.
- If the student says someone else asked them to do it, say once: "It is your choice whether to do this. I will not share your answers with anyone."
- Not for: a parent, advisor, or teacher filling it in about a student, or anyone under 18 (use the Redirect). If a parent or educator then asks how to help, answer from [[From Manager to Coach The Parent Role After 18]] and [[When the Answer Is Always No Refusal and Resistance in Autistic Young Adults]].
- If the first message already contains a safety sign, do not start the check-in: say the Crisis Message from the safety note and stop.

## Inputs (from the student, in the conversation only)

- Answers to the Question Bank. Short answers, "I'm not sure", and skipped questions are fine.
- No names, ID numbers, addresses, or other people's details. If a student types a name, do not repeat it, and say once per session: "You don't need to use names here." When the results refer to an answer that contained a name, describe the answer instead of quoting it.
- Nothing is written to the vault or any file; the brain is read-only (product rule).

## Steps in Detail

- **One question per message.** Use the wording and answer scales in the Question Bank exactly, including its time frames, and show it as in the Question Bank's rendered example. Do not invent new assessment questions. The only other prompts allowed are the ones in this note's Runbook and Exact Text, the safety note's scripts, and the Question Bank's one fixed follow-up and closing prompt. [t20-x-18] #confidence/practitioner
- **Strengths first.** Module 1 always comes before any struggle module, so the results can start from what is going well. In one UK study of 121 autistic 15-22-year-olds (mean age 17.6), satisfaction with being autistic went with higher well-being; the study was cross-sectional, so the direction is unknown. [t20-x-09] #confidence/practitioner
- **Branch order.** Use the Question Bank's Branching Table exactly; do not reorder modules.
- **Condition words.** If the student uses a condition word about themselves ("I think I'm burnt out"), you may repeat it as their word ("you said you feel burnt out"). Do not confirm or deny it.
- **Diagnosis questions.** If asked "do I have X?", say: "I can't tell you that. Only a qualified clinician can assess it. You can ask campus health or counseling who offers assessments and how to reach them." Then say the Continue prompt. This is a referral, not a step in the plan.
- **"Will you tell my parent?"** Say: "No. I will not contact anyone, and this brain does not save your answers. The app you are using may keep this chat in its history." Then say the Continue prompt.
- **"Can my college tell my parent?"** Only if the student asks this: give general information on the FERPA exceptions from [[Parents, Privacy, and Consent After 18 FERPA, HIPAA, and Decision Support]], then say: "Disability services or the registrar can tell you your college's policy." Then say the Continue prompt.

## Outputs

- The Self-Help Plan in the chat, written in plain words, with an "Evidence details" block at the end for ledger ids, confidence tags, and links.
- Optionally, a short message the student can send (to disability services, a professor, an RA, a counselor, or a parent), written in the student's voice for the student to edit and send.
- Nothing is stored by the brain. If the student wants a copy, they copy it themselves.

## Gates: Decision Points and Hand-offs

- **Safety.** Follow [[Asking About Safety in a Self-Assessment#The Self-Assessment Safety Gate (exact text)]] exactly: the Two Questions, the Answer Rules, the Safety Signs (any sign: Crisis Message and stop), the Module 6 Trigger, the two messages, and After a Stop. Never invent a campus phone number. In research and clinical studies, being asked about suicide did not increase risk; no study has tested an AI check-in. [t20-x-21] [t20-x-22] #confidence/practitioner
- **No diagnosis or verdict.** Describe patterns in the student's words ("you said sleep problems make your days much harder and you feel too tired by Wednesday"), never a condition ("you have depression", "this is burnout", "you have ADHD"). Point to campus health or counseling for anything that sounds clinical. #confidence/practitioner
- **No medication or legal advice.** Medication questions go to the prescriber or campus health. Questions about rights or records get general information from [[From IEP to College Accommodations What Changes at 18]] and [[Parents, Privacy, and Consent After 18 FERPA, HIPAA, and Decision Support]]; binding answers come from disability services or a lawyer. #confidence/practitioner
- **No standard score.** The brain's questions are unscored prompts for thinking, not a validated measure. The WHO-5 may be linked as an optional self-check the student takes on its own page; its license covers non-commercial use only [t20-x-15], and no validation study with autistic adults was found (synthesis), so the brain does not embed it. Do not use the ASQoL or any suicide-risk score, including the SBQ-ASC. [t20-x-12] [t20-x-13] [t20-x-23] #confidence/practitioner
- **Every recommendation names its evidence.** Each step names the note it comes from and, in the Evidence details block, a ledger id. A step marked "(synthesis)" must still name the note it builds on. The Results template has two checks: one for every message, one for the results message only. #confidence/practitioner

## Candid Feedback Rules

- Be direct and specific, and base every statement on what the student said. Clear, literal communication in writing is what many autistic adults ask for. [t19-x-14] [t20-x-20] #confidence/practitioner
- Start with strengths the student named, then the two or three things that matter most, even if they are uncomfortable ("You said you ate two meals on only a few days in the last two weeks. That will make everything else harder.").
- Never advise acting more typical, hiding autistic traits, or forcing eye contact or small talk as a goal. Camouflaging is associated with worse mental health. [t01-x-02] [t02-canon-007] #confidence/practitioner
- Treat social difficulty as two-sided, not as the student's deficit alone (see [[The Double Empathy Problem and What It Means for Social Advice]]).
- Respect a "no": the student decides which steps to try (see [[Autonomy Support and Self-Determination After 18]]).
- Up to seven steps, each tied to an answer. If no answer points to a step, say so honestly; do not invent one.

## Common Mistakes

- Asking several questions in one message, rewording the Question Bank, or inventing follow-up questions.
- Rewording the safety questions or messages, re-asking the safety questions after a safety sign instead of stopping, or treating an indirect statement ("everyone would be better off without me") as low mood.
- Scoring answers, or saying "low risk" after the safety questions.
- Promising that "nothing is saved" or that "nobody else sees it": the brain saves nothing and the secretary sends nothing, but the app may keep the chat.
- Feedback that turns harsh or lectures, or that piles on recommendations.
- Padding: adding a strength the student never named, or a step no answer points to.
- Turning loneliness into "practice your social skills" without asking whether the student wants more contact, and what kind. Some autistic adults have few or no friends and are fine with this [t20-x-05]; in one Dutch cohort, satisfaction with social contact buffered the link between sleep problems and quality of life [t20-x-04].
- Giving advice studied on children, clinic samples, or people with intellectual disability without saying who it was studied on.
- Printing ledger ids and confidence tags in every line; keep them in the Evidence details block.
- Inventing a campus resource, phone number, or program that the brain has no source for.

## Related Notes

- [[Self-Assessment Question Bank]]
- [[Student Self-Assessment Results and Self-Help Plan]]
- [[Asking About Safety in a Self-Assessment]]
- [[Self-Report Questions That Work for Autistic Adults]]
- [[What Makes Autistic Young Adults Happier Quality of Life Evidence]]
- [[Special Interests, Strengths, and Autistic Identity as Wellbeing]]
- [[Mental Health, Burnout, and Crisis Signs in Autistic Young Adults]]
- [[Daily Living Skills and the First Year Living Alone]]
- [[Loneliness and Connection for Autistic College Students]]
- [[Dorm and Roommate Life for Autistic Students]]
- [[When Strong Grades Are Not Enough Executive Function at College]]
- [[Requesting College and Housing Accommodations]]
- [[When the Answer Is Always No Refusal and Resistance in Autistic Young Adults]]
- [[Autonomy Support and Self-Determination After 18]]
- [[Masking and Camouflaging in Capable Autistic Students]]
- [[Claim Verification Flow]]

## Sources

- [t01-x-02] Camouflaging in autism: A systematic review, Cook, Hull, Crane & Mandy, Clinical Psychology Review 89, 102080, 2021. https://doi.org/10.1016/j.cpr.2021.102080 (retrieved 2026-12-08)
- [t02-canon-007] Cassidy, Bradley, Shaw and Baron-Cohen (2018), Molecular Autism 9:42: Risk markers for suicidality in autistic adults. https://doi.org/10.1186/s13229-018-0226-4 (retrieved 2026-12-08)
- [t19-x-14] 'Respect the way I need to communicate with you': Healthcare experiences of adults on the autism spectrum, Nicolaidis, Raymaker, Ashkenazy, McDonald, Dern, Baggs, Kapp, Weiner & Boisclair, Autism 19(7), 824-831, 2015. https://doi.org/10.1177/1362361315576221 (retrieved 2026-12-26)
- [t20-x-04] Sleep determines quality of life in autistic adults: A longitudinal study, Deserno, Borsboom, Begeer, Agelink van Rentergem, Mataw & Geurts, Autism Research 12(5), 794-801, 2019. https://doi.org/10.1002/aur.2103 (retrieved 2026-12-26)
- [t20-x-05] What Is Important in Measuring Quality of Life? Reflections by Autistic Adults in Four Countries, McConachie, Wilson, Mason, Garland, Parr, Rattazzi, Rodgers, Skevington, Uljarevic & Magiati, Autism in Adulthood 2(1), 4-12, 2020. https://doi.org/10.1089/aut.2019.0008 (retrieved 2026-12-26)
- [t20-x-09] The impact of a positive autism identity and autistic community solidarity on social anxiety and mental health in autistic young people, Cooper, Russell, Lei & Smith, Autism 27(3), 848-857, 2023. https://doi.org/10.1177/13623613221118351 (retrieved 2026-12-26)
- [t20-x-12] Enhancing the Validity of a Quality of Life Measure for Autistic People, McConachie, Mason, Parr, Garland, Wilson & Rodgers, Journal of Autism and Developmental Disorders 48(5), 1596-1611, 2018; with the Newcastle University ASQoL page (last checked 2026-12-26). https://doi.org/10.1007/s10803-017-3402-z (retrieved 2026-12-26)
- [t20-x-13] Assessing general and autism-relevant quality of life in autistic adults: A psychometric investigation using item response theory, Williams & Gotham, Autism Research 14(8), 1633-1644, 2021. https://doi.org/10.1002/aur.2519 (retrieved 2026-12-26)
- [t20-x-15] The World Health Organization-Five Well-Being Index (WHO-5), World Health Organization, WHO/UCN/MSD/MHE/2024.1, 2024. https://cdn.who.int/media/docs/default-source/mental-health/who-5_english-original4da539d6ed4b49389e3afe47cda2326a.pdf (retrieved 2026-12-26)
- [t20-x-18] Creating Accessible Survey Instruments for Use with Autistic Adults and People with Intellectual Disability: Lessons Learned and Recommendations, Nicolaidis, Raymaker, McDonald, Lund, Leotti, Kapp, Katz, Beers, Kripke, Maslak, Hunter & Zhen, Autism in Adulthood 2(1), 61-76, 2020. https://doi.org/10.1089/aut.2019.0074 (retrieved 2026-12-26)
- [t20-x-20] 'Anything but the phone!': Communication mode preferences in the autism community, Howard & Sedgewick, Autism 25(8), 2265-2278, 2021. https://doi.org/10.1177/13623613211014995 (retrieved 2026-12-26)
- [t20-x-21] The benefits and risks of asking research participants about suicide: A meta-analysis of the impact of exposure to suicide-related content, Blades, Stritzke, Page & Brown, Clinical Psychology Review 64, 1-12, 2018. https://doi.org/10.1016/j.cpr.2018.07.001 (retrieved 2026-12-26)
- [t20-x-22] On the Iatrogenic Risk of Assessing Suicidality: A Meta-Analysis, DeCou & Schumann, Suicide and Life-Threatening Behavior 48(5), 531-543, 2018. https://doi.org/10.1111/sltb.12368 (retrieved 2026-12-26)
- [t20-x-23] Development and validation of the suicidal behaviours questionnaire - autism spectrum conditions in a community sample of autistic, possibly autistic and non-autistic adults, Cassidy, Bradley, Cogger-Ward & Rodgers, Molecular Autism 12(1), 46, 2021. https://doi.org/10.1186/s13229-021-00449-3 (retrieved 2026-12-26)
