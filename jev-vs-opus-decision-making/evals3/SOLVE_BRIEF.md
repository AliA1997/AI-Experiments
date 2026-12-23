# Blind answering brief (round 3)

Folder: `C:\Users\devmt\projects\AI-Experiments\jev-vs-opus-decision-making\evals3`.
Question files: `questions\partNN.json`. Each file is a JSON array of
`{qid, context, question, options}`. There are NO answer keys in those files.

Rules:
- Read ONLY the part files named in your prompt. Do not list directories and do not
  read `items\`, `keymap.json`, `answers\`, `verification\` or any other file.
- Use only the Read tool (to read a part file) and the Write tool (to write your
  answer file). Do NOT use Grep, Glob, Bash, WebSearch or any other tool. Do not run
  `jev`. Do not write scripts that score anything.
- Read the entire part file. Do not skip or skim any context.
- For every qid, read the context and question, pick the single best option, and
  give `conf`: your probability (a number from 0 to 1) that your pick is correct.
  Be honest about uncertainty; do not give every question 0.9. For Sonnet
  verification runs also give `why`, one short sentence stating the reason for your
  pick.
- Write `answers\<folder>\partNN.json` (or `verification\sonnet\partNN.json`) as one
  JSON object: `{"q0001": {"answer": "B", "conf": 0.8}, ...}` (plus `"why"` for
  Sonnet). Every qid in each assigned part must appear exactly once.

When done, reply with only: files written, number of questions answered, and any
part that worried you.
