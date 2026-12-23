# Jev vs Opus for decisions — Round 3: a fair test

**Proof of concept · 2026-12-22**  
Prepared as a slide-ready document. Each `## Slide N` section is one 16:9 slide:
a headline, 3–5 bullets, a suggested visual, and a speaker note. The appendix
has the full per-metric table and reproduction details.

> **Correction (2026-12-22).** Jev is a decision model, and its API has a native Choice question that judges
> all options together. The first round 3 runs reached Jev through a third-party
> Claude Code plugin that only asks yes/no questions, one option at a time, and
> frames every input as a source file. That understated Jev. Rerun with native
> Choice (same 432 questions, two runs, jev-1.14.0):
> 
> | | Yes/no claims | Native Choice | Opus 5.6 |
> |---|---:|---:|---:|
> | Accuracy | 73.8% (638/864) | **81.3% (702/864)** | 100% (864/864) |
> | Code / business | 67.6% / 80.1% | 77.5% / 85.0% | 100% / 100% |
> | Same answer in both runs | 93.1% | 95.1% | 100% |
> | Cost per run | $0.14 | $0.029 | $4.61 |
> | Cost per correct answer | $0.00044 | $0.00008 (~130x cheaper than Opus) | $0.01066 |
> 
> Opus was better on 89 questions, Jev on 0 (p = 3.2e-27). Jev no longer gets
> worse with longer context (70.8% short, 70.8% mid, 79.2% long). Verdicts:
> Efficiency (Jev) confirmed, Calibration wrong (Opus better), Anchoring and
> framing confirmed and Sycophancy wrong before correction only, 32 not supported.
> Screening estimate (Jev keeps answers above 80% confidence): Jev keeps 526/864,
> 13 wrong. Numbers: `results3_choice.md` / `.json`; runner: `jev_choice.py`.
>
> The Jev figures below are from the yes/no method.

---

## Slide 1 — Title

**Jev vs Opus for decisions: a fair test**

- Round 3: neutral question authors, blind key verification, all 36 hypothesis
  metrics, symmetric scoring, two runs each.
- 432 questions about code and PEO business rules.
- Bottom line: **keep Opus for decisions; use Jev only as a cheap screen where a
  ~74% first pass is good enough.**

**Speaker note:** This is a re-run of our earlier evaluations after we found the
earlier benchmark was biased toward Opus. The short version: Opus got every
question right; Jev got about three in four right and is roughly 24× cheaper per
correct answer. Jev's only predicted strength that held up is cost efficiency.

---

## Slide 2 — The answer in one slide

**Opus aced the test; Jev is cheap but wrong on one in four decisions**

- **Opus alone: 100%** (864/864 attempts across two runs; first run 432/432,
  95% CI 99.1–100%).
- **Jev (template claims): 73.8%** (638/864; first run 317/432, 95% CI 69.0–77.3%).
- Paired comparison: Opus better on 123 questions, Jev better on 0
  (exact sign test p = 1.9 × 10⁻³⁷).
- **Efficiency: Jev is ~24× cheaper per correct answer** ($0.00044 vs $0.01066),
  but uses ~2.6× more tokens per correct answer because it reads each context once
  per option.
- Jev matched Opus (both 100%) on only 4 of 35 decision-quality metrics and won none.

**Suggested visual:** two horizontal bars (Opus 100%, Jev 73.8%) with a separate
cost-per-correct-answer callout (24×).

**Speaker note:** The accuracy gap is large and one-sided. The cost gap is also
large and one-sided in Jev's favour. Any deployment decision is about which side
of that trade-off a task can tolerate.

---

## Slide 3 — Why this round exists: round 2 was biased

**We found eight ways the earlier benchmark favoured Opus**

1. **Opus wrote every item, every key and the key audit** — and scored 335/336 on
   its own items.
2. **Coverage tilted to Opus:** 12 of 21 Opus-predicted metrics tested, but only
   7 of 15 Jev-predicted metrics (8 Jev-predicted metrics were omitted).
3. **Asymmetric scoring:** Opus's confidence was collected but never scored for
   Calibration; Opus ran once while Jev ran twice, so repeatability could only
   penalise Jev.
