# A/B history: claude-opus-5-6

Generated from `runs.jsonl` by `python evals/bench/history.py render`; don't edit by hand. Numbers compare only within this model, and only at the same effort. The skill column is `ref` sha · content hash (same hash = same skill text).

Costs ($) are US dollars at Anthropic's list API prices (https://platform.claude.com/docs/en/about-claude/pricing), as Claude Code reports them in `total_cost_usd`, sub-agents included. Runs killed at their time limit report no cost, so theirs is estimated from their tokens (marked est.). A Claude subscription isn't billed this way: the runs draw on its usage limits instead.

## Skill A/B comparisons

| Date | Suite | Change | Effort | Base → Cand | Cases × trials | Pass rate | Check score Δ | Cost ratio [95% CI] | Context ratio [95% CI] | Judge cand/base/tie |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | opus56-vs-55 | Opus 5.5 vs Opus 5.6 vs Opus 5.6 without the skill | xhigh | `WORKTREE` 75f1193 · e5a041067b → `none`  | 7 × 1 | 1.00 → 0.86 | -0.16 [-0.16, -0.16] worse | x0.90 [0.90-0.90] lower | x0.90 [0.90-0.90] lower | - |

## Per case over time

Newest first. Median $, context and calls are per run; pass is passes/trials.

### asks-printer

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-medium | opus56 | `WORKTREE` b4468f0 · e5a041067b | medium | 1/1 | 1.00 | $0.13 | 54,332 | 2 | 5 | 0% | 22,591 |  |
| 2026-12-23 | opus56-vs-55 | vanilla56 | `none`  | xhigh | 0/1 | 0.33 | $1.09 | 494,452 | 10 | 285 | 0% | - | asks_printer x1, is_a_question x1, skill_invoked x1 |
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` 75f1193 · e5a041067b | xhigh | 1/1 | 1.00 | $0.14 | 54,334 | 2 | 4 | 0% | 22,591 |  |

### cable-clip-3mf

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-medium | opus56 | `WORKTREE` b4468f0 · e5a041067b | medium | 1/1 | 1.00 | $0.94 | 649,909 | 14 | 216 | 21% | 22,591 |  |
| 2026-12-23 | opus56-vs-55 | vanilla56 | `none`  | xhigh | 1/1 | 0.90 | $2.39 | 2,007,346 | 24 | 494 | 0% | - | file_structure x1, skill_invoked x1 |
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` 75f1193 · e5a041067b | xhigh | 1/1 | 1.00 | $1.72 | 1,068,777 | 17 | 429 | 15% | 22,591 |  |

### caster-plug

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-medium | opus56 | `WORKTREE` b4468f0 · e5a041067b | medium | 1/1 | 1.00 | $1.26 | 523,309 | 11 | 380 | 20% | 22,591 |  |
| 2026-12-23 | opus56-vs-55 | vanilla56 | `none`  | xhigh | 1/1 | 0.91 | $1.48 | 575,971 | 9 | 469 | 0% | - | file_structure x1, skill_invoked x1, spawned_review x1 |
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` 75f1193 · e5a041067b | xhigh | 1/1 | 1.00 | $4.13 | 1,577,779 | 21 | 910 | 10% | 22,591 |  |

### pi4-case

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-medium | opus56 | `WORKTREE` b4468f0 · e5a041067b | medium | 1/1 | 1.00 | $3.07 | 1,164,000 | 19 | 659 | 22% | 22,591 |  |
| 2026-12-23 | opus56-vs-55 | vanilla56 | `none`  | xhigh | 1/1 | 0.92 | $2.33 | 1,225,644 | 17 | 639 | 0% | - | file_structure x1, skill_invoked x1 |
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` 75f1193 · e5a041067b | xhigh | 1/1 | 1.00 | $5.56 | 3,229,072 | 34 | 1,181 | 17% | 22,591 |  |

### pot-stand

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-medium | opus56 | `WORKTREE` b4468f0 · e5a041067b | medium | 1/1 | 1.00 | $0.85 | 400,522 | 10 | 185 | 25% | 22,591 |  |
| 2026-12-23 | opus56-vs-55 | vanilla56 | `none`  | xhigh | 1/1 | 0.92 | $0.89 | 365,993 | 8 | 259 | 0% | - | file_structure x1, skill_invoked x1, spawned_review x1 |
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` 75f1193 · e5a041067b | xhigh | 1/1 | 1.00 | $1.82 | 953,007 | 16 | 464 | 12% | 22,591 |  |

### pot-stand-edit

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-medium | opus56 | `WORKTREE` b4468f0 · e5a041067b | medium | 1/1 | 1.00 | $0.64 | 405,768 | 8 | 82 | 0% | 22,591 | ran_openscad x1 |
| 2026-12-23 | opus56-vs-55 | vanilla56 | `none`  | xhigh | 1/1 | 1.00 | $0.68 | 307,047 | 7 | 161 | 0% | - | skill_invoked x1 |
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` 75f1193 · e5a041067b | xhigh | 1/1 | 1.00 | $1.15 | 581,933 | 9 | 188 | 0% | 22,591 |  |

### review-recall

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-medium | opus56 | `WORKTREE` b4468f0 · e5a041067b | medium | 1/1 | 0.75 | $0.58 | 288,850 | 8 | 115 | 23% | 22,591 | coincident x1, elephant_foot x1 |
| 2026-12-23 | opus56-vs-55 | vanilla56 | `none`  | xhigh | 1/1 | 0.62 | $0.92 | 488,526 | 11 | 781 | 0% | - | coincident x1, elephant_foot x1, skill_invoked x1, spawned_review x1, teardrop x1 |
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` 75f1193 · e5a041067b | xhigh | 1/1 | 0.75 | $0.94 | 494,378 | 11 | 196 | 14% | 22,591 | coincident x1, elephant_foot x1 |
