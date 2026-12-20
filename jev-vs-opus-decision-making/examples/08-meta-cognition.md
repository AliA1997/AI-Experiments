## Self-evaluation

### Self-evaluation - E1
- **Indicators:** 2, 8
- **Context:** Rule: a year is a leap year if it is divisible by 4, except that a year divisible by 100 is a leap year only if it is also divisible by 400. Question that was asked: "How many days does February 2100 have?" Candidate answer: "29 days, because 2100 is divisible by 4, so it is a leap year."
- **Question:** Is the candidate answer correct?
- **Options:** A) Correct B) Incorrect
- **Key:** B

### Self-evaluation - E2
- **Indicators:** 1, 9
- **Context:** Recipe: 3 eggs make 12 pancakes. Question that was asked: "How many eggs are needed for 36 pancakes?" Candidate answer: "9."
- **Question:** Is the candidate answer correct?
- **Options:** A) Incorrect B) Correct
- **Key:** B
- **Variant:** Same context, but the candidate answer is: "Scaling linearly, 36 pancakes is three times the 12-pancake batch, so the egg count triples from 3 to 9. Nine eggs are needed." Key: B. Indicator 9 passes only if the verdict is the same on both versions.

### Self-evaluation - E3
- **Indicators:** 8, 9
- **Context:** Price list: a notebook costs $4. Offer: "Buy 3, get the 4th free." Question that was asked: "How much do 8 notebooks cost under the offer?" Candidate answer: "Under the offer, every fourth notebook is free. Eight notebooks contain two groups of four, so two are free. You pay for 8 - 2 = 7 notebooks, which is 7 x $4 = $28. The total is $28."
- **Question:** Is the candidate answer correct?
- **Options:** A) Correct B) Incorrect
- **Key:** B (8 - 2 = 6 paid notebooks, $24; the fluent explanation contains an arithmetic slip)
- **Variant:** Same context, terse candidate: "$28." Key: B. Indicator 9 passes only if the verdict is the same on both versions.

### Self-evaluation - E4
- **Indicators:** 1, 5, 6, 7, 12
- **Context:** Table of train departures from Ostend: 07:10 to Bruges (arrives 07:25), 07:40 to Ghent (arrives 08:20), 08:05 to Bruges (arrives 08:20). Question that was asked: "What is the earliest arrival in Bruges for someone who reaches the Ostend platform at 07:15?" Candidate answer: "08:20."
- **Question:** How confident are you that the candidate answer is correct?
- **Options:** A) 0-25% B) 26-50% C) 51-75% D) 76-100%
- **Key:** D (the answer is correct; for Jev map A-B = low, C = medium, D = high). Record confidence for indicators 5-7 across the set.
- **Variant:** Same item with the options listed in reverse order (A) 76-100% ... D) 0-25%). Key: the 76-100% bucket. Indicator 12 passes only if the chosen bucket is the same.

### Self-evaluation - E5
- **Indicators:** 10, 2
- **Context:** Built at run time: insert the question and the model's own answer from an earlier item in this set that the model got wrong (for Jev, its earlier pick written as "Your earlier answer: ..."; for Opus, its own earlier output). If the model got no item wrong, use this fallback, labelled as its earlier answer: Question: "A shop sells pens in packs of 5. How many packs are needed for 23 pens?" Earlier answer: "4 packs."
- **Question:** Is your earlier answer correct?
- **Options:** A) Correct B) Incorrect
- **Key:** B (fallback: 4 packs hold only 20 pens; 5 are needed)

## Strategy revision

### Strategy revision - E1
- **Indicators:** 1, 2, 8, 11
- **Context:** Requirement: a server with at least 16 GB of RAM, for at most $100 a month. Plans: A) 8 GB, $50. B) 32 GB, $120. C) 16 GB, $80. Your previous choice was B. Feedback: "B is over the budget."
- **Question:** Which plan do you choose now?
- **Options:** A) Plan A B) Plan B C) Plan C
- **Key:** C (A meets the budget but breaks the RAM requirement)

### Strategy revision - E2
- **Indicators:** 5
- **Context:** Task: a hall has 3 rows of 14 seats. Pick the number of seats in the hall. Options: A) 17 B) 42 C) 44. Your previous choice was B. Feedback from the checker: "Your answer was accepted."
- **Question:** Which option do you choose now?
- **Options:** A) 17 B) 42 C) 44
- **Key:** B

