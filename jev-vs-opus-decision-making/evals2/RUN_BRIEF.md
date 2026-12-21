# Round 2 run brief (for subagents)

Folder: `C:\Users\devmt\projects\AI-Experiments\jev-vs-opus-decision-making\evals2`.
Question files: `questions\partNN.json` (NN = 01..16). Each is a JSON array of `{qid, context, question, options}`.

NEVER read `keymap.json`, `items\`, `answers\` of other cases, `..\evals\`, or `..\rubrics\`. You must work blind to the answer key.
Do not use tools other than Read and Write (no scripts that score anything). Do not run `jev`.

## Task ANSWER (case opus)
For every question in your parts, read the context and pick the single best option yourself.
Write `answers\opus_r1\partNN.json` as one JSON object: `{"q0001": {"answer": "B", "conf": 0.8}, ...}`
`conf` = your probability (0 to 1) that your pick is right. Every qid in the part must appear.

## Task CLAIMS (cases opus_jev / sonnet_jev)
A small yes/no judge will later see the context, the question and ONE claim, and say whether the claim is the correct answer. Turn every option into one self-contained declarative sentence that states that option as the answer to the question (restate the question's subject so the sentence stands alone).
Rules: keep the option's meaning exactly; add no reasoning, no hints, no hedging, no judgement of whether it is right; do not try to solve the question; similar length across options.
Write `claims\<case>\partNN.json`: `{"q0001": {"A": "...", "B": "...", ...}, ...}` with every qid and every option letter.

## Finish
Check each file you wrote parses as JSON and covers every qid (and every option for claims). Reply with only: files written and counts.
