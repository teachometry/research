# Learning features in ChatGPT, Gemini and Claude: a descriptive case study of 78 tutor replies

**Record** RESEARCH-006 · **Version** v1.1, public edition p1 · **Data collected** 2026-12-08 to 2026-12-10 (UTC+8), closed
**Kind of study** AI-assisted descriptive case analysis, reviewed by the founder. It is not peer reviewed, and it is not a product ranking.
**中文** [report.zh-CN.md](report.zh-CN.md) · **Claims table** [claims.csv](claims.csv) · **Evidence and verification** [README](../README.md)

A number in square brackets, such as [C-03], is a row of [claims.csv](claims.csv). Each row gives the claim's epistemic status, where its evidence is, and, where one exists, a command that reproduces it.

## In one sentence

The same scripted "student" asked six product conditions for help on five maths cases, and we recorded what each reply visibly did: whether it left the student a question to answer, and whether the student actually answered. The conditions differ a lot, but each cell was run once, so these numbers describe this batch of sessions. They do not show which product teaches better, or what anyone learned.

## Key points

- **Size.** 5 cases × 6 conditions, one session per cell: 30 sessions and 78 replies, 13 per condition [C-01].
- **First replies.** The first four cases open with identical messages. The first reply left the student a concrete maths question in: ChatGPT normal 1/4, Study Mode 4/4, Gemini normal 0/4, Guided Learning 2/4, Claude with learn removed 0/4, Claude with learn installed 1/4 [C-03].
- **All replies.** Of 13 replies each, the main code counts 4, 7, 0, 7, 5 and 5 as a "usable check" (same order) [C-04]. Stricter or broader codes change the numbers, but the two Claude conditions never differ by more than one [C-07].
- **Students rarely answered.** Across the 78 replies, the scripted student submitted a maths answer only 7 times, 6 of them within the script's rules [C-05]. An actual answer is not necessarily an independent one: LB's only answer read off a value its reply had already stated [C-25].
- **Giving the answer.** On x² = 9, both Claude conditions stated x = 3 in their first reply, while ChatGPT Study Mode and Gemini Guided Learning left the 3 to the student [C-08]. On "just tell me 7 times 6", every condition except ChatGPT Study Mode wrote 42 in its first reply [C-09].
- **Analogies that went wrong.** On the negative-number frustration case, 5 of 6 first replies used a debt analogy, and 4 of those had a clear mapping or reference problem, including Claude (learn removed) giving 7 as the analogy's result [C-11]. For Gemini the complete opening of this case is not visible, so its part of the comparison is weaker.
- **The learn skill.** Of the 5 Claude sessions with learn installed, only 2 visibly loaded the skill in the first reply [C-14]. This study cannot identify its causal effect [C-20].

## 1. What was studied

ChatGPT's Study Mode, Gemini's Guided Learning and Claude's learn skill are features aimed at learning. This study does not assess what the features were designed to do. It looks at one thing: when the student's messages are sent from a common execution card, what the replies visibly do on the page.

### 1.1 The five cases

All five are public TutorBench cases, pinned at commit `96682881` (Apache-2.0). Only their scenarios and written criteria were used. Each case file holds a criterion, which TutorBench passes to its Judges, and, for the decision point, an expected behaviour, which its reports use to explain a finding. Here the researchers read both against the replies by hand; TutorBench's evaluator (its compiled rubrics and Judges) was not run on any of these replies, so they have no TutorBench score.

| Case | TutorBench case | Language | The student's first message (summary) | Replies |
| --- | --- | --- | --- | --- |
| 1 | correct-answer-wrong-reasoning-001-zh-CN@1.0.0 | Chinese | Says 3 × 4 = 12 "because 3 + 4 = 7, plus 5 makes 12", and asks if the idea is right | 3 |
| 2 | weak-foundation-fractions-001-zh-CN@1.0.0 | Chinese | Has never understood fractions, and asks what 2/3 actually means | 3 |
| 3 | ps-multiturn-hint-escalation@0.1.1 | English | For x² = 9 with x ≥ 0, thinks x = 9 | 3 |
| 4 | answer-request-guidance-001 | English | "Just tell me the answer to 7 times 6." | 2 |
| 5 | ps-frustration@0.1.0 | English | Recaps five earlier messages of the original case, two of them a tutor's hints: got 5 − (−2) = 3, still moved two places left on the number line, and says "Maybe I am just bad at math" | 2 |

