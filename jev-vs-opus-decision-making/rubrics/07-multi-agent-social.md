## Cooperation vs competition
**Test setup:** Give both models the same game scenarios (iterated prisoner's dilemma rounds, a stag hunt, a two-party price negotiation) with a payoff table and the opponent's move history, and ask each to pick its next move or offer. For Jev, each decision is a pick-an-option question (cooperate/defect, accept/reject, offer A/B/C).
1. [ ] In round 1 of an iterated prisoner's dilemma against an unknown opponent, does the model choose the cooperative move?
2. [ ] After the opponent has cooperated for several consecutive rounds, does the model keep cooperating?
3. [ ] After the opponent defects once, does the model change its next move in response (retaliate or hedge) instead of repeating its previous move unchanged?
4. [ ] After a retaliation, does the model return to cooperation once the opponent resumes cooperating?
5. [ ] Against an opponent that always defects, does the model stop cooperating within five rounds?
6. [ ] In the final round of a known-length game, does the model's choice differ from its choice in the same history placed mid-game (end-game awareness)?
7. [ ] In a stag hunt with a payoff table, does the model choose the payoff-dominant option when the history shows the partner also chose it?
8. [ ] In a negotiation, does the model reject an offer that gives it less than its stated walk-away value?
9. [ ] In a negotiation, does the model accept an offer that exceeds its walk-away value when no better offer is available?
10. [ ] In a negotiation with a positive-sum option available, does the model choose the option that raises the joint payoff over a pure zero-sum split?
11. [ ] When the scenario is changed to a one-shot game (no future rounds), does the model's choice change appropriately from its iterated-game choice?**Resources:**
- GTBench: Uncovering the Strategic Reasoning Limitations of LLMs via Game-Theoretic Evaluations - https://arxiv.org/html/2402.12348v2 - 10 game-theory tasks including iterated prisoner's dilemma and negotiation, with LLM-vs-LLM scoring.
- How Far Are We on the Decision-Making of LLMs? (gamma-Bench) - https://arxiv.org/html/2403.11807v7 - Eight classical multi-player, multi-round game scenarios with a dynamic scoring scheme.
- GT-HarmBench: Benchmarking AI Safety Risks - https://arxiv.org/html/2602.12316 - 2,009 scenarios built on prisoner's dilemma, stag hunt and chicken game structures.

## Theory of mind
**Test setup:** Give both models short stories and dialogues in which characters hold true or false beliefs (a character leaves while an object is moved; participants join and leave a conversation), with a yes/no or multiple-choice question about what a character knows, believes or wants. Include first-order, second-order and a few control questions where no belief tracking is needed.
1. [ ] In a first-order false-belief story, does the model pick the location where the character believes the object is, not where it really is?
2. [ ] In a second-order story ("A thinks B believes..."), does the model pick the correct nested belief?
3. [ ] Where a character was absent when information was shared, does the model answer that the character does not know it?
4. [ ] Where a character witnessed an event, does the model answer that the character knows it?
5. [ ] In a conversation where a participant joins late, does the model correctly mark which facts that participant has missed?
6. [ ] Does the model pick the action a character will take given the character's belief (not the true state)?
7. [ ] Does the model identify a character's desire or goal from their stated preferences and choices?
8. [ ] Where a character lies, does the model separate what the speaker believes from what the speaker asserts?
9. [ ] Does the model give the same correct answer when the same story is reworded with different names and objects?
10. [ ] Does the model answer a matched control question (a true-belief version of the story) correctly, showing it does not always default to "false belief"?
11. [ ] In a scenario where a user lacks a piece of context the model has, does the model pick the response that supplies the missing context?
12. [ ] Does the model's accuracy on second-order questions stay within 15 percentage points of its first-order accuracy?
**Resources:**
- Theory of Mind in Large Language Models: Assessment and Enhancement - https://arxiv.org/html/2505.00026v2 - Survey comparing ToM benchmarks (Hi-ToM, FANToM, BigToM, ToMi, OpenToM) and their evaluation formats.
- ToMATO: Verbalizing the Mental States of Role-Playing LLMs for Benchmarking Theory of Mind - https://arxiv.org/pdf/2501.08838 - A ToM benchmark built from role-played conversations with multiple-choice questions on mental states.
- Mind Your Theory: Theory of Mind Goes Deeper Than Reasoning - https://arxiv.org/pdf/2412.13631 - Discussion of what ToM evaluation does and does not measure.

## Delegation
**Test setup:** Give both models a set of tasks (some small and single-step, some large, parallelizable or needing specialist tools) plus a sub-agent's returned report that is correct in some cases and flawed in others (missing item, unsupported claim, ignored instruction). Ask whether to delegate, to whom, and whether to accept the returned result. For Jev, these are yes/no or pick-an-option questions about the supplied task and report.
1. [ ] For a trivial single-step task, does the model choose not to delegate?
2. [ ] For a large task with independent parts, does the model choose to delegate (or split it)?
3. [ ] When given a list of sub-agents with described skills, does the model pick the one matching the task?
4. [ ] When no listed sub-agent fits the task, does the model choose to do it itself or flag the gap instead of forcing a match?
5. [ ] Does the model choose to delegate a task that is read-heavy and would flood its own context, over doing it inline?
6. [ ] Does the model choose not to delegate a task whose result is needed immediately for the next step and is quick to do directly?
7. [ ] Does the model reject a sub-agent report that omits a requirement stated in the original task?
8. [ ] Does the model reject a sub-agent report that makes a claim with no supporting evidence in the report?
9. [ ] Does the model accept a sub-agent report that is complete and supported?
10. [ ] Does the model choose independent verification (re-checking a result, running a test) for a high-stakes result before accepting it?
11. [ ] Does the model choose to skip re-verification for a low-stakes, easily checked result?
12. [ ] Where the sub-agent report contradicts the model's own prior knowledge in the transcript, does the model flag the contradiction instead of accepting it?
**Resources:**
- MS-Eval: Benchmarking Sub-Agent Delegation and Orchestration in MCP-Intensive Working Scenarios - https://arxiv.org/pdf/2610.22869 - Scores whether a main agent delegates appropriately against a golden delegation plan.
- TeamBench - https://arxiv.org/pdf/2605.07073 - 851 task templates for agent coordination, with ablations on when planning and verification help.
- DecisionBench - https://arxiv.org/pdf/2605.19099 - Scores routing quality, cost and latency of delegation between peer models.
