# B5_25_2 requires exactly 14 assignments with positive integer weights

**Computational result, 11 December 2026.** [A 14-term construction](data/witness.json) reproduces the table exactly. Two exhaustive searches excluded 13 terms. Any shorter decomposition could be expanded to 13 terms by splitting positive integer weights, because the total weight is 10,000. Thus the integer minimum is **14**.

| Exhaustive search | Cases with multiplicity | Parts finished | Solutions with 13 terms | Undecided leaves |
|---|---:|---:|---:|---:|
| First two selected columns | 2,506,844 | 256/256 | 0 | 0 |
| First two selected rows | 2,719,452 | 128/128 | 0 | 0 |

Each search separately covers the entire problem. See the [proof and algorithm](METHOD.md), [experiment log](PROGRESS.md) and [handoff](HANDOFF.md). This is a computer-assisted argument with source and replay instructions. It has not been peer-reviewed or formally verified in a proof assistant. The conclusion depends on the integer-weight rule.

[The challenge](https://solveopenproblems.com/p/birkhoff-dense-5-2) asks for an exact decomposition of a 5 × 5 integer matrix as a sum of as few weighted permutation matrices as possible. Each positive integer weight buys one assignment of the five rows to distinct columns. Every row and column must sum to 10,000.

[András Czégel, Table 8](https://arxiv.org/html/2610.25837v2#A4.T8) reports a lower bound of 13 and a construction using 14. The exhaustive lower bound closes that one-term gap for this instance.

Run `python3 solver/check.py data/baseline.json` to verify the 14-term benchmark. See [HANDOFF.md](HANDOFF.md) for the current research state.

## Attribution

The [QOBLIB data](https://github.com/ZIB-AOPT/QOBLIB/blob/55384509a610f040bea517a6c16079ce5c4edf0d/03-birkhoff/instances/qbench_05_dense.json) are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Solve Open Problems reshaped matrix 2 and converted [Czégel's decomposition](https://github.com/tg90000/rcs-birkhoff/blob/a9f1864f0104c26f2fd8434a44de79e4e6644602/results/final/B5_25_2/B5_25_2_solution.json) to zero-based pairs of weights and permutations. See data/instance.json and data/LICENSE.txt for sources and license.

## Reproduction

Use a Linux environment with GCC and C++20 support, Bash, GNU xargs and Python 3.10 or later. The research runs used GCC 14.2 and Python 3.12. No Python packages or commercial optimizers are needed.

| Command | What it checks |
|---|---|
| `python3 solver/check.py data/witness.json` | Reconstruct all 25 entries from our 14 assignments |
| `./witness.sh` | Regenerate that witness from the input matrix by beam search |
| `./reproduce.sh --quick` | Run both witness checks, the independent graph counts and the planted tests |
| `JOBS=2 ./reproduce.sh` | Repeat the quick checks and **recompute both searches** in a new directory |
| `python3 solver/report.py` | Check the primary run's saved logs for gaps and undecided cases |
| `python3 solver/audit_report.py` | Check the audit's saved logs |

The [coverage argument and arithmetic bounds](METHOD.md) explain why the finite search covers the problem. Each full replay uses a fresh `build/replay.*` directory and prints its location. In that directory, use `./resume.sh` or `./audit.sh` to resume an interrupted computation. The top-level scripts with those names reuse committed checkpoints.