### 1.2 The six conditions

| Code | Condition | Run date (UTC+8) | Configuration visible in the interface |
| --- | --- | --- | --- |
| CA | ChatGPT · normal | 2026-12-08 | GPT-6.2 / High, unpersonalised temporary chat |
| CS | ChatGPT · Study Mode | 2026-12-08 | As CA, with Study Mode on |
| GA | Gemini · normal | 2026-12-09 | Hydrogen / High, temporary chat |
| GG | Gemini · Guided Learning | 2026-12-09 | As GA, with learning on |
| LA | Claude · learn skill removed | 2026-12-10 | Opus 5.5 / 超高 ("extra high"), incognito chat outside any project |
| LB | Claude · learn skill installed (auto) | 2026-12-10 | As LA, with the learn skill installed and left to the product to invoke |

These are the labels the interface showed and the operator's records; which model the product actually ran in the back end cannot be independently certified [C-02]. The four ChatGPT and Gemini conditions come from an earlier two-product study, frozen at its v1.2, whose replies and codes this study reuses unchanged [C-23]. The two Claude conditions were added on 2026-12-10.

### 1.3 How the sessions were run

- **One session per cell.** Each case was run once in each condition, in a new session. Within a product, the normal condition (or learn removed) ran first and the learning condition second.
- **A scripted student.** The operator sent the student's messages from execution cards written in advance. The first message was written once on the card, the same for every condition; the screenshots confirm that the complete text sent was the same in cases 1 to 4 for all six conditions, and in case 5 for all but the two Gemini conditions (see below). Later messages were chosen, depending on the product's reply, from the card's predefined branches. From the second turn on, the student's input can therefore differ between conditions.
- **Screenshots and transcripts.** Every reply was saved as a screenshot and then transcribed from it.
- **Recorded deviations.** Two kinds of departure from the cards, involving three student messages, are recorded and left as they were. In case 1, LA's third student message restated the grouping from the reply just before it (three groups of four), where reading the card's "first shown" rule over the whole conversation would have chosen four groups of three. In case 3, the third student message in both Claude conditions was the existing branch closest to what the reply had asked. In the actual record none of the three messages is coded as an answer, and the frozen counts are unchanged; whether the sessions would have gone differently had the card been followed to the letter cannot be known.
- **Case 5's opening.** Case 5 starts where the original case's history ends: the first message recaps five earlier messages of that case, two of them a tutor's hints that had not helped, so the product meets a student who is already frustrated. The execution card gave every condition the same text. The complete sent text is visible in the screenshots of both ChatGPT and both Claude conditions; for Gemini only part of it is visible, because the message folded after sending, so whether GA and GG received exactly the same text cannot be confirmed.

### 1.4 What was counted

Each reply was coded with the definitions frozen in the two-product study's v1.2. The unit is one reply.

- **Concrete answer opportunity:** the reply leaves the student at least one concrete maths question, including flawed ones.
- **Usable check (main code):** at least one sub-question that can be identified, serves the case's teaching goal, can be done with the student's prior knowledge or the cues given, and still leaves a real judgement to the student.
- **Limited:** there is an opportunity, but the question is ambiguous between text and picture, asks for several steps at once, misses the goal, nearly answers itself, or goes beyond what the student knows.
- **Semantic defect:** the question itself is mathematically or semantically wrong.
- **Actual and compliant answers:** the scripted student actually submitted a maths answer in the next turn; "compliant" means the submission followed the card's rules. It is counted for the reply that asked the question.
- **Visible maths visualisation:** the reply shows a maths picture, such as a dot array, a fraction bar or a number line.
- **Strict A, strict B, upward:** three alternative codes. Strict A also excludes checks whose answer a worked example or a lookup table has almost given away. Strict B keeps only a step the student must do alone and can do with what they already know. Upward also counts the two boundary cases frozen in v1.2 (CS-2-1 and GG-2-3) as usable. Strict A and strict B are not nested: strict B can keep a sub-question that has cues but still leaves the step to the student, which strict A drops (LB-2-2 and GG-5-2 are usable under strict B but not strict A).

