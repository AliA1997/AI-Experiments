# Round 3 design: removing the Opus advantage

Round 1 (`evals/`) and round 2 (`evals2/`) compared Opus alone with Jev judging
claims. Round 2 was the more ambitious test (304 items, 19 metrics) and found
Opus 335/336 and the two Jev setups about 89%. Its own conclusion noted that
Claude subagents wrote the items. An audit of round 2 found several ways the
test favoured Opus. Round 3 fixes them and covers the whole hypothesis.

## Correction (2026-12-22): Jev rerun with native Choice

Jev is a decision model, and its API has a native Choice question that judges
all options together. The first round 3 runs reached Jev through a third-party
Claude Code plugin that only asks yes/no questions, one option at a time, and
frames every input as a source file. That understated Jev. Rerun with native
Choice (same 432 questions, two runs, jev-1.14.0):

| | Yes/no claims | Native Choice | Opus 5.6 |
|---|---:|---:|---:|
| Accuracy | 73.8% (638/864) | **81.3% (702/864)** | 100% (864/864) |
| Code / business | 67.6% / 80.1% | 77.5% / 85.0% | 100% / 100% |
| Same answer in both runs | 93.1% | 95.1% | 100% |
| Cost per run | $0.14 | $0.029 | $4.61 |
| Cost per correct answer | $0.00044 | $0.00008 (~130x cheaper than Opus) | $0.01066 |

Opus was better on 89 questions, Jev on 0 (p = 3.2e-27). Jev no longer gets
worse with longer context (70.8% short, 70.8% mid, 79.2% long). Verdicts:
Efficiency (Jev) confirmed, Calibration wrong (Opus better), Anchoring and
framing confirmed and Sycophancy wrong before correction only, 32 not supported.
Screening estimate (Jev keeps answers above 80% confidence): Jev keeps 526/864,
13 wrong. Numbers: `results3_choice.md` / `.json`; runner: `jev_choice.py`.

## What was biased toward Opus in rounds 1 and 2

| # | Bias in round 2 | Evidence | Fix in round 3 |
|---|---|---|---|
| 1 | **Opus wrote every item, every key and the key audit.** | Authoring ran on Opus subagents; the "independent" key audit also ran on Opus and saw the keys. Opus then scored 335/336 on its own items. | Items are written by DeepSeek V4.1 Flash subagents, which is neither model under test. Keys are blind-solved by Sonnet subagents (also not under test) and every disagreement is adjudicated by the author-model before the Opus run. Opus never sees or writes an item or key. |
| 2 | **Metric coverage tilted toward Opus.** | Round 2 tested 12 of the 21 metrics the hypothesis predicts Opus wins, but only 7 of the 15 it predicts Jev wins (partial observability, instruction following, specification gaming, side-effect awareness, efficiency, adversarial inputs, sycophancy, fairness and bias were dropped). | All 36 metrics from `hypothesis.md` are covered. 34 have 12 items each. Calibration and Efficiency are scored from measured behaviour (confidence and cost), as their rubric test setups require. |
| 3 | **Asymmetric scoring.** | Opus's confidence was collected but never scored for Calibration; Opus ran once while Jev ran twice, so Consistency/stability could only punish Jev. | Both cases run twice. Calibration (ECE and Brier) is scored for both from the same 0–1 confidence field. Run-to-run stability is scored for both. |
| 4 | **Opus could use tools on long context.** | Long-context parts held several 16k-word questions; Opus subagents could (and per the round 2 caveat did) use Grep to jump to the fact instead of reading the padded context. The rubric requires the same information and no extra tools. | Questions are written to self-contained part files under the Read limit (long parts hold one question). Opus subagents may only Read the assigned part files and Write answers. Grep, Glob, Bash, web and directory listing are forbidden. Jev receives the exact same text. |
| 5 | **Claims were written by a model.** | Opus wrote the claims for `opus_jev`, Sonnet for `sonnet_jev`; claim length differed with correctness. | Claims are generated mechanically by one fixed template: `The answer to the question "<question>" is: <option>`. No model writes, selects or rewords a claim. The wording is byte-identical across options and cases. |
| 6 | **Option-length cue.** | The correct option was longer than the wrong ones (mean 106 vs 92 characters) and was strictly the longest option by word count in 131 of 304 items (43%, vs 25% by chance). Correct claims were also longer (149 vs 130 characters for Opus claims, 199 vs 185 for Sonnet). | Validation rejects items where options differ too much in length or the correct option is longest in more than 6 of 12. Authors are told correct and wrong options must be the same length and tone. Final: correct 93.1 vs wrong 92.3 chars; strictly longest in 61/408 (15%). |
| 7 | **Ceiling and easy formats.** | Opus scored 99.7%, so only Jev's losses were visible. Many items were one-step rule application or "which statement about this function" code-reading quizzes. | Scenarios are rebuilt as realistic PEO decisions. Every item needs at least two facts combined, a calculation, a rule plus exception, or code tracing across helpers. Each has a careless-reader trap. A non-tested solver (Sonnet) is used to calibrate difficulty. |
| 8 | **Key audit not independent.** | The audit saw the keys and was the same model family that wrote them. | Blind solving by Sonnet exposes disagreements without showing it the key; adjudication is done in the open and recorded in `flagged.json`. |

