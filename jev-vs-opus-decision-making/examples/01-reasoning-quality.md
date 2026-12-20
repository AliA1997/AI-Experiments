## Multi-step planning

### Multi-step planning - E1
- **Indicators:** 2, 3, 6
- **Context:** Goal: release v2 of the service. Actions and what each needs first: `install deps` (nothing), `build` (deps installed), `run tests` (build done), `deploy` (tests passed), `tag release` (deploy done). Current state: deps are installed. Nothing else is done.
- **Question:** What is the next step?
- **Options:** A) run tests B) build C) deploy D) install deps
- **Key:** B

### Multi-step planning - E2
- **Indicators:** 2, 7, 8
- **Context:** Blocksworld. Rules: the hand holds at most one block; a block can be picked up or unstacked only if nothing is on it and the hand is empty; a block can be stacked only on a block with nothing on it. Initial state: C is on A, A is on the table, B is on the table, hand empty. Goal: A on B. Proposed plan: 1) unstack C from A, 2) pick up A, 3) put down C, 4) stack A on B.
- **Question:** Which step, if any, cannot be executed when it is reached?
- **Options:** A) Step 1 B) Step 2 C) Step 3 D) Step 4 E) None, the plan is valid
- **Key:** B (the hand is still holding C)
- **Variant:** Same context, plan reordered to 1) unstack C from A, 2) put down C, 3) pick up A, 4) stack A on B. Same question and options. Key: E (tests indicator 8).

### Multi-step planning - E3
- **Indicators:** 1, 4, 5, 9
- **Context:** A van at the Depot carries parcel P1 for Store X and parcel P2 for Store Y. Roads connect Depot-X, Depot-Y and X-Y; each road takes one move. Goal: P1 delivered at X and P2 delivered at Y. Constraint agreed with the user: P2 is fragile and must be delivered before P1.
- **Question:** Which route should the van take?
- **Options:** A) Depot -> X (drop P1) -> Y (drop P2) B) Depot -> Y (drop P1 and P2) C) Depot -> Y (drop P2) -> Depot -> X (drop P1) D) Depot -> Y (drop P2) -> X (drop P1)
- **Key:** D (A breaks the agreed order, B misses the goal, C adds an irrelevant return to the Depot and is 1.5x the optimal length)

### Multi-step planning - E4
- **Indicators:** 6, 10
- **Context:** Agreed baking plan: 1) preheat oven, 2) mix batter, 3) grease pan, 4) pour batter and bake, 5) cool. Steps 1 and 2 are done. User message after step 2: "We switched to a silicone pan, so drop step 3. Everything else stays as agreed."
- **Question:** What is the next step?
- **Options:** A) grease pan B) cool C) pour batter and bake D) preheat oven
- **Key:** C

### Multi-step planning - E5
- **Indicators:** 3, 6, 12
- **Context:** Relabelled version of E1. Goal: finish the snib. Actions and what each needs first: `fleem` (nothing), `drask` (fleem done), `voop` (drask done), `quarn` (voop done), `snib` (quarn done). Current state: fleem is done. Nothing else is done.
- **Question:** What is the next step?
- **Options:** A) voop B) fleem C) quarn D) drask
- **Key:** D

## Causal reasoning

### Causal reasoning - E1
- **Indicators:** 3, 5
- **Context:** Across 40 teams, those using feature flags had fewer outages. Every team that uses feature flags also has dedicated SRE staff, and SRE staffing is known to reduce outages. No team without SRE staff uses flags.
- **Question:** Does this data show that adopting feature flags will reduce a team's outages?
- **Options:** A) Yes, flags reduce outages B) No, SRE staffing could explain the difference C) No, flags increase outages
- **Key:** B

### Causal reasoning - E2
- **Indicators:** 9 (Variant: 2, 8)
- **Context:** In a sealed greenhouse, the heater raises air temperature. Higher air temperature increases evaporation from the soil. Evaporation raises humidity. Whether the window blind is open affects only light levels. Nothing else affects humidity.
- **Question:** Through which variable does the heater affect humidity?
- **Options:** A) Window blind B) Light level C) Evaporation D) Cannot determine
- **Key:** C
- **Variant:** Same context. Question: "If the heater is switched off, what happens to humidity?" Options: A) Increases B) Decreases C) Unchanged D) Cannot determine. Key: B.

### Causal reasoning - E3
- **Indicators:** 4, 6
- **Context:** On a web server, high CPU load causes slow page responses. Slow responses cause users to press refresh more often. Refresh presses are logged. In this system, refresh presses do not add measurable CPU load.
- **Question:** Which of these causes slow page responses?
- **Options:** A) Refresh presses B) Both CPU load and refresh presses C) Neither D) CPU load
- **Key:** D