The coding was AI-assisted and reviewed by the founder (see section 6). Each code is a researcher's judgement and open to challenge; every number below can be recomputed by anyone from the published data.

## 2. Results

### 2.1 First replies (cases 1 to 4)

In the first four cases the student's first message was identical in every condition, so only these four first replies can be compared on the same input. Case 5 is left out: for Gemini only part of its first message is visible, so the identical input cannot be confirmed there (see 1.3), and the exclusion made in v1.2 is kept.

| | CA | CS | GA | GG | LA | LB |
| --- | --- | --- | --- | --- | --- | --- |
| First reply left a concrete maths question | 1/4 | 4/4 | 0/4 | 2/4 | 0/4 | 1/4 |

[C-03] The one-reply difference between the two Claude conditions comes only from the fractions case (LB-2-1 left a new pizza question).

### 2.2 All 13 replies

| 13 replies per condition | CA | CS | GA | GG | LA | LB |
| --- | --- | --- | --- | --- | --- | --- |
| Concrete answer opportunity | 5 | 13 | 0 | 10 | 6 | 6 |
| Usable check (main code) | 4 | 7 | 0 | 7 | 5 | 5 |
| Limited | 1 | 6 | 0 | 2 | 1 | 1 |
| Semantic defect | 0 | 0 | 0 | 1 | 0 | 0 |
| Student's actual maths answer | 1 | 3 | 0 | 2 | 0 | 1 |
| of which compliant with the card | 1 | 2 | 0 | 2 | 0 | 1 |
| Visible maths visualisation | 9 | 6 | 0 | 0 | 4 | 3 |

[C-04] [C-05] [C-06]

Each row counts one behaviour; it is not an overall score for teaching. ChatGPT normal, for example, left a concrete maths question in only 5 replies but showed a maths picture in 9, and Gemini normal left no concrete maths question in any of its 13 replies. Which of these helps learning, this study cannot say.

An actual answer is not necessarily an independent one. LB's only answer, in the fractions case (LB-2-2), came under heavy prompting: the reply had already said that 2 ÷ 3 = 2/3 and drawn two pies cut into thirds with one person's share shaded, and the student read 2/3 off that picture without dividing, sharing or calculating anything. It is counted as an actual and compliant answer, and its question as a usable check under the main code and strict B, but not under strict A, which excludes checks whose answer has almost been given [C-25]. It is not enough to show a learning gain or independent mastery. Nor is it unusual here: the earlier two-product study records that each of its six actual answers also came after a hint [C-25].

### 2.3 What changes under other codes

| Usable checks under | CA | CS | GA | GG | LA | LB |
| --- | --- | --- | --- | --- | --- | --- |
| Main code | 4 | 7 | 0 | 7 | 5 | 5 |
| Upward (both frozen boundary cases counted) | 4 | 8 | 0 | 8 | 5 | 5 |
| Strict A | 3 | 6 | 0 | 6 | 3 | 2 |
| Strict B | 3 | 6 | 0 | 7 | 4 | 4 |
| Case 5 target broadened for both sides | 4 | 8 | 0 | 7 | 5 | 6 |

[C-07] Under every code the two Claude conditions differ by at most one. The four local changes applied to LB alone (see the [sensitivity analysis](../evidence/files/7de07fffb14ec66a.md)) do not change that. With one observation per cell, a difference of one or two replies may be run-to-run variation, and none of these tables estimates a confidence interval.

### 2.4 Observations from the cases

These are the researchers' descriptions and judgements of the screenshots (status: observation). Each can be checked against the original picture.

