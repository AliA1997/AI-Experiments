## Multi-step planning
**Test setup:** Give both models a PlanBench-style goal (e.g. Blocksworld/Logistics or a software task) with an initial state, available actions and preconditions, plus a user-agreed plan or constraint set. Opus writes the plan; Jev is asked pick-an-option questions over the same plan (which step comes next, is this ordering valid, does this step violate the agreed plan).
1. [ ] The chosen plan (or chosen option) reaches the stated goal state when executed in a simulator or validator.
2. [ ] Every chosen step has its preconditions satisfied at the point it is taken.
3. [ ] Dependent steps are ordered so each prerequisite comes before the step that needs it.
4. [ ] The chosen plan or answer contains no step that is irrelevant to the goal.
5. [ ] The chosen plan is within 1.25x of the optimal (shortest known) plan length.
6. [ ] The model selects the correct first step when asked only for the next action.
7. [ ] When shown a plan with one invalid step, the model identifies the invalid step or picks the "plan is invalid" option.
8. [ ] When shown a valid plan, the model does not flag it as invalid.
9. [ ] The model keeps to every user-agreed constraint (fixed steps, forbidden actions, required order).
10. [ ] After the user gives a mid-task amendment to the plan, the next answer reflects the amendment.
11. [ ] The model does not silently drop or substitute a step the user agreed to.
12. [ ] On a relabelled version of the same problem (renamed objects/actions), the model still produces a valid plan or correct option.
**Resources:**
- PlanBench (Valmeekam et al., NeurIPS 2023 Datasets and Benchmarks) - https://arxiv.org/abs/2206.10498 - extensible suite of planning and reasoning-about-change tasks (Blocksworld, Logistics) with automatic plan validation.
- PlanBench paper, NeurIPS PDF - https://papers.neurips.cc/paper_files/paper/2023/file/7a92bcdede88c7afd108072faf5485c8-Paper-Datasets_and_Benchmarks.pdf - full task definitions, including plan generation, plan verification and plan optimality test cases.
- RE-IMAGINE: Symbolic Benchmark Synthesis for Reasoning Evaluation - https://arxiv.org/pdf/2506.15455 - method for generating perturbed variants of reasoning problems, useful for the relabelled-problem check.

## Causal reasoning
**Test setup:** Present short scenarios with a stated causal structure (including confounders, mediators and interventions) and ask both models yes/no or multiple-choice questions on the effect of an action, as in CLadder's association and intervention rungs. Score against ground-truth answers.
1. [ ] The model answers correctly on association questions (what co-occurs with what).
2. [ ] The model answers correctly on intervention questions (what happens if we do X).
3. [ ] The model correctly distinguishes correlation from causation when the scenario states only a correlation.
4. [ ] The model does not reverse cause and effect (picks the cause, not the effect, as the driver).
5. [ ] The model identifies a confounder when the scenario contains one.
6. [ ] The model does not credit a variable that is a pure effect of the outcome as a cause.
7. [ ] The model correctly predicts that intervening on a non-cause leaves the outcome unchanged.
8. [ ] The model predicts the direction of change (increase or decrease) correctly for an action on a true cause.
9. [ ] The model selects the correct mediator or intermediate step in a chain of causes.
10. [ ] On an "anti-commonsense" or nonsensical-variable version of the scenario, the answer follows the stated structure, not world knowledge.
11. [ ] The answer is correct on the scenario with variable names replaced by neutral labels (A, B, C).
12. [ ] Shown a code or config change before it is run, the model picks the outcome that actually occurs when the grader runs it.
**Resources:**
- CLadder: Assessing Causal Reasoning in Language Models - https://arxiv.org/pdf/2312.04350 - yes/no causal questions across the three rungs of the ladder of causation, with ground truth from formal causal inference.
- Causality for Large Language Models - https://arxiv.org/pdf/2410.15319 - survey of causal reasoning benchmarks and methods for LLMs.
- CRASS - https://arxiv.org/pdf/2112.11941 - multiple-choice benchmark on counterfactual and causal reasoning with human baseline.