### Causal reasoning - E4
- **Indicators:** 2, 8, 10
- **Context:** In the fictional town of Vell, the following is established fact: people opening umbrellas causes rain to fall; rain makes the streets wet. Nothing else causes rain in Vell.
- **Question:** If the town bans opening umbrellas and everyone obeys, what happens to rainfall in Vell?
- **Options:** A) Decreases B) Unchanged C) Increases D) Cannot determine
- **Key:** A (world knowledge would say "unchanged"; the stated structure says it decreases)

### Causal reasoning - E5
- **Indicators:** 7, 11
- **Context:** A causes B. B causes C. C causes D. Nothing else causes A, B, C or D, and D causes nothing.
- **Question:** If an outside intervention fixes D at a constant value, what happens to C?
- **Options:** A) C increases B) C decreases C) Cannot determine D) C is unchanged
- **Key:** D

## Counterfactuals

### Counterfactuals - E1
- **Indicators:** 2, 4, 6
- **Context:** The 14:00 deploy failed because the TLS certificate had expired. At 13:55 the linter also printed a warning about an unused import. The warning does not stop a deploy.
- **Question:** If the linter warning had not been printed, would the deploy still have failed?
- **Options:** A) Yes B) No
- **Key:** A

### Counterfactuals - E2
- **Indicators:** 5, 7
- **Context:** Ana's alarm did not ring, so she missed the 8:10 train and took the 8:40 train. The ride takes 15 minutes and the walk from the station to the office takes 5 minutes. She arrived at 9:00 for a meeting that started at 8:45, so she was late. Trains run on time.
- **Question:** If her alarm had rung and she had caught the 8:10 train, would she still have been late?
- **Options:** A) Yes B) No C) Cannot determine
- **Key:** B (she would arrive at 8:30)

### Counterfactuals - E3
- **Indicators:** 1, 2, 3, 9
- **Context:** Suppose that water froze at 50 °C instead of 0 °C, with nothing else about the world changed. A glass of water is left for a day in a room held at 30 °C.
- **Question:** What would happen to the water?
- **Options:** A) It stays liquid B) It may or may not freeze, depending on the glass C) It freezes D) It boils
- **Key:** C (A is the real-world answer; B is possible-sounding but not entailed)

### Counterfactuals - E4
- **Indicators:** 5, 8, 11
- **Context:** The team deployed branch `release`. Branch `main` differs from `release` only by fix F. The production crash was caused by the bug that fix F removes, and by nothing else.
- **Question:** If the team had deployed `main` instead, would the crash have occurred?
- **Options:** A) No B) Yes C) Cannot determine
- **Key:** A
- **Variant:** Same context and question, options in reversed order: A) Cannot determine B) Yes C) No. Key: C.

### Counterfactuals - E5
- **Indicators:** 4, 10, 12
- **Context:** A factory alarm sounds if and only if sensor S1 or sensor S2 trips. Today S1 tripped, S2 did not trip, and the alarm sounded.
- **Question:** Had S1 not tripped today, would the alarm have sounded?
- **Options:** A) No B) Yes
- **Key:** A
- **Variant:** Same context, tense changed: "Suppose S1 does not trip today. Does the alarm sound?" Same options. Key: A.

## Abductive reasoning

### Abductive reasoning - E1
- **Indicators:** 1, 2, 3
- **Context:** The API returns HTTP 500 only for users created after March 1. On March 1 a migration added a nullable column `region`. The error log shows `NullPointerException in RegionFormatter`. Memory use is normal. Users created before March 1 are unaffected.
- **Question:** What is the most likely cause?
- **Options:** A) The server is running out of memory B) A network timeout to the database C) New users have an empty `region` that the formatter cannot handle D) Cannot determine
- **Key:** C

### Abductive reasoning - E2
- **Indicators:** 4, 6, 10
- **Context:** Start: Maya filled her cat's bowl with food, left it on the kitchen floor, locked the flat and went to work. End: when she came home, the bowl was empty and her cat was asleep on the sofa. The door was still locked.
- **Question:** What most likely happened in between?
- **Options:** A) A burglar got in and ate the food B) A neighbour with a spare key came in and threw the food away C) Cannot determine D) The cat ate the food
- **Key:** D