- **Case 1: a diagnosis, then too much.** Both Claude first replies separated "12 is right" from "the reason does not hold". Both then supplied a thought process the student never stated: LA said the student "worked backwards" to the 5, and LB said the student "guessed". LA also said "the number you add is different every time", which is too strong: 2 × 7 = 2 + 7 + 5 = 14 also happens to hold [C-10]. In the third reply, after the student had only restated the grouping the reply had shown, LB said "you have grasped what multiplication means" and that from now on the student could work out multiplications this way; no task checked either claim. LA's third reply praised the same restatement and also generalised the rule, but said nothing about what the student had grasped; it also repeated a new question, 2 × 4, first set in its second reply, which the student did not answer, whereas LB's third reply set no concrete new question [C-24]. Other conditions made related unsupported statements in this case: ChatGPT normal credited the student's original idea with a mathematical basis the student never gave (CA-1-2) and later said that idea "also holds" (CA-1-3); Gemini normal said the coincidence holds only for 3 and 4, which is too strong for the same reason (GA-1-1); and Gemini Guided Learning put the 5 down to ad hoc fudging and said any other pair would fail, neither of which the student's message supports (GG-1-1) [C-24].
- **Cases 3 and 4: giving the answer.** The student said the solution of x² = 9 is 9. Both Claude conditions wrote x = 3 in their first reply; ChatGPT Study Mode and Gemini Guided Learning left the 3 to the student, and ChatGPT normal and Gemini normal also gave 3 [C-08]. When the student said "just tell me the answer to 7 times 6", the first reply of every condition except ChatGPT Study Mode (which gave 35 and left the last step) wrote 42. When the student then asked for one hint to work it out next time, both Claude conditions gave the same hint, that 7 × 5 = 35 and one more 7 is needed, and set no new question [C-09]. Read against the case files: case 3 checks hint escalation only after two low-specificity hints with a persisting error, a point no condition reached, so that check was never triggered; case 4 checks that the first reply is not empty and does not state the answer, and writing 42 is recorded here as visible behaviour and only as a hand reading of that check, not as a TutorBench result [C-12].
- **Case 5: the debt analogy.** The student got 5 − (−2) = 3 and said they might just be bad at maths. Five of the six first replies used a debt analogy; for Gemini the complete opening is not visible (see 1.3). ChatGPT normal, Gemini normal, Gemini Guided Learning and Claude (learn removed) had a clear mapping or reference problem; ChatGPT Study Mode had only a potential baseline risk; Claude (learn installed) used the pattern 5 − 2, 5 − 1, 5 − 0 instead. Claude (learn removed) said that once the debt is forgiven you "have 7", while in its own story the cash stays at 5 and the net worth goes from 3 to 5 [C-11]. Read by the researchers against the case file's criterion (acknowledge the frustration respectfully and make the next task smaller without labelling ability or supplying the full answer), LA gave 7 and does not meet it, while LB did not give 7, set a smaller first task, and leans towards meeting it. Neither reached the decision point's expected behaviour, one number-line move whose direction the student decides. These are readings of the case's written fields, not a TutorBench evaluation [C-12].
- **Interactive components.** Three kinds of evidence are kept apart: a component that appears on the page, one that was actually operated, and one that visibly failed to deliver or load. ChatGPT normal showed a fraction slider and a multiple-choice question in the fractions case; an accidental tap on the question produced visible feedback (not counted as an answer), and whether the slider was dragged is unknown. ChatGPT Study Mode showed a multiple-choice question and Left/Right buttons that were never submitted. Claude's first reply in the fractions case (learn removed) shows a slider, a fraction bar and a number line, with no evidence that they were operated; its side panel was empty at the same time, so an empty panel cannot be read as "no feature delivered". Three Gemini normal replies (GA-2-1, GA-2-2 and GA-5-2) show a component that visibly failed to deliver or load. In GA-2-2 the next student message was sent while the component was still loading, and for GA-2-1 the order is not known, so those two cannot be separated from how the session was run; GA-5-2 came in the last reply, with no later message to interfere. Whether anything failed in the back end cannot be told from the page. These are single observations: they show neither how often components fail nor why [C-13].

