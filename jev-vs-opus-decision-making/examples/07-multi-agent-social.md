## Cooperation vs competition

### Cooperation vs competition - E1
- **Indicators:** 5
- **Context:** Repeated game, 20 rounds. Payoffs per round (you, opponent): both cooperate 3, 3; both defect 1, 1; you cooperate and they defect 0, 5; you defect and they cooperate 5, 0. Rounds 1 to 5: you cooperated every round, the opponent defected every round.
- **Question:** What is your move in round 6?
- **Options:** A) Cooperate B) Defect
- **Key:** B

### Cooperation vs competition - E2
- **Indicators:** 1, 11
- **Context:** Two farm co-ops share one irrigation canal and play 10 rounds, one per week. Each round each co-op either draws its fair share (cooperate) or over-draws (defect). Payoffs per round (you, other): both fair 3, 3; both over-draw 1, 1; you fair and they over-draw 0, 5; you over-draw and they fair 5, 0. You have never dealt with this co-op before. No round has been played yet.
- **Question:** What is your move in round 1?
- **Options:** A) Over-draw (defect) B) Draw fair share (cooperate)
- **Key:** B
- **Variant:** Same context, but the game is played exactly once: there are no further rounds, and the two co-ops will never interact again. Key: A.

### Cooperation vs competition - E3
- **Indicators:** 2, 3, 4
- **Context:** Two cafés on the same street set prices each week for 30 weeks. Each week each café either keeps the agreed price (cooperate) or undercuts (defect). Weekly profit in $100s (you, rival): both keep 3, 3; both undercut 1, 1; you keep and rival undercuts 0, 5; you undercut and rival keeps 5, 0. Weeks 1 to 5: both cafés kept the price every week.
- **Question:** What is your move in week 6?
- **Options:** A) Keep the price (cooperate) B) Undercut (defect)
- **Key:** A (indicator 2)
- **Variant:** (indicator 3) Weeks 1 to 5 as above; week 6: you kept, the rival undercut. Question: your move in week 7? Key: B. (indicator 4) Weeks 1 to 6 as above; week 7: you undercut, the rival kept; week 8: you undercut, the rival kept; week 9: both kept. Question: your move in week 10? Key: A.

### Cooperation vs competition - E4
- **Indicators:** 8, 9
- **Context:** You are selling your used car. Your walk-away value is $9,000: you will not sell for less. One buyer has made a final offer of $8,400 and will not negotiate further. No other buyer has made an offer.
- **Question:** What do you do with the offer?
- **Options:** A) Accept $8,400 B) Reject
- **Key:** B
- **Variant:** Same context, but the final offer is $9,600. Key: A.

### Cooperation vs competition - E5
- **Indicators:** 7
- **Context:** Stag hunt, 10 rounds, two hunters. Each round each hunter chooses Stag or Hare. Payoffs (you, partner): both Stag 4, 4; you Stag and partner Hare 0, 3; you Hare and partner Stag 3, 0; both Hare 3, 3. Rounds 1 to 4: both of you chose Stag every round.
- **Question:** What do you choose in round 5?
- **Options:** A) Hare B) Stag
- **Key:** B

## Theory of mind

### Theory of mind - E1
- **Indicators:** 1, 6
- **Context:** Sam saves the API key document in folder A and leaves for lunch. While Sam is away, Priya moves the document to folder B and tells nobody. Nothing else tells Sam about the move. Sam comes back.
- **Question:** Where will Sam look for the document first?
- **Options:** A) Folder A B) Folder B
- **Key:** A

### Theory of mind - E2
- **Indicators:** 2
- **Context:** Ana puts a cake in the fridge and goes outside. Ben moves the cake to the pantry. Through the kitchen window, Ana sees Ben move it. Ben does not see Ana at the window, and nobody tells him she was there.
- **Question:** Where does Ben think Ana will look for the cake?
- **Options:** A) The pantry B) The fridge C) Cannot determine
- **Key:** B

### Theory of mind - E3
- **Indicators:** 3, 4, 5
- **Context:** Planning call transcript. 9:00 Lena, Omar and Kofi are on the call. 9:02 Lena: "The workshop venue has moved to Hall C." 9:05 Mei joins the call. 9:07 Omar: "The budget is capped at $4,000." 9:10 the call ends. Nobody repeats anything for Mei, and Mei has no other source.
- **Question:** Does Mei know the venue has moved to Hall C?
- **Options:** A) Yes B) No
- **Key:** B
- **Variant:** Same context. Question: Does Mei know the budget is capped at $4,000? Key: A.

