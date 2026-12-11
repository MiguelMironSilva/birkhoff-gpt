# B5_25_5 experiment log

11 December 2026. [Site challenge](https://solveopenproblems.com/p/birkhoff-dense-5-5) · [Instance and source credits](data/instance.json) · [Witness](data/witness.json)

Czégel's Table 8 gives 13–14 at integer precision and Schicker's earlier mixed-integer run gives 12–14. The 25 entries in this directory match QOBLIB dense 5 × 5 case 5 at commit 55384509a610f040bea517a6c16079ce5c4edf0d.

## Construction

Scoring beam candidates by residual entry lengths did not produce a 14-term answer at the tested widths through 50,000. Switching to greedy completion length, following Czégel section 3.4, produced 14 at width 500 with seed 0. The search read only the matrix. It shares zero weighted assignments with the supplied baseline. Both the independent Python checker and the local site verifier returned 14.

## Lower bound

We are testing 13 terms separately with column and row projections. All cells are positive. The configured orders are in [plan.json](plan.json). The saved parts are in [checkpoints](checkpoints). Only a complete sweep without an unresolved branch supports exclusion.

## Column sweep

The column order is 2, 0, 4, 1, 3. The two selected columns have no equal proper subset sums. There are 1,096, 6,028, 15,304, 23,658 and 24,708 eligible supports of sizes 9 through 13 respectively. This gives 70,794 supports and 3,187,348 multigraphs. All 128 parts finished with zero solutions and no unresolved leaf. There were 2,856,930,051 last-parameter equations and 296,616,431 fixed-weight checks, counting repetitions. The independently computed part sizes agree with all [saved counts](checkpoints/search/counts.tsv).
