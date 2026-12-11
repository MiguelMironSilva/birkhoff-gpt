# B5_25_5 experiment log

11 December 2026. [Site challenge](https://solveopenproblems.com/p/birkhoff-dense-5-5) · [Instance and source credits](data/instance.json) · [Witness](data/witness.json)

Czégel's Table 8 gives 13–14 at integer precision and Schicker's earlier mixed-integer run gives 12–14. The 25 entries in this directory match QOBLIB dense 5 × 5 case 5 at commit 55384509a610f040bea517a6c16079ce5c4edf0d.

## Construction

Scoring beam candidates by residual entry lengths did not produce a 14-term answer at the tested widths through 50,000. Switching to greedy completion length, following Czégel section 3.4, produced 14 at width 500 with seed 0. The search read only the matrix. It shares zero weighted assignments with the supplied baseline. Both the independent Python checker and the local site verifier returned 14.

## Lower bound

We tested 13 terms separately with column and row projections. All cells are positive. The configured orders are in [plan.json](plan.json). The saved parts are in [checkpoints](checkpoints). Only a complete sweep without an unresolved branch supports exclusion.

## Column sweep

The column order is 2, 0, 4, 1, 3. The two selected columns have no equal proper subset sums. There are 1,096, 6,028, 15,304, 23,658 and 24,708 eligible supports of sizes 9 through 13 respectively. This gives 70,794 supports and 3,187,348 multigraphs. All 128 parts finished with zero solutions and no unresolved leaf. There were 2,856,930,051 last-parameter equations and 296,616,431 fixed-weight checks, counting repetitions. The independently computed part sizes agree with all [saved counts](checkpoints/search/counts.tsv).

## Row audit

The row order is 4, 2, 3, 0, 1. No proper nonempty subset sums agree across the first two selected rows. Eligible support counts at sizes 9 through 13 are 1,104, 6,072, 15,396, 23,742 and 24,714 respectively. The 71,028 distinct supports expand to 3,208,074 multigraphs. All 128 parts finished, with 2,894,887,316 last-parameter equations and 343,875,989 fixed-weight checks. No potential solution, underdetermined leaf, arithmetic overflow or process error stopped the audit. Python verified every [part count](checkpoints/audit/counts.tsv).

## Reproduction and site verdict

The searches ran on Linux x86-64 with GCC 14.2, Python 3.12.14 and two CPU cores. The numerical engines are unchanged since commit 325b461. The later report checker validates individual part sizes as well as totals. The complete controls passed on a fresh clone, including planted witnesses, recovery from an interrupted run and rejection of duplicate or stale checkpoints.

Solve Open Problems accepted submission `2f172774-c88b-4ab3-8a18-afd55a1df482` as a 14-term match for the best score on 11 December 2026. The match earns zero points. The site checks the upper bound only. See the [proof](PROOF.md) for the separate lower bound.