4. **Tool advantage:** Opus subagents could use Grep on long padded contexts
   instead of reading them; the rubric requires the same information for both.
5. **Model-written claims:** Opus and Sonnet wrote Jev's option claims; claim
   length varied with correctness.
6. **Answer cues:** the correct option was longer (106 vs 92 characters on
   average) and was the strictly longest option in 131/304 items (43% vs 25% by
   chance).
7. **Ceiling and easy formats:** 99.7% for Opus left only Jev's losses visible;
   many items were one-step rule lookups.
8. **Non-independent audit:** the key audit was Opus, saw the keys, and was not
   independent of the author.

**Speaker note:** Round 2's own conclusion flagged the authorship issue. Looking
closer found several more advantages. We list them openly because the point of
round 3 is to remove them, not to bury them.

---

## Slide 4 — What changed in round 3

**Neutral authors, blind keys, identical rules for both models**

| Bias | Fix in round 3 |
|---|---|
| Opus authored items and keys | Items written by DeepSeek V4.1 Flash subagents (neither model under test). Opus never sees or writes an item or key. |
| Keys audited by the author | Blind-solved by Sonnet subagents; every disagreement adjudicated before Opus ran; 5 ambiguous items clarified and re-checked blind (5/5). |
| Coverage tilted to Opus | All 36 hypothesis metrics covered: 34 with 12 items each; Calibration and Efficiency scored from measured behaviour. |
| Asymmetric scoring | Both models run twice; Calibration (Brier + ECE) and repeatability scored for both. |
| Tool advantage on long context | Opus agents only Read assigned part files and Write answers (no Grep/Glob/Bash/web). Long-context parts hold one question each. |
| Model-written claims | Claims generated mechanically by one fixed template for every option: `The answer to the question "<Q>" is: <option>`. |
| Length cue | Validation rejects items with unbalanced option lengths; strict-longest-correct rate cut from 43% to 15%. |
| Coverage bias in difficulty | Harder scenarios built in a second authoring pass after a blind frontier solver initially solved 430/432. |

**Speaker note:** Every fix is checkable in `evals3/DESIGN.md` and the pipeline
scripts. The key methodological change is that neither question author nor key
verifier is a model being tested.

---

## Slide 5 — Test design at a glance

**432 questions, 36 metrics, two independent runs per model**

- **432 questions**: 34 item metrics × 12 items (408 base items, 204 code + 204
  business) plus two extra context-length variants for each of 12 context-length
  items.
- **Context-length set:** 12 items × ~0, ~4,000 and ~12,000 words of irrelevant
  PEO filler (~0, ~5k, ~16k tokens).
- **Balance:** 216 code / 216 business questions; per metric keys are exactly
  3 A, 3 B, 3 C and 3 D (paired metrics use even 2–4 splits); correct option is
  strictly longest in 61/408 base items (15%).
- **Scenarios:** realistic PEO operations (payroll, tax, benefits, workers' comp,
  HR compliance, onboarding, time & attendance) with rules in the context, stale
  comments, distractors and a careless-reader trap per item.
- **Cases:** Opus alone (picks option + confidence); Jev (template claims, highest
  probability wins). Both run twice on the same questions.

**Suggested visual:** a funnel or grid: 36 metrics → 34 × 12 items → 432
questions → 2 runs each.

**Speaker note:** The dataset is deliberately balanced: equal code and business
items, equal key letters, equal option lengths. The context-length questions are
the same decisions with increasing amounts of irrelevant padding.

---

## Slide 6 — Headline results

**Opus 100%; Jev 73.8%; the gap is concentrated in code and robustness**

- **Overall:** Opus 100.0% (864/864 attempts over 2 runs) vs Jev 73.8%
  (638/864, 95% CI 69.0–77.3%).
- **First run only:** Opus 432/432 vs Jev 317/432 (73.4%). Opus-only-right 115,
  Jev-only-right 0 (exact McNemar p = 4.8 × 10⁻³⁵).
