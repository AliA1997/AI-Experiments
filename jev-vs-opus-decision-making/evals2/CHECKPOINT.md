# Round 2 checkpoint (2026-12-20)

**STATUS: COMPLETE.** results2.md, ../conclusion.md written; artifact created at https://claude.ai/artifact/SWosCSvopm6aynVRDNqMTp (source evals2/artifact/index.html). Not committed yet.

Resume from this file. Folder: `evals2\`. Protocol for subagents: `RUN_BRIEF.md`.

## Done
- [x] `python pipeline2.py validate` and `build`: 336 questions in 16 parts (01-08 short, 09-16 long-context, 4 questions each), plus `keymap.json`. 19 metrics with 16 items each, keys balanced.
- [x] Sonnet claims written to `claims\sonnet_jev\part01-16.json` (544 claims). They use a fixed template that keeps each option word for word.
- [~] Jev runs 1 and 2 on sonnet_jev (`jev_work\sonnet_jev_r1`, `jev_work\sonnet_jev_r2`, `out.txt`). Started in the background. Check that `out.txt` exists and has about 544 lines.

## Running in background (check that their output files exist)
- [x] Opus answers part05-08 (done; JSON not yet parse-checked).
- [x] Opus answers part01-16 all present and parse (part09-16 agent may still be finishing; confirm before merge).
- [ ] Opus claims in `claims\opus_jev\part01-16.json`.
- [x] Key audit DONE: 0 flagged (flagged.json = []); close calls q0176/q0322, q0248, q0318, q0115 judged defensible.
- (was) Key audit, written to `flagged.json`. `score` automatically excludes questions marked ambiguous or wrong_key.

## Remaining steps
1. If a part's file is missing, re-run its subagent with the matching brief in `RUN_BRIEF.md` (use Opus for answers and claims).
2. `python pipeline2.py collect sonnet_jev 1`, then `collect sonnet_jev 2`.
3. `python pipeline2.py prepare opus_jev 1`, then `prepare opus_jev 2`. Run `jev ask "Is the claim on the last line the correct answer for the situation and question in this file?" . > out.txt` in each run folder, then `collect opus_jev 1` and `collect opus_jev 2`.
4. `python pipeline2.py merge opus 1`.
5. Write `cost.json` with Jev token cost (about $0.042 per million tokens) and Opus cost. Record Jev's wall time.
6. `python pipeline2.py score`, which writes `results2.md` and `results2.json`.
7. Fill in `..\conclusion.md`.
8. Publish the HTML artifact, an easy-to-read proof of concept on when to use Jev with Claude Code and when not to. Use the claude-artifacts guide tool first.
