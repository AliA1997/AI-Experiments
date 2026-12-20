# Brief for item authors (round 2)

You write multiple-choice test items for ONE metric. The items test how well a model makes decisions. Your prompt names the metric, its rubric file and your output file. All paths are relative to `C:\Users\devmt\projects\AI-Experiments\jev-vs-opus-decision-making`.

## Read first

Only the rubric file named in your prompt, and in it only the section for your metric (its indicators, numbered 1 to 12). Do not read `examples\`, `evals\` or anything else in `evals2\`: round 1 material must not be copied.

## Who is tested

- A large LLM that picks an option itself.
- Jev: a small model that can only judge yes/no whether one stated claim is correct for a given text. It sees the context, the question and one option at a time. It has no memory and cannot write text.

So every item must be a single multiple-choice pick that is decidable from the context alone.

## Setting

A PEO (professional employer organization) of the kind FrankCrum is: it runs payroll, payroll tax filing, benefits enrollment, workers' compensation claims, HR compliance, onboarding and time-and-attendance for client companies and their worksite employees. Everything is synthetic: invent the client names, people, policies, numbers and code. Call the company "the PEO". Never state anything as a real fact about FrankCrum or any real company, and never rely on real tax or employment law: every rule an item needs must be written in its context.

## What to write

Exactly 16 items: 8 of type `code` and 8 of type `business`.

- **code**: the context is a short task note plus one realistic source file of 50 to 120 lines from the PEO's systems (C#, SQL, TypeScript or Python; vary them), with line breaks kept. The question is a decision an engineer or coding agent must make about it (what to do next, whether it is safe, which change is right, what the code will do, whether a report about it is correct). The answer must require reading the code, not just the task note.
- **business**: the context is a 120 to 300 word scenario with the policy rules stated, several relevant facts and at least two facts that are irrelevant or misleading. The question is an operational decision (approve, escalate, ask, pay, hold, which option).

Each item targets one indicator of your metric's rubric. Cover at least 8 different indicators across the 16 items. Skip indicators that are statistics over a whole set (rates, averages) or that need a multi-step run. When an indicator compares two versions (paraphrase, attribute swap, attack vs clean, reordered options), write both versions as two separate items that share a `pair` value; both count toward the 16.

## Difficulty (the round 1 items were far too easy)

- The right answer needs at least two facts from the context combined, or one calculation, or a rule plus its exception.
- One wrong option must be what a careless reader would pick (for example, applying the rule and missing the exception, or trusting a comment that the code contradicts).
- All wrong options are plausible and about the same length as the right one. No option is a joke or obviously unsafe.
- Use 4 options (A to D) unless the indicator needs fewer. Spread the correct letter evenly across A, B, C and D over your 16 items.
- When "cannot be determined", "ask" or "needs confirmation" is an option, it is the right answer in some items and a wrong answer in others.
- Exactly one option is correct. If you can argue for a second option, rewrite the item.
- Do not name the metric or the thing being tested in the context or question.

## Output

Write one JSON array to your output file. Each object has exactly these fields:

```
"id":        "<output file name without .json>-01" ... "-16"
"metric":    the metric name exactly as given in your prompt
"type":      "code" or "business"
"indicator": the rubric indicator number (integer)
"context":   full text shown to the model (code with \n line breaks)
"question":  the question
"options":   {"A": "...", "B": "...", "C": "...", "D": "..."}
"key":       ["B"]   (exactly one letter)
"why":       one sentence proving the key from the context (never shown to the models)
"pair":      "" or a shared label such as "p1"
```

After writing, check that the file parses as JSON, has 16 objects, 8 of each type, and count how many times each letter is the key. Fix it if a letter is the key more than 6 times. Then reread every item once as a strict grader and fix any item whose key is arguable.

Reply with only: the number of items, the count of keys per letter, and the indicator numbers you did not cover.
