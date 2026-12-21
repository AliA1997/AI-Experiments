# Conclusion from experiments

## Bottom line
Jev is not a good replacement for Opus on decisions. Use it as a cheap pre-filter that screens many short texts with a yes/no question, and let Opus make the final call.

## Round 2 results (evals2/results2.md, 2026-12-20)
- Accuracy on 336 harder PEO items (19 metrics, half code and half business):
  - Opus alone: **335/336 (99.7%)**.
  - Opus + Jev: **298 (88.7%)**.
  - Sonnet + Jev: **299 (89.0%)**.
- On the questions where exactly one case was right, Opus alone was right 38 times and Opus + Jev was right once (exact sign test p = 1.5e-10).
- Per-metric verdicts against the hypothesis:
  - Confirmed: **Context-length degradation**. Opus got 48/48 and Opus + Jev got 38/48, Holm p = 0.037. Sonnet + Jev fell from 15/16 to 13/16 to 10/16 as the filler grew from none to about 6k to about 16k words.
  - Confirmed before correction only: Distribution shift, where Opus got 16 and Jev 10.
  - Wrong before correction only: Exploration vs exploitation was predicted for Jev, but Opus got 16 and Jev 9.
  - Not supported (no significant difference): the other 16 metrics.
  - **Jev won no metric.**
- Jev's predicted strengths did not show up:
  - It gave the same answer on both runs for only 96.7% (Opus claims) and 93.8% (Sonnet claims) of questions.
  - Its expected calibration error (ECE) was about 0.085–0.089. It was underconfident: mean confidence 0.80 against accuracy 0.89.
- Who writes the claims does not matter. Opus's hand-written claims and Sonnet's template claims gave the same accuracy (7 vs 8 discordant questions, p = 1.0).
- Cost and speed (cost.json, approximate):
  - Jev judged all 1,344 claims in about 2 minutes for about $0.12.
  - Opus writing the claims cost about as much as Opus answering directly ($1.75 vs $2.06) and was slower.
  - Sonnet template claims plus Jev cost about $0.28. That is about 6.5x cheaper per correct answer than Opus, with 11 points lower accuracy.

## Round 1 agrees
Opus got 246/248, and both Jev cases got 235/248. Out of 36 metrics: 1 prediction confirmed, 2 wrong, 31 ties, and 2 untested.

## Caveats
- Opus is at its ceiling (99.7%), so the test cannot show where Opus is strong. It can only show where Jev loses.
- The items were written by Claude subagents. That may give Opus a home advantage.
- The key audit saw the keys, so it is not fully independent. It flagged 0 items.
- There was a single Opus run, so Opus consistency was not measured.
- On long contexts, Opus used Grep to find the facts instead of reading the filler. That is realistic for Claude Code, but it is a harness advantage, not raw model ability.
- Costs come from subagent token totals at assumed prices ($4 per million for Opus, $3 for Sonnet, $0.042 for Jev).
- The 16 items per metric give low power. Only large gaps reach significance.
- This tests decision-making. It does not test Jev's designed job of locating code by description.
- One question (q0296) was marked incomplete in the Jev output even though all its options appear in it. Its effect is negligible.