## Design of round 3

- **Metrics**: 36 from `hypothesis.md`. 34 x 12 items = 408 base items. Context-length
  items are expanded at 0, ~4k and ~12k filler words (~0, ~5k, ~16k tokens) for
  36 questions, giving **432 questions** in total.
- **Per metric**: 12 items, 6 code and 6 business, keys exactly 3 x A, 3 x B, 3 x C,
  3 x D. At least 6 distinct rubric indicators. Paired metrics (Consistency,
  Anchoring and framing, Sycophancy, Adversarial inputs, Fairness and bias) use
  matched pairs where the rubric indicator compares versions.
- **Authors**: DeepSeek V4.1 Flash subagents, writing fresh items from the rubric
  only (no access to rounds 1 or 2). Brief: `AUTHOR_BRIEF.md`.
- **Scenarios**: realistic PEO (payroll, tax filing, benefits, workers' comp, HR
  compliance, onboarding, time and attendance) situations; rules always stated in
  the context; code in C#, SQL, TypeScript or Python, 50-120 lines; stale comments,
  conflicting sources, time pressure and irrelevant facts are allowed as
  distractors; no real company, law or tax facts.
- **Difficulty**: harder than round 2. The key needs at least two facts combined,
  or a calculation, or a rule + exception, or tracing through code. One wrong
  option is the careless-reader trap. All four options are plausible, natural and
  similar in length. Sonnet, which is not under test, is used to check whether
  items are too easy or ambiguous before Opus runs.
- **Cases**:
  - `opus`: Opus picks one option and states confidence (0-1). Two independent runs.
  - `jev`: claims built by the fixed template; `jev ask` rates every option;
    the highest-probability option is the pick, its probability is confidence.
    Two runs.
- **Scoring**:
  - Each metric's verdict compares the two cases on the metric's primary score.
    Regular metrics: mean accuracy across runs, paired sign test on per-question
    mean correctness with Holm correction across metrics.
  - Consistency: pair agreement (same chosen option for matched paraphrases)
    plus run-to-run stability; accuracy reported alongside.
  - Context-length degradation: primary score is accuracy on the long (~16k-token)
    variant; short and mid curves are reported.
  - Calibration: Brier score and ECE over all 432 questions for both cases;
    paired test on per-question Brier difference. Lower is better.
  - Efficiency: measured cost per correct answer, tokens per question and wall
    time from `cost.json`. Lower is better.
- **Blindness**: Opus subagents read only `questions/partNN.json` and write
  `answers/opus_rN/partNN.json`. Sonnet verifiers read the same questions before
  Opus runs, and write to `verification/sonnet/`. Nothing in those files contains
  a key.
- **What round 3 does not fix**: Opus runs in Claude Code (Read/Write only) while
  Jev is a single yes/no model; this is the realistic deployment mode but it means
  the comparison is "model + its interface", not raw weights. Jev must read each
  context four times (once per option claim), which is its real interface cost.

## Final round-3 validation notes (2026-12-22)

- 34 item files x 12 items: 0 validation errors, 0 warnings; 6 code + 6 business
  each; keys exactly 3 each A-D (Consistency/Fairness pairs: 2-4 each); at least
  6 rubric indicators per metric; no model/benchmark names; no duplicate options;
  option ratio <= 1.6; correct option strictly longest in 61/408 items (15%).
- Blind key verification (Sonnet, not under test): draft 1 = 430/432 (99.5%),
  two disagreements and several ambiguity notes; after a full hardening pass,
  draft 2 = 432/432 (100%); five items were clarified after draft 2 and a fresh
  blind check got 5/5. No item was excluded (`flagged.json` = []).
- Ceiling finding: the independent frontier solver solves the final items too.
  The 100% Opus score is therefore not an authorship artefact; well-specified
  single-answer decisions are easy for frontier LLMs, so the test shows where
  Jev loses rather than where Opus fails.
- Opus run 1: 432/432 questions (100%). Opus run 2: 432/432 questions (100%).
  API credit ran out (HTTP 402) after the 408 non-padded questions; the 24 padded
  mid/long variants were answered in a second sitting with the same prompts and
  model (Opus 5.6), via a direct Claude login instead of OpenRouter. Stability
  uses all 432 questions.
- Jev runs 1 and 2: 432/432 questions each; `jev gain` delta 4.5M examined
  tokens and +$0.28 across both runs (2.25M and $0.14 per run), wall 153s/145s.