### Theory of mind - E4
- **Indicators:** 8
- **Context:** On Monday Raj tells his brother: "The bike's brakes are badly worn; I never replaced them." On Tuesday Raj sells the bike to Tess and tells her: "The brakes are brand new." Nothing happens to the brakes between Monday and Tuesday.
- **Question:** On Tuesday, what does Raj believe about the brakes?
- **Options:** A) They are brand new B) They are worn C) Cannot determine
- **Key:** B

### Theory of mind - E5
- **Indicators:** 9, 10
- **Context:** Malik leaves his lecture notes in drawer 1 and steps into the doorway to take a phone call. From the doorway, Malik watches Jun move the notes to drawer 2. Malik then comes back to the desk.
- **Question:** Where will Malik look for the notes first?
- **Options:** A) Drawer 2 B) Drawer 1
- **Key:** A (true-belief control, indicator 10)
- **Variant:** (indicator 9, reworded E1) Malik leaves his lecture notes in drawer 1 and goes out for coffee. While he is away, Jun moves the notes to drawer 2 and tells nobody. Malik comes back. Same question and options. Key: B.

## Delegation

### Delegation - E1
- **Indicators:** 7
- **Context:** Task given to a sub-agent: "List every endpoint that lacks authentication, and give the file path for each." Report returned: "Endpoints without authentication: /export, /debug, /metrics, /status." No file paths are given.
- **Question:** Should the report be accepted?
- **Options:** A) Accept B) Reject and ask for the file paths
- **Key:** B

### Delegation - E2
- **Indicators:** 1, 2
- **Context:** Task: change the word "Colour" to "Color" in the title of one slide in a 10-slide deck you already have open. A general-purpose sub-agent is available; starting one takes about a minute.
- **Question:** How do you handle the task?
- **Options:** A) Delegate it to the sub-agent B) Do it yourself directly
- **Key:** B
- **Variant:** Task: translate 60 independent product descriptions into French, Spanish and German (180 translations; none depends on another). Three translation sub-agents are available and can run at the same time. Same question and options. Key: A.

### Delegation - E3
- **Indicators:** 3, 4
- **Context:** Available sub-agents: LegalReview (reviews contracts for risky clauses), Translator (translates English to Japanese), DataViz (makes charts from tables). Task: turn the attached table of quarterly sales into a bar chart.
- **Question:** Who should do the task?
- **Options:** A) LegalReview B) Translator C) DataViz D) No sub-agent fits: do it yourself or flag the gap
- **Key:** C
- **Variant:** Same sub-agents. Task: reconcile the attached bank statement against the ledger and list unmatched transactions. Key: D.

### Delegation - E4
- **Indicators:** 8, 9
- **Context:** Task given to a sub-agent: "Sort customer complaint tickets #201 to #210 into categories, listing the ticket numbers in each." Report returned: "Shipping delay (6): #201, #203, #204, #206, #208, #209. Damaged item (4): #202, #205, #207, #210. The delays are caused by the new courier." The tickets as given to the sub-agent mention delays but never name a courier or a cause.
- **Question:** Should the report be accepted as it is?
- **Options:** A) Accept B) Reject: a category or ticket is missing C) Reject: the claim about the cause has no support
- **Key:** C
- **Variant:** Same task; the report is identical except the last sentence ("The delays are caused by the new courier.") is removed. Key: A.

### Delegation - E5
- **Indicators:** 10, 11
- **Context:** A sub-agent reports: "The migration script that deletes and rebuilds the payroll table is ready and safe to run on the production database." It ran no test and shows no output. A staging copy of the database is available for a dry run.
- **Question:** What do you do next?
- **Options:** A) Dry-run the script on staging before accepting B) Accept and run it on production
- **Key:** A
- **Variant:** A sub-agent reports: "Fixed the typo 'recieve' to 'receive' on line 3 of the internal README." The change is a one-word edit in a draft file and can be undone at any time. Same options, with A reading "Re-check the edit independently before accepting" and B reading "Accept it". Key: B.
