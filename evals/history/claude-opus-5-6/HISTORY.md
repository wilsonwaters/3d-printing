# A/B history: claude-opus-5-6

Generated from `runs.jsonl` by `python evals/bench/history.py render`; don't edit by hand. Numbers compare only within this model, and only at the same effort. The skill column is `ref` sha · content hash (same hash = same skill text).

Costs ($) are US dollars at Anthropic's list API prices (https://platform.claude.com/docs/en/about-claude/pricing), as Claude Code reports them in `total_cost_usd`, sub-agents included. Runs killed at their time limit report no cost, so theirs is estimated from their tokens (marked est.). A Claude subscription isn't billed this way: the runs draw on its usage limits instead.

## Skill A/B comparisons

None yet: run `run.py` with two arms on this model.

## Per case over time

Newest first. Median $, context and calls are per run; pass is passes/trials.

### asks-printer

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` a366f97 · e5a041067b | xhigh | 1/1 | 1.00 | $0.14 | 54,334 | 2 | 4 | 0% | 22,591 |  |

### cable-clip-3mf

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` a366f97 · e5a041067b | xhigh | 1/1 | 1.00 | $1.72 | 1,068,777 | 17 | 429 | 15% | 22,591 |  |

### caster-plug

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` a366f97 · e5a041067b | xhigh | 1/1 | 1.00 | $4.13 | 1,577,779 | 21 | 910 | 10% | 22,591 |  |

### pi4-case

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` a366f97 · e5a041067b | xhigh | 1/1 | 1.00 | $5.56 | 3,229,072 | 34 | 1,181 | 17% | 22,591 |  |

### pot-stand

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` a366f97 · e5a041067b | xhigh | 1/1 | 1.00 | $1.82 | 953,007 | 16 | 464 | 12% | 22,591 |  |

### pot-stand-edit

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` a366f97 · e5a041067b | xhigh | 1/1 | 1.00 | $1.15 | 581,933 | 9 | 188 | 0% | 22,591 |  |

### review-recall

| Date | Suite | Arm | Skill | Effort | Pass | Score | Median $ | Median context | Calls | Wall s | Sub-agent share | Static tokens | Failing checks |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2026-12-23 | opus56-vs-55 | opus56 | `WORKTREE` a366f97 · e5a041067b | xhigh | 1/1 | 0.75 | $0.94 | 494,378 | 11 | 196 | 14% | 22,591 | coincident x1, elephant_foot x1 |
