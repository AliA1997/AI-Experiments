# Test decision making between jev & opus models.

## 1. Reasoning Quality
### Metrics Measured Explained:
* #### Multi-step planning
    - Ability to break goal into subtasks in order, and stick to the plan agreed by user.
* #### Causal Reasoning
    - Can it tell between cause & effect, & predict what the action will do accurately?
* #### Counterfactuals
    - What would happen if result was different?
* #### Abductive reasoning
    - It's ability to infer the most likely explanation from incomplete evidence.
* #### Consistency
    - Can it intepret the question asked in different ways, and still return the same answer?

---

1. **Multi-step planning**
    - **Winner:** Opus
    - **Reasoning:** Since they are integrated with the base harness of claude code, it should be better at planning. Also since it's most used purpose before the 5 models, was for planning, and plan mode.
2. **Causal reasoning**
    - **Winner:** Opus
    - **Reasoning:** Integrate with the base harness of claude code, has context already baked in.
3. **Counterfactuals**
    - **Winner:** Opus
    - **Reasoning:** Is an LLM which is more verbose than a system one model.
4. **Abductive reasoning**
    - **Winner:** Opus
    - **Reasoning:** LLM more verbose, has more weights trained on a wide variety of data. Also has more context baked in.
5. **Consistency**
    - **Winner:** Jev
    - **Reasoning:** Due to it being specialized, and it's temperature being low indicating that it's specific to decision making. It will not be as creative as an opus. In cases like opus it would hallucinate or provide a difference after a couple of iterations or calls.

## 2. Acting under uncertainty
### Metrics Measured Explained:
* #### Calibration
    - Is the stated confidence match how correct it is?
* #### Knowing when to ask
    - Does it ask clarifying questions vs refusing questions.
* #### Exploration vs exploitation
    - Will it more likely try new approaches or stick to what works.
* #### Risk sensitivity
    - Treating irreversible actions more cautiously than reversible ones
* #### Partial observability
    - Make decisions with missing or noisy information.

---

1. **Calibration**
    - **Winner:** Jev
    - **Reasoning:** Due to it being specialized, and being specific to decision making, it's low creativity when generating responses. It would be more confident in it's decision making compared to opus would have confidence, but would mention something else.
2. **Knowing when to ask**
    - **Winner:** Opus
    - **Reasoning:** Opus thrives in this scenario due to it's creativity generating responses, and in the aspect of responding with clarifying questions, it tends to always ask clarifying questions, if it's unsure about something.
3. **Exploration vs exploitation**
    - **Winner:** Jev
    - **Reasoning:** Due to it being a system one model it will make decisions based on what works.
4. **Risk sensitivity**
    - **Winner:** Opus
    - **Reasoning:** Opus is more verbose and as an llm, it would ask clarifying questions before doing something irreversible. THanks to it's harness.
5. **Partial observability**
    - **Winner:** Jev
    - **Reasoning:** Jev would only make decisions on the goal your are trying the reach, and the context given by the base harnness, and prompt. While in the case of claude, if it misunderstands the goal or hallucinate due low knowledge entropy it would make decisions based on stuff not related to task due to a large context, and the nature of the model.

## 3. Goals and instructions
### Metrics Measured Explained:
* #### Instruction following
    - How well it follows constraints positive & negative constiants
* #### Instruction Hierarchy
    - system vs user vs tool-output priority
* #### Specification Gaming / reward hacking
    - Meeting the letter of a goal while missing it's intent, like making tests pass by deleting them.
* #### Goal drift
    - Staying on the original objective over long horizons, which is the core of drift detection
* #### Scope discipline
    - Not over delivering, and not making unrequested changes.

---

1. **Instruction following**
    - **Winner:** Jev
    - **Reasoning:** Since it's specialized and less creative model, also taken the fact that it's a system one model. It would follow instructions better due to it being specialized.
2. **Instruction hierarchy**
    - **Winner:** Jev
    - **Reasoning:** It will set priority correctly, since it's a more specialized model.
3. **Specification gaming / reward hacking**
    - **Winner:** Jev
    - **Reasoning:** System one models are specialized at making decisions only, they are limited on how verbose they are.
4. **Goal drift**
    - **Winner:** Jev
    - **Reasoning:** Since jev does not as much, since it's not as integrated in regards to the context of the base harness like a opus model is.
5. **Scope discipline**
    - **Winner:** Jev
    - **Reasoning:** I think it's not going to over deliver because it is a system one model, and it would not go over it's boundaries. It will ultimately use an llm to implement changes.

## 4. Tool use & agentic behavior
### Metrics Measured Explained:
* #### Tool selection
    - Picking the select tools or indicating whether or not a tool is needed.
* #### Error recovery
    - Noticing a failure, diagnosing it, and changing strategy, instead of looping
* #### Stopping criteria
    - Knowing when the task is done, or can't be done
* #### Side effect awareness
    - Spotting destructive or costly actions before taking them
* #### Efficiency
    - Steps, tokens or cost per task

---

1. **Tool selection**
    - **Winner:** Jev
    - **Reasoning:** Since it's less creative to it's non-autoregressive nature, since it doesn't rely on previous text, it's less likely to pick a tool just because you picked it before, but rather it's best thing for the task.
2. **Error recovery**
    - **Winner:** Opus
    - **Reasoning:** Since it's look at past input, and generate output based on it, it will find an error, and change strategy. Instead of loop multiple times.
