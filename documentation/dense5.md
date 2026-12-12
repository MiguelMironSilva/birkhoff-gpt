# Dense 5 × 5 results

**All ten QOBLIB cases have matching bounds for positive integer weights.** Nine require 14 permutations. Case 4 is the exception at 13. This covers the ten listed inputs only.

Each permutation assigns one column to each row, using every column once. Its weight contributes to those five entries. We checked every entry of all ten decompositions against the [benchmark matrices](../benchmarks/dense5.json). That establishes the upper bounds.

| Case | Published bounds | Minimum | Lower-bound evidence |
|---|---:|---:|---|
| B5_25_1 | 14 | **14** | [Schicker](https://github.com/ZIB-AOPT/QOBLIB/tree/55384509a610f040bea517a6c16079ce5c4edf0d/03-birkhoff/submissions/20260111_MIP_Schicker/B5_25_1) |
| B5_25_2 | 13–14 | **14** | [Project search](../problems/birkhoff-dense-5-2/README.md) |
| B5_25_3 | 14 | **14** | [Schicker](https://github.com/ZIB-AOPT/QOBLIB/tree/55384509a610f040bea517a6c16079ce5c4edf0d/03-birkhoff/submissions/20260111_MIP_Schicker/B5_25_3) |
| B5_25_4 | 13 | **13** | [Schicker](https://github.com/ZIB-AOPT/QOBLIB/tree/55384509a610f040bea517a6c16079ce5c4edf0d/03-birkhoff/submissions/20260111_MIP_Schicker/B5_25_4) |
| B5_25_5 | 13–14 | **14** | [Project search](../problems/birkhoff-dense-5-5/PROOF.md) |
| B5_25_6 | 12–14 | **14** | [Project search](../problems/birkhoff-dense-5-6/PROOF.md) |
| B5_25_7 | 14 | **14** | [Schicker](https://github.com/ZIB-AOPT/QOBLIB/tree/55384509a610f040bea517a6c16079ce5c4edf0d/03-birkhoff/submissions/20260111_MIP_Schicker/B5_25_7) |
| B5_25_8 | 14 | **14** | [Schicker](https://github.com/ZIB-AOPT/QOBLIB/tree/55384509a610f040bea517a6c16079ce5c4edf0d/03-birkhoff/submissions/20260111_MIP_Schicker/B5_25_8) |
| B5_25_9 | 14 | **14** | [Schicker](https://github.com/ZIB-AOPT/QOBLIB/tree/55384509a610f040bea517a6c16079ce5c4edf0d/03-birkhoff/submissions/20260111_MIP_Schicker/B5_25_9) |
| B5_25_10 | 13–14 | **14** | [Project search](../problems/birkhoff-dense-5-10/PROOF.md) |

## How to check the results

For cases 2, 5, 6 and 10, the project supplies 14-term constructions and [exhaustive tests](method.md) that exclude 13 terms. Splitting a positive integer weight into two smaller positive weights on copies of the same permutation would extend any shorter solution to length 13. Case 6 also has a direct exclusion at 12. These computational results are open to independent replication.

For the other six cases we used Maximilian Schicker’s published lower bounds and checked his constructions locally. We did not rerun his optimization jobs. The published intervals combine the two [tracked sources](../benchmarks/README.md). They describe the snapshot dated 12 December 2026.

Run `python3 benchmarks/verify_dense5.py` at the repository root to check all 250 entries and compare term counts with the bounds. Run `tests/release.sh` to also check the saved search records. For a fresh computation, follow the linked case instructions.

[Back to the project](../README.md) · [Full benchmark dashboard](../DASHBOARD.md)