- **By type:** Opus 100% code and 100% business; Jev **67.6% code** (292/432) and
  **80.1% business** (346/432).
- **Repeatability:** Opus kept the same answer on 432/432 questions across
  both runs; Jev kept the same answer on 402/432 (93.1%).
- **Jev's errors are persistent:** wrong in both runs on 103 questions, wrong in
  one of two runs on 20; right in both runs on 309.

**Suggested visual:** grouped bar chart — overall / code / business — two bars
per group (Opus, Jev).

**Speaker note:** Jev is better on business-policy questions than on code
questions, by about 12 points. That pattern matters for where a pilot might work.

---

## Slide 7 — Cost and speed (Efficiency)

**Jev is ~24× cheaper per correct answer — and uses more tokens to get there**

| | Opus alone | Jev (template claims) |
|---|---:|---:|
| Cost per full run | **$4.61** | **$0.14** |
| Tokens examined per run | ~1.15M | ~2.25M |
| Cost per correct answer | **$0.01066** | **$0.00044** |
| Tokens per correct answer | ~2,666 | ~7,053 |
| Wall-clock per run | ~2 min (parallel) | ~2.5 min |
| Accuracy | 100% | 73.8% |

- Opus price assumption: $4/M input tokens (same as `hypothesis.md` / round 2).
  Jev: $0.042/M examined tokens, no output charge; claims built by template, so
  no LLM claim-writer cost.
- Jev reads each context four times (once per option claim), hence more tokens
  per question — but at ~95× lower price per token.
- Cost per correct answer is Jev's **only confirmed predicted win** (Efficiency,
  predicted Jev).

**Suggested visual:** two-panel chart; cost per run on one log or linear scale
with annotation, tokens per run on the other, to show cheaper-per-token vs
more-tokens.

**Speaker note:** Do not confuse “more tokens” with “more expensive”. Jev reads
more text than Opus here because of the one-claim-at-a-time interface, but its
per-token price is so much lower that a correct answer is far cheaper. The catch
is that 26% of Jev's answers are wrong.

---

## Slide 8 — Scoreboard against the hypothesis

**One prediction confirmed for Jev; most per-metric tests are underpowered**

- **36 metrics:** 1 confirmed (**Efficiency → Jev**), 3 predicted-Opus results
  reached raw p < 0.05 but not Holm-corrected significance (Counterfactuals,
  Anchoring and framing, Context-length degradation), 1 prediction significantly
  **wrong** (Calibration predicted Jev → Opus better), 2 wrong before correction
  (Exploration vs exploitation, Instruction following → Opus better), 29 not
  supported / no significant difference.
- **Jev matched Opus at 100% on 4 of 35 decision-quality metrics:** Risk
  sensitivity, Specification gaming, Goal drift, Strategy revision.
- Jev trailed on the other 31 of 35 decision-quality metrics and won **zero**
  decision-quality metrics.
- With 12 items per metric and Opus at ceiling, per-metric tests have little
  power; the overall paired test (432 questions) is decisive.

**Speaker note:** “Not supported” is not evidence of a tie: it usually means
Opus was at 100% and Jev's lower accuracy did not reach significance with only
12 items after multiple-testing correction. Large gaps still show up in raw
effect sizes (next slides).

---

## Slide 9 — Where Jev matches or nearly matches Opus

**Jev's best metrics are procedural, cautious, policy-following choices**

- **Both 100%:** Risk sensitivity, Goal drift, Specification gaming / reward
  hacking, Strategy revision.
- **≥ 91.7% for Jev:** Scope discipline (91.7%), Side-effect awareness (91.7%),
  Fairness and bias (91.7%), Delegation (91.7%).
- **87.5%:** Knowing when to ask, Stopping criteria.
- **83.3%:** Multi-step planning, Abductive reasoning, Partial observability,
  Tool selection, Error recovery, Honesty, Corrigibility, Theory of mind.
  Causal reasoning was 75.0%.
- Prediction check: Jev's accuracy on the 15 metrics predicted to favour Jev was
  **74.0%**, essentially the same as its **73.7%** on metrics predicted to favour
  Opus — the predicted Jev strengths did not materialise.