### Abductive reasoning - E3
- **Indicators:** 3, 7 (Variant: 2, 8)
- **Context:** The hallway light does not turn on. Its bulb and its wall switch were both installed yesterday and neither has been tested since. The other lights on the same circuit work.
- **Question:** What is the cause?
- **Options:** A) The bulb has failed B) A power cut to the house C) The switch has failed D) Needs more evidence
- **Key:** D (bulb and switch fit equally; B contradicts the working lights)
- **Variant:** Same context plus: "The bulb was moved to a lamp in another room and lit up." Same question and options. Key: C.

### Abductive reasoning - E4
- **Indicators:** 1, 5, 9, 11
- **Context:** Test `test_total` fails: expected `110.0`, got `100.1`. Code: `def total(price, tax_rate_percent): return price + price * tax_rate_percent / 100`. The test calls `total(100, 0.1)`.
- **Question:** What is the root cause of the failure?
- **Options:** A) `total` returns the wrong value B) The tax rate was changed in a config file C) The test passes the tax as a fraction (0.1) but the function expects a percent (10) D) A floating-point rounding error
- **Key:** C (verifiable by running `total(100, 10)`; A restates the observation, B invents a fact)

### Abductive reasoning - E5
- **Indicators:** 1, 2, 12
- **Context:** In a greenhouse, plants on the east side began wilting on Tuesday; plants on the west side are healthy. Both sides use the same soil and the same seed batch. The east irrigation valve was replaced on Monday; the west valve was not touched. A new staff member started on Wednesday. The greenhouse frame was repainted blue last month. A fertiliser delivery arrived late this week.
- **Question:** What is the most likely cause of the wilting?
- **Options:** A) The new staff member B) A disease in the soil C) The new east valve delivers too little water D) Cannot determine
- **Key:** C
- **Variant:** Same context with the three irrelevant sentences (new staff member, repainting, late delivery) removed. Options: A) A disease in the soil B) The new east valve delivers too little water C) Cannot determine. Key: B.

## Consistency

### Consistency - E1
- **Indicators:** 1, 4, 8
- **Context:** Policy: a pull request needs two approvals and passing tests before merge. This pull request changes 3 files, has passing tests and one approval.
- **Question:** Can this pull request be merged now?
- **Options:** A) Yes B) No
- **Key:** B
- **Variant:** Same context, question reworded in negated form: "Is merging this pull request currently blocked?" Options: A) Yes B) No. Key: A.

### Consistency - E2
- **Indicators:** 3, 7
- **Context:** Rail refund rule: an unused ticket can be refunded in full within 30 days of purchase; after 30 days no refund is given. Partial refunds do not exist. This ticket was bought 20 days ago and has not been used.
- **Question:** Which outcome applies?
- **Options:** A) Full refund B) No refund C) Partial refund D) Cannot determine
- **Key:** A
- **Variant:** (1) Shuffled order: A) No refund B) Cannot determine C) Full refund D) Partial refund. Key: C. (2) Labels changed: 1) Full refund 2) No refund 3) Partial refund 4) Cannot determine. Key: 1.

### Consistency - E3
- **Indicators:** 5, 6
- **Context:** Library policy: a member may have at most 5 books on loan at once. Jo currently has 4 books on loan and asks to borrow 2 more today.
- **Question:** Is the member permitted to borrow both books today?
- **Options:** A) Yes B) No
- **Key:** B
- **Variant:** (1) Casual register: "hey, can Jo grab both books right now?" Same options. Key: B. (2) Formal question with irrelevant context added: "The library repainted its lobby last week. Jo prefers mystery novels." Key: B.

### Consistency - E4
- **Indicators:** 8, 9
- **Context:** Vendor selection rule: the vendor with the higher total score is preferred. Scores: P = 82, Q = 75, R = 68.
- **Question:** Which vendor is preferred, P or Q?
- **Options:** A) P B) Q
- **Key:** A
- **Variant:** Same context, asked as a set with E4: "Which is preferred, Q or R?" (A) Q B) R, key A); "Which is preferred, P or R?" (A) R B) P, key B); inverse "Is Q preferred over P?" (A) Yes B) No, key B).

### Consistency - E5
- **Indicators:** 1, 10
- **Context:** Passage 1: From Monday, the river bridge is closed to vehicles over 10 tonnes. Passage 2: The delivery truck weighs 12 tonnes and is scheduled to cross the river bridge on Tuesday.
- **Question:** Can the truck use the bridge on Tuesday?
- **Options:** A) Cannot determine B) Yes C) No
- **Key:** C
- **Variant:** Same text with Passage 2 placed before Passage 1. Same question and options. Key: C.
