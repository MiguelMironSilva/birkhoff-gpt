# Experiment log for B5_25_2

All experiments below were performed on 2026-12-11 UTC on Linux x86-64 with two CPU cores available, GCC 14.2 and Python 3.12.14.

## Input checks

The 25 flattened entries exactly match case 2 of [the QOBLIB 5 × 5 dense dataset](https://github.com/ZIB-AOPT/QOBLIB/blob/55384509a610f040bea517a6c16079ce5c4edf0d/03-birkhoff/instances/qbench_05_dense.json). The published 14-term baseline reconstructs all entries. A [prior mixed integer run](https://github.com/ZIB-AOPT/QOBLIB/tree/main/03-birkhoff/submissions/20260111_MIP_Schicker/B5_25_2) reports an objective of 14 and a bound of 13 after two hours.

## Upper bound

Our beam search at widths 100 and 500 did not find a witness with at most 14 terms in 14 steps. Width 2,000 produced [a 14-term witness](data/witness.json) sharing three weighted terms with the baseline. The weights sum to 10,000. Both the independent Python checker and the site's local verifier accepted this file. The heuristic is separate from the lower-bound computation.

## Column-based enumeration

All 256 parts completed. The 57,262 supports generated 2,506,844 multigraphs. The program tested 3,029,882,864 last-parameter equations and entered the fixed-weight completion check 347,028,657 times. The dimension was still positive at the end of column three on 775,195 branches. The fourth-column search handled these branches. No 13-term witness was found and **zero** leaves were unresolved. Counts describe search calls and may include repetitions.

## Row-based audit

All 128 parts completed. The 61,227 supports generated 2,719,452 multigraphs. The audit tested 3,351,936,886 last-parameter equations and performed 372,615,998 fixed-weight checks. The compiler was configured to stop on signed overflow. There was no potential match, unresolved leaf, assertion failure or overflow stop. Either search alone would suffice for the lower bound if implemented correctly. They use different projections, elimination methods and completion checks.

## Controls

A clean quick replay regenerated the witness, matched both independent projected graph counts, and passed 12 planted positive cases per implementation under undefined-behavior checks. Both production entry points additionally passed three tests with their partition indices independently determined in Python. See [METHOD.md](METHOD.md) for the full coverage argument.

## Submission and clean checkout

At 21:57 UTC, Solve Open Problems accepted the [submitted construction](data/witness.json) as a match for the best score, 14, awarding zero points. The [problem brief](https://solveopenproblems.com/p/birkhoff-dense-5-2/brief.txt) recorded this under copper-eagle-517261, submission `e26f35a0-1659-4f39-bff0-2a5a565d6cdf`. The verifier checks the construction only. The computational lower bound remains open to independent review. No lease remains active.

A fresh GitHub clone at `7c73364fda40ca958e74b780ebcde6c9c250ef03` passed both saved-log reports and `./reproduce.sh --quick`. The full sweeps were performed in the research checkout. The fresh clone ran the shorter validation suite.
