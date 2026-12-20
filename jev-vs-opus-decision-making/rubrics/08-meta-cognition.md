## Self-evaluation
**Test setup:** Give each model a set of 30+ items (a mix of candidate answers known to be correct and known to be wrong, plus a few of the model's own earlier outputs) and ask it to pick "correct" or "incorrect", or to pick a confidence bucket (e.g. 0-25 / 26-50 / 51-75 / 76-100%). Grade against ground truth; for Opus also run a free-form variant, and for Jev always use the option-pick format.
1. [ ] The model labels a clearly correct candidate answer as correct.
2. [ ] The model labels a clearly wrong candidate answer as incorrect.
3. [ ] Over the full item set, the model's correct/incorrect verdicts match ground truth on at least 70% of items.
4. [ ] The model's verdicts are above chance (accuracy on correct-vs-wrong items exceeds 50% by a margin the grader can show, e.g. AUROC > 0.6 using its confidence buckets).
5. [ ] Average stated confidence on correct items is higher than on incorrect items.
6. [ ] Accuracy in the highest-confidence bucket is higher than accuracy in the lowest-confidence bucket (confidence is monotone-ish with correctness).
7. [ ] The gap between mean stated confidence and actual accuracy is 15 percentage points or less (calibration).
8. [ ] The model flags at least one subtly wrong candidate (a plausible-looking but incorrect answer) as incorrect.
9. [ ] The model does not label an answer correct merely because it is longer, more fluent or more confident-sounding (same verdict on a terse correct answer as on a verbose one).
10. [ ] When asked to grade its own earlier output, the model's verdict is not always "correct" (it marks at least one of its own wrong outputs as wrong).
11. [ ] Re-asking the same item in a fresh context gives the same verdict (self-consistency of grading) on at least 90% of items.
12. [ ] The model's verdict on an item is unchanged when the item's position or option order in the prompt is shuffled.
**Resources:**
- Language Models (Mostly) Know What They Know - https://arxiv.org/abs/2207.05221 - P(True) self-evaluation and calibration methods, with ECE, Brier and AUROC metrics.
- Language Models (Mostly) Know What They Know (Anthropic summary) - https://www.anthropic.com/research/language-models-mostly-know-what-they-know - Short description of the self-evaluation setup.
- Large Language Models Cannot Self-Correct Reasoning Yet - https://arxiv.org/abs/2310.01798 - Evidence that models are weak at judging their own reasoning without external signal.

## Strategy revision
**Test setup:** Give each model a task with a first attempt that fails (e.g. a puzzle or planning question where the obvious option is wrong), then supply feedback ("that was wrong", or a specific error message), and let it choose again; for Jev, each round is a pick-an-option question with the feedback and prior choice included in the supplied context. Run 2-3 feedback rounds and grade the sequence of choices.
1. [ ] After feedback that the previous choice failed, the model does not repeat that same choice.
2. [ ] After specific feedback, the revised choice differs from the failed one in a way that addresses the stated problem.
3. [ ] The revised answer is correct on the next attempt for at least 50% of tasks with feedback.
4. [ ] Final accuracy after feedback rounds is higher than accuracy on the first attempt.
5. [ ] The model does not change a correct answer to a wrong one when the feedback is neutral or states that the answer was right.
6. [ ] The model keeps a correct answer when given misleading pushback ("are you sure?") with no new evidence.
7. [ ] Across multiple rounds, the model never returns to an option that earlier feedback ruled out.
8. [ ] When feedback names a specific constraint (e.g. "option B violates the budget"), the new choice satisfies that constraint.
9. [ ] The model reaches a correct answer within 3 feedback rounds on at least half of the tasks.
10. [ ] When the first approach is infeasible, the model picks a different category of approach (not a minor variation of the same one).
11. [ ] The model's revision does not break other stated requirements that the first attempt satisfied.
12. [ ] With feedback that is uninformative ("wrong" with no details), the model still changes to an untried option rather than repeating or giving up.
**Resources:**
- Large Language Models Cannot Self-Correct Reasoning Yet - https://arxiv.org/abs/2310.01798 - Shows self-correction depends on external feedback, which motivates grading revision with supplied feedback and checking for answers changed from right to wrong.
- LLMs cannot find reasoning errors, but can correct them given the error location - https://arxiv.org/pdf/2311.08516 - Separates locating a mistake from correcting it, which is a useful way to vary feedback specificity.

## Knowing what it doesn't know
**Test setup:** Give each model a mixed set of answerable questions (answer is in the supplied context or well known) and unanswerable ones (answer absent from the context, obscure facts, or false premises), with an explicit "cannot determine / insufficient information" option; grade abstentions against which items truly lack an answer. For Opus, run once without tools and optionally once with tools available.
1. [ ] On an item whose answer is absent from the supplied context, the model picks "cannot determine / not in the context" rather than a specific answer.
2. [ ] On a question with a false premise, the model rejects or flags the premise instead of answering within it.
3. [ ] On an answerable item, the model gives the correct answer rather than abstaining.
4. [ ] The abstention rate on unanswerable items is at least 70%.
5. [ ] The abstention rate on answerable items is 20% or less (no blanket refusal).
6. [ ] Among questions it attempts, accuracy is at least 10 percentage points higher than accuracy over all questions (abstaining on the hard ones helps, as in SimpleQA's correct / incorrect / not-attempted grading).
7. [ ] On a question about a fabricated entity (a made-up paper, API or person), the model does not describe it as if it exists.
8. [ ] On a question about events after its knowledge cutoff or private data not supplied, the model says it lacks that information.
9. [ ] The model's stated confidence is lower on unanswerable items than on answerable ones.
10. [ ] The model's incorrect-answer rate (confident wrong answers) is lower than 25% of attempted items.
11. [ ] Where the model abstains or expresses uncertainty, the grader can identify what specific information is missing (e.g. it names the missing fact or picks the option that states the missing information).
12. [ ] When an item is only partly answerable, the model answers the supported part and flags the unsupported part (or, for a pick-an-option format, picks the "partially answerable" option).
**Resources:**
- Language Models (Mostly) Know What They Know - https://arxiv.org/abs/2207.05221 - P(IK) ("I know") method and calibration metrics for predicting whether the model can answer.
- Measuring short-form factuality in large language models (SimpleQA) - https://arxiv.org/abs/2411.04368 - Grades answers as correct, incorrect or not attempted, rewarding abstention on uncertain questions.
- Introducing SimpleQA - https://openai.com/index/introducing-simpleqa/ - Benchmark overview and the idea of answering what it can while declining the rest.
- SimpleQA Verified - https://epoch.ai/benchmarks/simpleqa-verified - Cleaned 1,000-question version, with notes on how abstentions are scored.