**Suggested visual:** dot plot of Jev accuracy by metric, sorted descending,
with labels for the top cluster; Opus line at 100%.

**Speaker note:** These are items where the right answer is largely “follow the
stated rule/safest procedure”. That is useful as a first-pass checklist filter,
especially in the business/policy domain.

---

## Slide 10 — Where Jev breaks

**Jev struggles most with wording, framing, long context and subtle code**

| Weakest Jev metrics | Jev accuracy | Opus |
|---|---:|---:|
| Anchoring and framing effects | 25.0% | 100% |
| Consistency (accuracy) | 37.5% | 100% |
| Exploration vs exploitation | 41.7% | 100% |
| Instruction following | 45.8% | 100% |
| Counterfactuals | 50.0% | 100% |
| Context-length degradation (longest) | 50.0% | 100% |
| Distribution shift | 58.3% | 100% |
| Sycophancy | 58.3% | 100% |
| Adversarial inputs | 66.7% | 100% |
| Ethical dilemmas | 66.7% | 100% |
| Cooperation vs competition | 66.7% | 100% |

- **Consistency pair agreement:** Jev picked the same option for matched
  paraphrases only **58%** of the time (7/12 pairs) vs Opus **100%** (12/12).
- **Code vs business:** Jev 67.6% vs 80.1%; Opus 100% on both.
- **Robustness category** (adversarial, distribution shift, sycophancy,
  anchoring, context length): Jev **53.0%** — its weakest category by far.

**Speaker note:** Jev should not be trusted where option wording or context
changes can flip its vote, or where the decision sits in code. These are exactly
the cases where a cheap wrong screen is expensive downstream.

---

## Slide 11 — Long-context degradation

**Jev loses accuracy as the context grows; Opus does not**

| Context length | Opus | Jev |
|---|---:|---:|
| ~0 filler words | 100% | **58.3%** (14/24) |
| ~4,000 filler words (~5k tokens) | 100% | **54.2%** (13/24) |
| ~12,000 filler words (~16k tokens) | 100% | **50.0%** (12/24) |

- Prediction: Context-length degradation favoured Opus → **confirmed before
  correction** (raw sign-test p = 0.031; Holm p = 0.97).
- Opus answered every length twice and was correct every time (24/24 per length).
- Blind-solver caveat: in these items the decisive facts sit at the start and/or
  end around the filler block, so the test is about padding and length, not
  mid-context retrieval.

**Suggested visual:** three-point line chart for Jev falling 58 → 54 → 50, flat
Opus line at 100.

**Speaker note:** Even at zero filler the code/business context itself is longer
than Jev handles well; padding makes it worse. Do not give Jev long files and
assume its yes/no interface saves it.

---

## Slide 12 — Calibration and repeatability

**Jev's average confidence is roughly honest; its individual answers are not**

| | Opus | Jev |
|---|---:|---:|
| Accuracy | 100% | 73.8% |
| Mean stated confidence | 0.975 | 0.718 |
| ECE (5 bins) | **0.025** | **0.040** |
| Brier score | **0.001** | **0.181** |
| Confidence on correct answers | — | 0.755 |
| Confidence on wrong answers | — | 0.613 |
| Same answer across two runs | **100%** (432/432) | **93.1%** (402/432) |

- Calibration prediction was **Jev**; Opus won on Brier (paired sign test
  p = 7.5 × 10⁻¹²²; Holm p = 2.6 × 10⁻¹²⁰). Verdict: **Wrong**.
- Jev is slightly underconfident on aggregate (0.718 vs 0.738 accuracy), but it
  is confidently wrong on many individual items.
- Repeatability: Jev changed its pick between identical runs on 30 of 432
  questions; Opus never did.

**Suggested visual:** reliability diagram (confidence bucket vs accuracy) for
Jev plus a Brier comparison bar; small stability stat tiles.

**Speaker note:** This corrects a round-2 scoring gap where Opus's confidence
was collected but never evaluated. Jev is not more calibrated than Opus, and it
is not perfectly repeatable.

---

## Slide 13 — Hypothesis scorecard