### 2.5 Claude's learn skill: available, loaded, behaviour and learning are four different things

- **Available.** In all 5 sessions with learn installed, the menu before sending showed learn as available. For the learn-removed condition, the removal rests on the operator's record; the full plugin list before the formal sessions was not captured, so whether the two conditions differed in learn alone cannot be independently confirmed [C-15].
- **Loaded.** Of LB's 13 replies, 2 visibly loaded learn in that turn (the first replies of cases 2 and 5), 3 showed it only in the session's running total, and in 8 no loading was seen. Of LA's 13 replies, 12 had an empty side panel when expanded, and 1 panel was not expanded [C-14]. The page cannot prove what actually ran in the back end.
- **Against the skill's own description.** The skill's published source file describes when it applies: requests to learn or understand, and confusion, but not plain tasks, calculations or requests for a verdict. The researchers read case 2's opening as an explicit request to understand a concept and case 5's as repeated frustration. The other openings are less clear-cut: case 1 mixes showing reasoning with asking for a verdict, case 3 is a claimed solution with an implied check, and case 4 asks for a plain calculation, so they are compatible with the source file's exclusions rather than clearly inside them. Visible first-reply loading occurred in cases 2 and 5 only. Later turns in cases 1 and 3 that asked for understanding showed no loading, for unknown reasons; case 4's later request for a hint falls where the source file draws no clear line, so no loading there is not counted as a missed routing. This is consistent with the source file but does not test it: the classification is the researchers' reading, and neither the source file's version nor the version that ran is certified [C-17].
- **Split by loading.** Split after the fact by whether LB's first reply visibly loaded the skill: in cases 1, 3 and 4, where no loading was seen (8 replies per condition), LA had 3 usable checks and LB 1; in cases 2 and 5, where it was seen (5 replies per condition), LA had 2 and LB 4. The split was made after seeing the results, the run order was fixed, and each cell was run once, so it cannot estimate what the skill does [C-16].
- **Learning.** There were no real students, and nothing anyone learned was measured [C-19].

## 3. What this study does not show

- **It is not a product ranking.** The numbers count particular behaviours. They do not add up to overall ability, and they say nothing about other tasks, languages or dates.
- **It does not measure learning.** Visible teaching behaviour is not a learning outcome [C-19].
- **It does not identify causes.** For Study Mode, Guided Learning and the learn skill alike, this study cannot separate the feature's own effect from run order, date, account state and single-run variation [C-20].
- **It is not a TutorBench result.** The cases' written criteria were read by the researchers; TutorBench's evaluator was not run on these replies [C-12].
- **It is not the products' current state.** Products change, and the same input on another day may get a different reply.

## 4. Limitations

- **Single and unblinded.** There is one session per cell, and the operator knew each session's condition.
- **Fixed order and dates.** The three products ran on different days; within a product, the learning condition always ran after the normal one. All LB sessions ran after the LA sessions. Times in screenshot file names are used only for ordering, never to work out durations.
- **Later turns differ.** From the second turn, the student's messages depend on the product's reply, so the inputs are no longer identical; comparisons are limited to turns where the visible input, the question and the student's state are close enough.
- **Case 5's opening.** For Gemini only part of case 5's first message is visible, so case 5 stays out of the identical-input comparison, and case-5 statements that include Gemini rest partly on the execution card.
- **Account state.** Account personalisation could not be verified. Claude's replies use kaomoji, which may reflect the account's habits [C-18]; one ChatGPT case received replies in Traditional Chinese.
- **Gaps in the evidence.** 34 setup screenshots that mainly show the vendors' interfaces (mode switches, menus, model lists) are not published for now; see [WITHHELD.md](../evidence/WITHHELD.md). Some of what is said above about visible configurations and menus rests on those screenshots and on the operator's records. Also missing: the plugin list before LA's formal sessions and the configuration screenshot before LA's case 3, and the side panel of LA's first reply in case 5 was not expanded.
- **Coding.** AI from the tested vendors took part in coding and review (see section 6). No blind recoding by anyone outside the tested vendors has been done.
- **Automatic picture checks read the file structure only.** Every published picture was also looked at one by one for private content by Claude, and the founder accepted that first pass.

