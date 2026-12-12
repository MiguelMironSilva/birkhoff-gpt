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

## Controls

Both engines passed the positive controls, including all six end-to-end examples for term counts 10–13. The [projection tests](../../tests/projections.py) also planted solutions using the exact line orders for this case. The 12-term example had rank 11 after three lines. The two 13-term examples reached ranks 10 and 13. Both programs detected all three solutions. The interruption, duplicate part and stale manifest tests passed.

The computations used two workers under Linux x86-64, GCC 14.2 and Python 3.12. The C++ programs are unchanged from v1.1.0. The Python driver now accepts a term count override to keep the two sets of logs separate.

## Thirteen terms, column search

The [column run](checkpoints/search/counts.tsv) finished all 128 parts with no solutions or unresolved systems. With columns in order 3, 0, 4, 1, 2, the support counts for sizes 9–13 were 1,076, 5,918, 15,024, 23,223 and 24,254. These 69,495 supports gave 3,129,094 multigraphs. The program tested 2,589,498,164 final equations and ran 302,609,358 fixed-weight checks. The independent count matched all 128 part sizes.

## Thirteen terms, row audit

The [row audit](checkpoints/audit/counts.tsv) finished all 128 parts with no solutions or unresolved systems. The line order was 4, 2, 0, 1, 3. There were 1,128, 6,204, 15,728, 24,246 and 25,224 supports at sizes 9–13. These 72,530 supports gave 3,277,464 multigraphs. The program tested 2,677,019,898 final equations and made 289,949,534 fixed-weight checks. The independent count matched every part. No sweep reported an arithmetic error or process failure.

## Conclusion and site result

The [computer-assisted lower bound](PROOF.md) and the [verified construction](data/witness.json) agree at 14. On 12 December 2026, Solve Open Problems accepted submission `a53b335b-a117-4a20-a124-107b15769114` as a valid match at 14 terms for zero points. Its checker verifies only the construction. The lease ended automatically.