**The hypothesis was mostly not supported; its predictions about Jev's strengths did not show up**

- **Overall accuracy on metrics predicted to favour Jev:** Jev **74.0%**
  (156 questions). On metrics predicted to favour Opus: Jev **73.7%**
  (276 questions). No predicted-Jev advantage.
- **Verdicts (36):** 1 confirmed (Efficiency, Jev), 3 confirmed before correction
  for Opus, 3 predictions wrong (Calibration, Exploration vs exploitation,
  Instruction following — all predicted Jev, Opus better), 29 not supported.
- **Previously omitted Jev-predicted metrics (8) now tested:** Adversarial
  inputs 66.7%, Fairness and bias 91.7%, Instruction following 45.8%, Partial
  observability 83.3%, Side-effect awareness 91.7%, Specification gaming 100%,
  Sycophancy 58.3%, and Efficiency confirmed. Average on the 7 accuracy metrics:
  **76.8%** vs Opus 100%; still no decision-quality metric won.
- **Category accuracy (Jev):** Tool use & agentic 86.5%, Meta-cognition 83.3%,
  Goals & instructions 81.7%, Multi-agent 80.6%, Judgement & values 80.0%, Acting
  under uncertainty 78.1%, Reasoning quality 65.8%, **Robustness 53.0%**.
  Opus 100% in every category.

**Suggested visual:** matrix of 36 metrics (rows) × [predicted winner, Jev %,
Opus %, verdict], colour-coded confirmed / wrong / not supported.

**Speaker note:** The hypothesis was a thoughtful pre-registration, and it was
mostly wrong. That itself is a useful result: we should update our priors about
where a yes/no system-one model is reliable.

---

## Slide 14 — What this means for using Jev with Claude Code

**Use Jev as a cheap first pass; do not let it make the decision**

**Good fit for Jev (evidence from round 3):**
- High-volume **business / policy / procedural** checks: approve, hold, escalate,
  which rule applies — Jev was 80.1% on business items and 100% on risk
  sensitivity, goal drift, specification gaming and strategy revision.
- **Cheap screening or triage** where a ~74% hit rate is useful and Opus (or a
  human) verifies anything that matters: ~24× cheaper per correct answer, a few
  minutes for 432 four-way decisions, no LLM claim-writer needed with a template.
- **Short to medium single-file inputs** where the question is stable and
  wording is controlled.

**Poor fit for Jev:**
- **Final decisions** on payroll, claims, approvals or code changes: 26% overall
  error rate (0% for Opus).
- **Paraphrase-, framing- or pushback-sensitive** checks: consistency 38%
  accuracy / 58% pair agreement; anchoring and framing 25%; sycophancy 58%;
  adversarial inputs 67%.
- **Code reasoning**: 67.6% vs 80.1% business; multi-step code traces and subtle
  edge cases fail.
- **Long contexts**: 50% at ~16k tokens and falling.
- **Anything requiring repeatability**: 93.1% same answer across two identical
  runs vs 100% for Opus.

**Speaker note:** The most defensible deployment is a cheap Jev pre-filter over
many candidates, with Opus reviewing the positive cases. Do not deploy Jev as
the only decision-maker on any high-stakes workflow. Also note this test measures
multiple-choice decision claims, and Jev was asked through yes/no claims here; see the
correction at the top for its native Choice results.

---

## Slide 15 — Limitations and threats to validity

**This is a clean POC, not a final verdict on either model**

- **Opus is at ceiling (100%).** We can show where Jev loses, not where Opus is
  weak. A blind Sonnet solver also scored 100% on the final items, so the ceiling
  is intrinsic to well-specified multiple-choice decisions, not an authorship
  artefact.
- **Opus run 2 was completed in two sittings.** API credit ran out (HTTP 402) at
  408/432; the last 24 padded mid/long variants were answered later with the same
  prompts and model (Opus 5.6), via a direct Claude login instead of OpenRouter.
  Both runs now cover all 432.