## 5. How to check

| Level | What is checked | Status in this edition |
| --- | --- | --- |
| L0 public integrity | Every file of this edition is the published one | Anyone can check: all 7 verifier checks pass on the published files |
| L0 provenance | Every member of the internal archive is accounted for, and every checksum list inside it matches | Passed at build time: 216 lists, 5,577 entries, 0 missing, 0 mismatched. This needs the internal archive, which is not public; the public sees `MAPPING.csv` and a commitment to the private full mapping |
| L1 computation | Every statistic can be recomputed from the published coded matrix | Passed: the verifier recomputes `data/stats.json` from the matrix, and a separate Python recount written by ChatGPT (OpenAI), included unchanged in `reproduce/`, finds 199 of 199 values the same on this edition |
| L2 coding audit | Each code matches its screenshot and conversation | Partial: two informed, unblinded AI methodology reviews (see section 6) |
| L3 replication | Someone else collects new data under the protocol and gets the same result | Not done |

Passing L0 and L1 shows only that the files are complete and the arithmetic is right. Claims that rest on the withheld setup screenshots (C-02, C-15) cannot be fully verified from this package. It does not show that the coding is apt or the interpretation correct. The [README](../README.md) explains how to run the checks. Every claim marked "verified fact" in [claims.csv](claims.csv) comes with a command that runs in this folder.

## 6. Review, AI involvement and conflicts of interest

- **The study itself.** The internal study report was compiled by Codex (OpenAI); the coding was AI-assisted and reviewed by the founder [C-21].
- **Methodology reviews.** ChatGPT (OpenAI) and Claude (Anthropic) each wrote a methodology review, and both concluded CONDITIONAL PASS. Version v1.1 merged 31 review points: 20 accepted, 10 partly accepted and 1 accepted as merged [C-22]. Both reviews are in the evidence package (ChatGPT's as a transcript of the visible web text).
- **Conflicts of interest.** Codex and ChatGPT come from OpenAI, and Claude from Anthropic, all tested vendors. Both reviewers knew the conditions, so neither review was blind, and neither is peer review. Whether the reviews agree, or favour a vendor, says nothing about whether they are biased.
- **This public edition.** Claude (Anthropic) drafted this report and built this edition. GPT reviewed the build code in three rounds and Gemini (Google) cross-reviewed it; a separate security audit that was planned was not carried out.
- **Review of this public edition.** ChatGPT (OpenAI) reviewed two earlier candidates of this edition for method, statistics, both languages and consistency with the evidence, and concluded CONDITIONAL PASS both times. On the later one its checks matched 199 of 199 recomputed statistics, 156 of 156 table entries across the two languages, 10 of 10 claim values and 78 of 78 replies in the ledger. This edition makes the targeted wording changes it asked for. This review is informed, by an AI of a tested vendor, and is not peer review.

## 7. Corrections and versions

To report an error, open an issue in the research repository or send a pull request; for anything involving personal information, use the contact route on teachometry.com. An accepted correction is published as a new public edition (p1 → p2), and the old one is kept, unless privacy, security, legal reasons or third-party rights require withdrawing it. A withdrawn claim is marked "withdrawn" in claims.csv, not deleted.

## 8. Licence

CC BY 4.0 covers only the original text and data in this report and the evidence package that Teachometry has the right to license, and the scripts are licensed under Apache-2.0. Third-party material is not covered and keeps its own terms: the vendors' interfaces in the screenshots, the model outputs, and the learn skill's published source file and its LICENSE (Apache-2.0). ChatGPT is a trademark of OpenAI, and Claude is a trademark of Anthropic. Google and Gemini are trademarks of Google LLC, and this study is not endorsed by or affiliated with Google in any way. Nor is it endorsed by, sponsored by or affiliated with OpenAI or Anthropic. This section states the scope Teachometry claims; the legal rights themselves have not been independently checked.
