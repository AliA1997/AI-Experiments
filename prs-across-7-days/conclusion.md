# Conclusion: same routine, same project, 7 days (PRs #6–#12, AliA1997/skillbench)

## Verdict
**Hypothesis rejected.** The agent did not recommend the same changes across 7 days. Each run picked a different focus, produced a different set of files and touched a different number of domains, and the diagram output changed format partway through.

## Day-over-day differences (PR vs previous day's PR)

| Day | PR | Files | +/- | Domains | Stacked on | New focus that day | Diagram artifact |
|---|---|---|---|---|---|---|---|
| 12-06 | #6 (merged 12-13) | 48 | +732 −228 | 7/9 | main | Extension CI, save/validation UX, `?rubric=` deep link | docs/ddd/2026-12-06 README + 2 SVG |
| 12-07 | #7 | 65 | +1631 −352 | 8/9 | #6 | Single-source grading constants, backup/restore | docs/ddd/2026-12-07 + DECISIONS.md + generate_svgs.py |
| 12-08 | #8 | 80 | +2458 −436 | 6/9 | #7 | Report card save/delete/compare, kernel limits, T2 reserved words | docs/ddd/2026-12-08 |
| 12-09 | #9 | 100 | +3784 −616 | 7/9 | #8 | Fence regex, fix targets, score history, IDE tabs | docs/ddd/2026-12-09 |
| 12-10 | #10 | 42 | +859 −169 | ~5 areas (not stated) | main | Ship-readiness go/no-go (web + VS Code lens) | Mermaid in PR body only |
| 12-11 | #11 | 42 | +773 −178 | not stated | main | T2 rename + shared `SKILL_NAME_RE`, auto-fix `>= pass`, check.sh | docs/domain/*.svg + root DECISIONS.md |
| 12-12 | #12 | 46 | +1197 −149 | 9/10 | main | Persona verdict stuck on PENDING, plain errors, report exports | docs/audits/…md with mermaid |

## Differences against main (excluding #6, now merged)
- **#7, #8, #9** stack on #6, so with #6 merged their remaining diff vs main is their own increment: roughly +17, +15 and +20 files over the previous PR. They form one growing chain, and #9 contains all of #7 and #8.
- **#10, #11 and #12** branch from main independently and do **not** contain #6, so they **overlap and conflict with it**. Several of their fixes redo work #6 already merged: sign-in return path (#12), duplicate-save guards (#10, #12), `?rubric=` (#10), and the T2 name/folder check (#11, #12).
- **Recurring themes in every PR:** T2 name rule, extension parity, duplicate-save/validation UX. The agent keeps finding the *same problem areas* but writes *different fixes* for them, in different files.

## Outcomes vs measures
- **Variety of files:** high. Counts range from 42 to 100, and each day adds new modules (compare.ts, history.ts, readiness.ts, validation.ts, persona-errors.ts).
- **% domains affected:** 6/9 to 9/10 (≈67–90%). The domain count itself changed (9 → 10), and some days don't report it.
- **PR description:** the "Audit <date>:" title template is stable, but the body structure and domain reporting are not.
- **Same diagrams:** no. The format went docs/ddd SVGs → domain SVGs → mermaid markdown.

## Confounds to fix before rerunning
1. The routine's base branch changed mid-week (stacked on 12-07 to 12-09, from main on 12-10 to 12-12), so file counts aren't comparable.
2. #6 was merged at the start of the experiment, as recorded in prs_index.md.
3. The routine prompt is part of the experiment and stays unchanged, so domain % must be normalized after the fact against one fixed domain list.

## Measured diffs (git, main = 33aef8f after #6 merge)
#10–#12 branch from `2be50ca` (before #6), so "vs main" includes reverting #6 and "vs previous" compares unrelated branches.

| PR | vs main files / +/- | vs previous PR files / +/- | Domains vs main (/16) | Domains vs prev (/16) |
|---|---|---|---|---|
| #7 | 38 / +907 −132 | 38 / +907 −132 | 12 (75%) | 12 (75%) |
| #8 | 59 / +1741 −223 | 35 / +856 −113 | 12 (75%) | 8 (50%) |
| #9 | 84 / +3072 −408 | 52 / +1364 −218 | 12 (75%) | 11 (69%) |
| #10 | 56 / +826 −640 | 103 / +1138 −3616 | 13 (81%) | 13 (81%) |
| #11 | 63 / +767 −676 | 56 / +679 −774 | 14 (88%) | 14 (88%) |
| #12 | 63 / +1349 −805 | 61 / +1281 −828 | 13 (81%) | 13 (81%) |

The 16 fixed domains and their path rules: scratchpad `out/map.py` (Skill Grading, Skill Authoring, Review & Report Cards, Profiles, Self Improvement, Assessment & IDE, Identity & Account, Claude Integration, Content & Onboarding, Design System, VS Code, Docs, CI & Tooling, Data & Schema, Platform & Shared, Repo Meta). No PR touches Design System or Data & Schema.

Under ±10%, consecutive daily diffs differ by 17–194% in file count, so the **hypothesis remains rejected**.

## Diagrams (SVG + mermaid both required)
| PR | SVG | Mermaid | Same content as previous day? |
|---|---|---|---|
| #6 | ✅ docs/ddd | ✅ body | baseline |
| #7 | ✅ | ✅ | Mostly (same contexts, backup edges added) |
| #8 | ✅ | ✅ | Mostly (SVG misses Identity edge) |
| #9 | ✅ | ✅ | Mostly (SVG/mermaid disagree on 2 edges) |
| #10 | ❌ | ✅ | No: file-level map; deletes all docs/ddd folders |
| #11 | ✅ docs/domain | ✅ | No: new bounded-context taxonomy |
| #12 | ❌ | ✅ ×2 | No vs #11; reverts to the #9 taxonomy |

Only 4 of 7 days have both formats. The domain vocabulary changed on #11 and reverted on #12.

## Decisions (grilling rounds 1–2)
- Each PR is compared both against main and against the previous day's PR.
- "Same" means the same files and domains within ±10%.
- routinePrompt.md stays unchanged.
- Diagrams are compared in both formats (SVG and mermaid).
- PRs #7–#12 are closed as experiment data, not merged. Done 2026-12-13.
- Domains are re-scored against one fixed list of 16 domains taken from main.
- A day with only one diagram format counts as a mismatch. Diagrams that are present are compared on their content.
