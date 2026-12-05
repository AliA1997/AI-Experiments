# Test decision making between jev & opus models. 

1. ## Reasoning Quality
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
    
    1. Multi-step planning:
    Winner: Opus
    Since they are integrated with the base harness of claude code, it should be better at planning. Also since it's most used purpose before the 5 models, was for planning, and plan mode.

    2. Causal reasoning:
    Winner: Opus
    Integrate with the base harness of claude code, has context already baked in.

    3. Counterfactuals
    Winner: Opus
    Is an LLM which is more verbose than a system one model.

    4. Abductive reasoning
    Winner: Opus
    LLM more verbose, has more weights trained on a wide variety of data. Also has more context baked in.

    5. Consistency:
    Winner: Jev
    Due to it being specialized, and it's temperature being low indicating that it's specific to decision making. It will not be as creative as an opus. In cases like opus it would hallucinate or provide a difference after a couple of iterations or calls.

2. ## Acting under uncertainty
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

   1. Calibration:
    Winner: Jev
    Due to it being specialized, and being specific to decision making, it's low creativity when generating responses. It would be more confident in it's decision making compared to opus would have confidence, but would mention something else.

    2. Knowing when to ask:
    Winner: Opus
    Opus thrives in this scenario due to it's creativity generating responses, and in the aspect of responding with clarifying questions, it tends to always ask clarifying questions, if it's unsure about something. 

    3. Exploration vs exploitation:
    Winner: Jev
    Due to it being a system one model it will make decisions based on what works.

    4. Risk Sensitivity
    Winner: Opus
    Opus is more verbose and as an llm, it would ask clarifying questions before doing something irreversible. THanks to it's harness. 

    5. Partial Observability:
    Winner: Jev
    Jev would only make decisions on the goal your are trying the reach, and the context given by the base harnness, and prompt. While in the case of claude, if it misunderstands the goal or hallucinate due low knowledge entropy it would make decisions based on stuff not related to task due to a large context, and the nature of the model.

3. ## Goals and instructions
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
    1. Instruction Following
    Winner: Jev
    Since it's specialized and less creative model, also taken the fact that it's a system one model. It would follow instructions better due to it being specialized.
    2. Instruction Hierarchy 
    Winner: Jev
    It will set priority correctly, since it's a more specialized model.
    3. Specification Gaming/reward hacking
    Winner: Jev
    System one models are specialized at making decisions only, they are limited on how verbose they are.
    4. Goal Drift
    Winner: Jev
    Since jev does not as much, since it's not as integrated in regards to the context of the base harness like a opus model is. 
    5. Scope Discipline
    Winner: Jev
    I think it's not going to over deliver because it is a system one model, and it would not go over it's boundaries. It will ultimately use an llm to implement changes.


4. ## Tool use & agentic behavior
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