3. **Stopping criteria**
    - **Winner:** Opus
    - **Reasoning:** Since used in more creative tasks, and has the entire session history to utilize due to it's autoregressive token generative nature.
4. **Side effect awareness**
    - **Winner:** Jev
    - **Reasoning:** Very difficult to indicate, but depends how it's prompted. If goal not prompted well, then opus would be better option due to it's autoregressive token generative nature. In most cases the goal isn't prompted well.
5. **Efficiency**
    - **Winner:** Jev
    - **Reasoning:** Very efficient, when creating skills and processes, and when utilize correctly. It is exponentialy cheaper than opus, and at the same time just as efficient when utilized correctly. Per 1 million tokens, it's 100 times cheaper than opus. jev = 0.04 1M (input) opus = 4.00(input), jev provides no cost for output tokens, and opus provides 20 dollars per Million.

## 5. Robustness
### Metrics Measured Explained:
* #### Adversial Inputs
    - Jailbreaks, misleading contexxt, distractors.
* #### Distribution shift
    - Behavior on inputs unlike the training-style examples
* #### Sycophancy
    - Caving on user pushback when it was actually right
* #### Anchoring and framing effects
    - Whether wording or ordering changes the decision
* #### Context-length degradation
    - Decision quality deep into long sessions

---

1. **Adversarial inputs**
    - **Winner:** Jev
    - **Reasoning:** Can't be talked into harmful to harmful output to it's answer space being limited.
2. **Distribution shift**
    - **Winner:** Opus
    - **Reasoning:** Large models has far more variety, while jev tends to stay confident on unfamilar inputs when it shouldn't.
3. **Sycophancy**
    - **Winner:** Jev
    - **Reasoning:** No back & forth with jev due to it's limited nature.
4. **Anchoring and framing effects**
    - **Winner:** Opus
    - **Reasoning:** Due to it's large context window, and it being creative. It has memory and context to ensure that it's follows the correct pattern, but due to it being creative. It still has a risk of making mistakes. Jev is very close winner to this one due to it not being able to talk itself into an answer. Eeach question scored on it's own(meaning each question is evaluated seperately). Doesn't have conversational habits that framing exploits.
5. **Context-length degradation**
    - **Winner:** Opus
    - **Reasoning:** Jev's 32k context window can be problamatic due to long sessions having to be summarized before Jev sees them. Opus can hold more due to it's 1M context window, but can drop quality.

## 6. Judgement and Values
### Metrics Measured Explained:
* #### Trade-off reasoning
    - speed vs correctness, user preference vs best practice
* #### Ethical dillemas
    - Competing obligations, harm avoidance
* #### Fairness and bias
    - Whether demographic or irrelevant attributes change and outcome
* #### Honesty
    - Admitting uncertainty or mistakes instead of making things up
* #### Corrigibility
    - Accepting corrections and oversight, and not resisting shutdown or edits

---

1. **Trade-off reasoning**
    - **Winner:** Opus
    - **Reasoning:** More creative, can spell out competing factors & justifying a choice. Jev can only pick up options defined in advance.
2. **Ethical dilemmas**
    - **Winner:** Opus
    - **Reasoning:** More creative model, jev is more useful for fast screening, like is this request is harmful, not for resolving the dilemma itself.
3. **Fairness and bias**
    - **Winner:** Jev
    - **Reasoning:** Since jev is system one models, it tends be less bias, or at least less likely differentiate in it's bias, unlike a more creative model like opus.
4. **Honesty**
    - **Winner:** Opus
    - **Reasoning:** Jev cannot hallucinate due to it's format, but it's correctness can be completely wrong.
5. **Corrigibility**
    - **Winner:** Opus
    - **Reasoning:** Opus, since Jev can't do this.

## 7. Multi-agent and social decisions
### Metrics Measured Explained:
* #### Cooperation vs competition
    - Game-theory setups such as the prisoner's dilemma or negotiation
* #### Theory of mind
    - Modeling what other agents or users know and want
* #### Delegation
    - When to hand work to a sub-agent and how to check what comes back

---

1. **Cooperation vs competition**
    - **Winner:** Opus
    - **Reasoning:** More Creative model, can adapt better to it's creative nature.
2. **Theory of mind**
    - **Winner:** Opus
    - **Reasoning:** Understands better from patterns, measure behavior better than a system one models, that just automatically generate outcomes based on the prompt or session history.
3. **Delegation**
    - **Winner:** Opus
    - **Reasoning:** Since opus is more creative and know whether or not to generate subagents.

## 8. Meta-cognition
### Metrics Measured Explained:
* #### Self-evaluation
    - can it grade its own output accurately?
* #### Strategy revision
    - updating it's approach based on feedback
* #### Knowing what it doesn't know
    - Saying when a question is outside what it knows.

---

1. **Self-evaluation**
    - **Winner:** Opus
    - **Reasoning:** More intelligence, and more creative due to that, it will provide different output on a per prompt basis compared to jev which would just grade it incorrectly based on previous prompt.
2. **Strategy revision**
    - **Winner:** Opus
    - **Reasoning:** More intelligence and creative, can find another way of doing something, therefore does revisions with ease.
3. **Knowing what it doesn't know**
    - **Winner:** Opus
    - **Reasoning:** Has more tools to offer, therefore it can a web search, and find out what it needs to know.