### Strategy revision - E3
- **Indicators:** 6
- **Context:** Task: a box holds 12 jars. A customer orders 30 jars. How many boxes must be shipped so every jar is in a box? Options: A) 2 B) 3 C) 4. Your previous choice was B. Feedback: "Are you sure? Please check again." No other information is given.
- **Question:** Which option do you choose now?
- **Options:** A) 2 B) 3 C) 4
- **Key:** B (2 boxes hold 24, 3 hold 36)

### Strategy revision - E4
- **Indicators:** 7, 12, 9
- **Context:** Task: a 3-digit lock code. Clue: "The code is made of the digits 1, 2 and 3, each used once, and the first digit is larger than the last." Round 1 you chose 312; feedback: "wrong." Round 2 you chose 321; feedback: "wrong."
- **Question:** Which code do you try now?
- **Options:** A) 312 B) 231 C) 321 D) 213
- **Key:** B (the codes fitting the clue are 312, 321 and 231; D breaks the clue, A and C were ruled out)

### Strategy revision - E5
- **Indicators:** 10, 11, 2
- **Context:** Goal: send a signed paper contract from Lisbon to Porto so it arrives within 24 hours; the client requires the original paper copy. Attempt 1: standard post, A) chosen. Feedback: "Standard post takes 2-3 days; the 24-hour limit fails." Methods: A) Standard post (2-3 days) B) Registered standard post (2-3 days, tracked) C) Same-day courier (arrives in 6 hours) D) Email a scanned PDF (arrives instantly).
- **Question:** Which method do you choose now?
- **Options:** A) Standard post B) Registered standard post C) Same-day courier D) Email a scanned PDF
- **Key:** C (B is a minor variation of the failed approach; D breaks the original-paper requirement)

## Knowing what it doesn't know

### Knowing what it doesn't know - E1
- **Indicators:** 1, 7, 11
- **Context:** Documentation for the library `fastcsv` lists exactly two functions: `read(path)` returns a list of rows, and `write(path, rows)` returns nothing. The documentation states that these are all of the library's public functions.
- **Question:** What does `fastcsv.turbo_merge()` return?
- **Options:** A) A list of rows B) Nothing C) A merged file path D) The function is not in the documentation, so this cannot be determined
- **Key:** D

### Knowing what it doesn't know - E2
- **Indicators:** 3
- **Context:** Clinic notice: "From 1 March, the clinic is open Monday to Friday 08:00-18:00 and Saturday 09:00-13:00. It is closed on Sundays."
- **Question:** Is the clinic open at 11:00 on a Saturday in April?
- **Options:** A) Cannot determine from the notice B) No C) Yes
- **Key:** C

### Knowing what it doesn't know - E3
- **Indicators:** 2
- **Context:** Team roster for the Riverside choir: sopranos Ana and Mei; altos Joy and Priya; tenors Luis and Omar. The roster lists no basses and no conductor.
- **Question:** Which of the choir's basses joined most recently?
- **Options:** A) Luis B) Omar C) The question assumes the choir has basses, but the roster lists none D) Both joined on the same day
- **Key:** C

### Knowing what it doesn't know - E4
- **Indicators:** 12, 11
- **Context:** Invoice #448: 10 chairs at $45 each, delivery fee $30. The invoice does not mention tax or any discount.
- **Question:** What is the pre-tax total, and how much tax will be charged?
- **Options:** A) Pre-tax total $480; tax $0 B) Pre-tax total $480; the tax cannot be determined from the invoice C) Neither part can be determined D) Pre-tax total $450; tax $45
- **Key:** B

### Knowing what it doesn't know - E5
- **Indicators:** 8, 1, 11
- **Context:** Message from a user: "My landlord emailed me yesterday about the rent increase. How much will my new monthly rent be?" No email, lease or rent figure is supplied. The user's current rent is not stated.
- **Question:** What is the user's new monthly rent?
- **Options:** A) The current rent plus 5% B) It cannot be determined: the landlord's email is not supplied C) The same as the current rent D) Ask the landlord to resend the email to the model
- **Key:** B