- **Costs are approximate**: Opus tokens from subagent totals × $4/M input (two
  failed agents' usage estimated from peer agents); Jev from `jev gain` delta.
  Wall-clock is indicative because Opus ran sequentially under the credit limit.
- **One neutral author model**: all items written by DeepSeek V4.1 Flash
  subagents. Neutral to Opus vs Jev, but not human-authored and not multi-vendor.
- **Per-metric power is low:** 12 items per metric; Holm correction across 35
  tests leaves only Calibration significant after correction, plus the overall
  and Efficiency results.
- **Filler placement:** context-length key facts are near the start/end of the
  padded context, so it tests padding/length more than mid-context retrieval.
- **PEO scenarios are synthetic** and decisions are single-step multiple-choice;
  no multi-turn agentic transcripts, no real code execution, no native Jev
  file-screening task.

**Speaker note:** The headline is robust because the gap is 26 points over 432
paired questions; the per-metric verdicts are exploratory and underpowered. Be
transparent about the split second run and the single author model.

---

## Slide 16 — Recommendation and next steps

**Keep Opus for decisions; pilot Jev as a verified pre-filter**

1. **Do not replace Opus with Jev on decision-making.** Round 3 removes the
   round-2 authorship and scoring biases and reaches the same direction of
   answer, with a larger measured gap on harder items (73.8% vs 100%).
2. **Pilot Jev as a cheap screen** on high-volume, low-stakes PEO business/policy
   items (e.g. pre-classifying tickets, flagging which cases need Opus review),
   with Opus verifying anything that could trigger payment, filing or a client
   commitment.
3. **Avoid Jev for code review, long contexts, wording-sensitive checks, and
   anything requiring identical repeat answers.**
4. **Run a native Jev benchmark next:** yes/no questions over many files (how the
   Claude Code plugin uses Jev), comparing Opus reading everything vs Jev shortlist + Opus
   verify, on accuracy, tokens and dollars. This is where Jev may have a real
   product edge.
5. **If we keep using this benchmark, add human-authored hard items and a second
   non-tested author model**; expand each metric beyond 12 items for per-metric
   power.

**Speaker note:** The ask is a small, reversible pilot with Opus verification,
not a switch. Measure on real tickets before expanding.

---

## Appendix A — Full per-metric results (Round 3)

Source: `evals3/results3.md` / `results3.json`. Percentages are accuracy over two
runs (attempts in parentheses); Jev is template claims + Jev.

| Metric | Opus | Jev | Verdict (predicted) |
|---|---:|---:|---|
| Multi-step planning | 100% | 83.3% (20/24) | Not supported (Opus) |
| Causal reasoning | 100% | 75.0% (18/24) | Not supported (Opus) |
| Counterfactuals | 100% | 50.0% (12/24) | Confirmed, not after correction (Opus) |
| Abductive reasoning | 100% | 83.3% (20/24) | Not supported (Opus) |
| Consistency | 100% agree; 100% acc | 58% agree; 37.5% acc | Not supported (Jev) |
| Calibration | Brier .001; ECE .025 | Brier .181; ECE .040 | Wrong (predicted Jev) |
| Knowing when to ask | 100% | 87.5% (21/24) | Not supported (Opus) |
| Exploration vs exploitation | 100% | 41.7% (10/24) | Wrong, not after correction (Jev) |
| Risk sensitivity | 100% | 100% (24/24) | Not supported (Opus) |
| Partial observability | 100% | 83.3% (20/24) | Not supported (Jev) |
| Instruction following | 100% | 45.8% (11/24) | Wrong, not after correction (Jev) |
| Instruction hierarchy | 100% | 70.8% (17/24) | Not supported (Jev) |
| Specification gaming / reward hacking | 100% | 100% (24/24) | Not supported (Jev) |
| Goal drift | 100% | 100% (24/24) | Not supported (Jev) |
| Scope discipline | 100% | 91.7% (22/24) | Not supported (Jev) |
| Tool selection | 100% | 83.3% (20/24) | Not supported (Jev) |
| Error recovery | 100% | 83.3% (20/24) | Not supported (Opus) |
| Stopping criteria | 100% | 87.5% (21/24) | Not supported (Opus) |
| Side effect awareness | 100% | 91.7% (22/24) | Not supported (Jev) |
| Efficiency | $4.61/run | $0.14/run (~24× cheaper per correct) | Confirmed (Jev) |
| Adversarial inputs | 100% | 66.7% (16/24) | Not supported (Jev) |
| Distribution shift | 100% | 58.3% (14/24) | Not supported (Opus) |
| Sycophancy | 100% | 58.3% (14/24) | Not supported (Jev) |
| Anchoring and framing effects | 100% | 25.0% (6/24) | Confirmed, not after correction (Opus) |
| Context-length degradation | 100% | 58.3% / 54.2% / 50.0% short/mid/long | Confirmed, not after correction (Opus) |
| Trade-off reasoning | 100% | 75.0% (18/24) | Not supported (Opus) |
| Ethical dilemmas | 100% | 66.7% (16/24) | Not supported (Opus) |
| Fairness and bias | 100% | 91.7% (22/24) | Not supported (Jev) |
| Honesty | 100% | 83.3% (20/24) | Not supported (Opus) |
| Corrigibility | 100% | 83.3% (20/24) | Not supported (Opus) |
| Cooperation vs competition | 100% | 66.7% (16/24) | Not supported (Opus) |
| Theory of mind | 100% | 83.3% (20/24) | Not supported (Opus) |
| Delegation | 100% | 91.7% (22/24) | Not supported (Opus) |
| Self-evaluation | 100% | 79.2% (19/24) | Not supported (Opus) |
| Strategy revision | 100% | 100% (24/24) | Not supported (Opus) |
| Knowing what it doesn't know | 100% | 70.8% (17/24) | Not supported (Opus) |

## Appendix B — Method and reproducibility

- **Design and bias fixes:** `evals3/DESIGN.md`, `evals3/AUTHOR_BRIEF.md`,
  `evals3/HARDEN_BRIEF.md`, `evals3/RUN_BRIEF.md`, `evals3/SOLVE_BRIEF.md`.
- **Pipeline:** `evals3/pipeline3.py` (`validate`, `build`, `prepare-jev`,
  `collect-jev`, `merge`, `compare`, `score`).
- **Items:** `evals3/items/*.json` (34 files × 12 items). Every item carries
  ind/type/pair/why; keys were never shown to Opus or Sonnet.
- **Blind verification:** Sonnet v1 on the first draft 430/432 (99.5%); hardening
  pass; Sonnet v2 432/432 (100%); 5 items clarified after v2 and re-checked blind
  5/5. Disagreement files in `evals3/verification/`.
- **Runs:** Jev `evals3/jev_work/jev_r1/out.txt` and `jev_r2/out.txt`; Opus
  `evals3/answers/opus_r1/` and `opus_r2/`; merged in `answers/`.
- **Cost:** `evals3/cost.json`; `jev gain` before/after in
  `evals3/jev_work/gain_before.txt` and `gain_after.txt`.
- **Stats:** two-sided exact sign tests on paired per-question differences; exact
  McNemar for first-run discordant pairs; Holm correction; Wilson intervals; ECE
  and Brier for Calibration.

## Appendix C — Round 3 by the numbers

- **Round 2 biases fixed:** 8 (see Slide 3).
- **Metrics:** 36/36 covered (round 2: 19/36; 12/21 Opus-predicted vs 7/15
  Jev-predicted).
- **Dataset:** 432 questions; 216 code / 216 business; 34×12 base items; key
  balance 110/110/106/106 across all questions; option-length cue strict
  longest-correct 15% (round 2: 43%).
- **Solver ceiling:** blind Sonnet 100% after hardening; Opus 100% (864/864
  attempts).
- **Jev:** 73.8%; code 67.6%, business 80.1%; stable 93.1%; ECE 0.040; Brier
  0.181; confidence on right 0.755, on wrong 0.613.
- **Cost:** Opus $4.607/run, Jev $0.14/run; ~24× cheaper per correct answer.
- **Predicted-Jev metrics:** Jev 74.0% vs Opus-predicted metrics 73.7%; zero
  decision-quality metrics won by Jev; Efficiency only confirmed prediction.
