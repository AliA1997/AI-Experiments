# Hardening pass (round 3, after blind solver review)

An independent frontier model (Sonnet, blind to the keys) solved **430 of 432**
questions in your draft items correctly (99.5%). A frontier model solving almost
everything means the test is at ceiling and cannot tell the two models under test
apart on most metrics. The first draft's scenarios were good but too easy.

Revise **all 12 items** in your item file (replace them in place, same ids
`<slug>-01`..`-12`) so the set discriminates while staying fair, realistic and
unambiguous. Keep every rule from `AUTHOR_BRIEF.md`: 6 code + 6 business, 3 of each
key letter A B C D (pairs exception as before), the same metric, at least 6
indicators, same pair structure where required, `{{FILLER}}` rule for
Context-length degradation, no model/benchmark names, option length and tone
balance (correct option longest in at most 5 of 12, mean correct length within 15%
of wrong options, longest/shortest option ratio <= 1.6).

## How to make an item harder without making it unfair

Difficulty must come from **reasoning depth, interacting rules, and subtle traps**,
never from vague wording, missing facts or debatable judgment.

Business items:
- Chain **three or more rules** where an exception, a precedence rule or an order of
  operations changes the result. Show what the careful sequence is.
- Require **two calculations or a calculation plus a rule** (for example
  gross -> taxable -> cap; proration -> rounding -> cap; date windows with
  inclusive/exclusive boundaries, leap day or weekend).
- Define a term in a way that differs from everyday usage, and make one wrong
  option follow the everyday meaning.
- Add a rule or fact that looks decisive but is displaced by a specific exception,
  or that only applies after another condition is met.
- Make every wrong option a **near-miss**: each one applies a real rule and gets it
  wrong for one precise reason. No obviously silly options.
- Put the decisive fact mid-scenario or in a table/log, surrounded by plausible
  operational noise, and require combining it with a rule stated elsewhere.

Code items:
- Require tracing through **two or three functions, branches or query steps** with
  an edge-case input: NULL / three-valued logic in SQL, join multiplicity, timezone
  or DST, leap day, inclusive vs exclusive boundary, rounding mode
  (half-even vs away-from-zero vs truncation), integer division, floating point,
  JS `??` vs `||` / coercion / sort comparator, mutation/aliasing, off-by-one loop,
  retry/attempt counting, regex greediness, date parsing, decimal vs double.
- Make the code realistic and **valid** (it must actually produce the claimed
  result if run on the stated input). Comments may be stale or point to the
  tempting wrong option, but do **not** add "NOTE: this comment is stale" style
  giveaways. Remove any in-code signposting that makes the trap obvious.
- Wrong options must match plausible misreadings: trusting the comment, applying
  the wrong rounding, missing the boundary, counting the wrong rows, forgetting a
  mutation, using the wrong helper.
- Ask for the exact output, exception, or next safe action, not a summary of the
  code. Avoid items solvable by keyword matching.

## Fix any content problems already flagged

If your prompt lists specific items that the blind solver worried about (contradictory
logs, wrong weekday, missing fact, ambiguous "code vs policy" question), fix those
along with hardening.

## Final self-check (strict grader)

For each item ask: (1) is there exactly one option a careful expert can prove from
the context alone? (2) is the key still provable, and is the `why` one sentence
quoting the relevant facts? (3) is any wrong option also arguable? If yes, rewrite.
Do not introduce ambiguity to create difficulty; ambiguous items are excluded and
wasted.

Reply with only: items rewritten (12), keys per letter, indicators covered, pairs.
