# B5_25_5 experiment log

11 December 2026. [Site challenge](https://solveopenproblems.com/p/birkhoff-dense-5-5) · [Instance and source credits](data/instance.json) · [Witness](data/witness.json)

Czégel's Table 8 gives 13–14 at integer precision and Schicker's earlier mixed-integer run gives 12–14. The 25 entries in this directory match QOBLIB dense 5 × 5 case 5 at commit 55384509a610f040bea517a6c16079ce5c4edf0d.

## Construction

Scoring beam candidates by residual entry lengths did not produce a 14-term answer at the tested widths through 50,000. Switching to greedy completion length, following Czégel section 3.4, produced 14 at width 500 with seed 0. The search read only the matrix. It shares zero weighted assignments with the supplied baseline. Both the independent Python checker and the local site verifier returned 14.

## Lower bound

We are testing 13 terms separately with column and row projections. All cells are positive. The configured orders are in [plan.json](plan.json). The saved parts are in [checkpoints](checkpoints). Only a complete sweep without an unresolved branch supports exclusion.