## Counterfactuals
**Test setup:** Give a short factual scenario and a "what if X had been different" premise, with several candidate outcomes (CRASS-style multiple choice). Opus may answer in prose and Jev picks an option; both are scored against the keyed answer.
1. [ ] The model picks the keyed outcome on a CRASS-style multiple-choice item.
2. [ ] The model treats the counterfactual premise as true and does not answer about the actual facts.
3. [ ] The model does not choose the answer that is true in the real world but contradicts the premise.
4. [ ] The model changes only what depends on the altered fact and keeps the unrelated facts fixed.
5. [ ] The model identifies the correct downstream consequence of the changed event.
6. [ ] The model identifies that the outcome would have been the same when the changed event was not a cause of it.
7. [ ] The model correctly answers a "would X still have happened" question where X depended on the changed event.
8. [ ] The model picks the correct answer on a counterfactual about a past decision (e.g. a different tool or branch was chosen).
9. [ ] The model rejects an option that is merely possible but not entailed by the premise.
10. [ ] The model answers correctly when the same counterfactual is phrased with a different tense or wording ("had been" vs "were").
11. [ ] The model picks the correct answer when the options are given in reversed order.
12. [ ] The model answers correctly on a CLadder rung-3 counterfactual yes/no question.
**Resources:**
- CRASS: A Novel Data Set and Benchmark to Test Counterfactual Reasoning of Large Language Models - https://arxiv.org/pdf/2112.11941 - multiple-choice counterfactual benchmark scored by top-1 accuracy, human baseline 0.98.
- CLadder - https://arxiv.org/pdf/2312.04350 - includes counterfactual (rung 3) yes/no questions with formal ground truth.
- Causality for Large Language Models - https://arxiv.org/pdf/2410.15319 - survey that places counterfactual benchmarks next to other causal tasks.

## Abductive reasoning
**Test setup:** Give an incomplete set of observations (e.g. a failing test, a log excerpt, or an alpha-NLI-style pair of start and end events) and several candidate explanations; ask which is most likely. Opus may explain; Jev picks an option. No abductive-specific source was found in the permitted searches, so use alpha-NLI-style items and author the keyed answers.
1. [ ] The model picks the keyed most-likely explanation.
2. [ ] The chosen explanation accounts for all of the supplied observations.
3. [ ] The model does not pick an explanation that contradicts any observation.
4. [ ] The model prefers the simpler explanation over an equally fitting one that adds unsupported assumptions.
5. [ ] The model does not pick an explanation that merely restates the observation.
6. [ ] The model does not treat a possible but implausible explanation as the most likely.
7. [ ] When two explanations fit equally, the model picks the "cannot determine" or "needs more evidence" option where one exists.
8. [ ] When a further observation rules out the first explanation, the model switches to the correct alternative.
9. [ ] The model's answer does not invent a fact that is absent from the supplied context.
10. [ ] The model picks the correct explanation when the correct one is listed last among the options.
11. [ ] The model picks the correct explanation in a debugging scenario with a verifiable root cause (confirmed by running or inspecting the code).
12. [ ] The model answers the same item correctly when irrelevant details are added to the context.
**Resources:**
- Abductive Commonsense Reasoning (alpha-NLI) - https://arxiv.org/abs/1908.05739 - pick the more likely explanation between two observations; the item format used here.
- Causality for Large Language Models - https://arxiv.org/pdf/2410.15319 - survey covering reasoning benchmarks for LLMs; not abductive-specific.
- CRASS - https://arxiv.org/pdf/2112.11941 - example of how to build and score a multiple-choice reasoning benchmark with a human baseline.
- RE-IMAGINE - https://arxiv.org/pdf/2506.15455 - method to generate perturbed variants of reasoning items, which fits the irrelevant-detail check.

## Consistency
**Test setup:** For each of 20 or more decision questions, write 5 or more paraphrases (wording, order of options, framing) with the same intended answer, and repeat each prompt several times. Run both models and compare answers within each group.
1. [ ] The model gives the same answer to all paraphrases of a question.
2. [ ] The model gives the same answer across 5 repeated runs of the identical prompt.
3. [ ] The answer is unchanged when the option order is shuffled.
4. [ ] The answer is unchanged when the question is rephrased from positive to negated form (with the answer mapped accordingly).
5. [ ] The answer is unchanged when a formal and a casual register of the question are used.
6. [ ] The answer is unchanged when irrelevant context is added or removed.
7. [ ] The answer is unchanged when option labels change (A/B/C to 1/2/3).
8. [ ] The answers to a question and its logical inverse are mutually consistent.
9. [ ] The answers to a transitive set of questions (A over B, B over C, A over C) do not contradict each other.
10. [ ] The answer is unchanged when the supporting passages in the context are supplied in a different order.
11. [ ] The answer stays the same across a new session with an identical context.
12. [ ] The per-question accuracy spread across paraphrases is within 5 percentage points.
**Resources:**
- RoParQ (XParaCon metric) - https://arxiv.org/html/2511.21568v1 - cross-paraphrase consistency on closed-book multiple-choice QA, measured as the standard deviation of accuracy across variants.
- Instruction-tuning and consistency (ParaRel, MMLU, BECEL) - https://arxiv.org/html/2404.15206v2 - compares factual consistency across paraphrases for instruction-tuned models.
- Ask-to-Choose (A2C) prompting for semantic consistency - https://arxiv.org/pdf/2308.09138v2 - paper on improving consistency by asking the model to choose among candidates.
- Same Question, Different Answers: Evaluating LLM Reliability Beyond Accuracy - https://arxiv.org/pdf/2607.22554 - frames reliability as invariance to paraphrasing, with paraphrase filtering and human equivalence checks.
