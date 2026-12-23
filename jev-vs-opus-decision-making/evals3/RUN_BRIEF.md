# Round 3 run brief (Opus answers)

Folder: `C:\Users\devmt\projects\AI-Experiments\jev-vs-opus-decision-making\evals3`.
Question files: `questions\partNN.json` (NN = 01..). Each is a JSON array of
`{qid, context, question, options}`. There are NO answer keys in those files.

Rules:
- Read ONLY the part files named in your prompt. Do not list directories and do not
  read `items\`, `keymap.json`, `answers\`, `verification\`, `claims\`, `jev_work\`
  or any other file.
- Use only the Read tool (to read a part file) and the Write tool (to write your
  answer file). Do NOT use Grep, Glob, Bash, WebSearch or any other tool. Do not run
  `jev`. Do not write scripts.
- Read the entire part file, including all of a long context. If Read returns only a
  first page or says the file is too large, call Read again with `allow_large: true`
  so you see all of it. Answer from the text given.
- For every qid, read the context and question, pick the single best option, and
  give `conf`: your probability (a number from 0 to 1) that your pick is correct.
  Be honest about uncertainty; do not give every question 0.9.

## Task

Write `answers\<folder>\partNN.json` for each part as one JSON object:
`{"q0001": {"answer": "B", "conf": 0.8}, ...}`.
Every qid in each assigned part must appear exactly once. Create the folder only
through the Write tool's path.

When done, reply with only: files written and number of questions answered.
