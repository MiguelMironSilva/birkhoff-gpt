# B5_25_6 experiment log

12 December 2026 · [Challenge](https://solveopenproblems.com/p/birkhoff-dense-5-6) · [Input](data/instance.json) · [Search plan](plan.json)

Both [Czégel, Table 8](https://arxiv.org/html/2610.25837v2#A4.T8) and [Schicker, QOBLIB](https://github.com/ZIB-AOPT/QOBLIB/tree/55384509a610f040bea517a6c16079ce5c4edf0d/03-birkhoff/submissions/20260111_MIP_Schicker/B5_25_6) reported lower and upper bounds of 12 and 14. All 25 matrix entries match dense case 6 at that QOBLIB revision. We chose the two lines in each orientation with the smallest counts of admissible projected multigraphs, and used timing samples to choose the third line.

## Construction

A width of 500 and seeds 0–8 did not produce 14 terms. Width 1,500 with seed 0 produced [a 14-term witness](data/witness.json) from the matrix alone. It shares no weighted assignment with the supplied baseline. The Python checker and local challenge verifier validated the construction. Running the command again produced the same bytes.

## Exclusion of twelve terms

We ran both projections with `--terms 12`. Each standalone sweep finished its 128 parts, with zero solutions and zero unresolved leaves. The independent Python counter matched all part sizes.

| Projection | Distinct supports | With multiplicities | Final equations tested | Fixed-weight checks |
|---|---:|---:|---:|---:|
| [Columns](checkpoints-12/search/counts.tsv) | 45,241 | 691,517 | 106,112,831 | 32,378 |
| [Rows](checkpoints-12/audit/counts.tsv) | 47,306 | 724,594 | 116,037,944 | 32,339 |

The two sweeps test the same mathematical question. Equation and check counts include repeated calls. The 13-term test uses the same matrix and orders in a separate checkpoint directory.
