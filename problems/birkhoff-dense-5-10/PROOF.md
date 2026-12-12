# B5_25_10 requires exactly 14 assignments

**Computer-assisted result, 12 December 2026.** The minimum for [this matrix](data/instance.json) is 14 when the weights are positive integers. The conclusion does not extend to arbitrary real weights.

## Upper bound

Our [14 weighted permutations](data/witness.json) sum to the target in all 25 cells. Their weights sum to 10,000. The independent Python checker and Solve Open Problems both verified this construction. It has no weighted permutation in common with the [published example](data/baseline.json).

## Lower bound

Suppose there were at most 13 terms. If there were fewer, some weight would exceed one since all weights sum to 10,000. Split such a term into two positive integer weights on the same permutation until there are 13. Our search allows repeated permutations.

For each of two projections, the two chosen lines have no equal nonempty proper subset sums. Hence their bipartite graph is connected. Its ten vertex equations have rank nine and only four of the 13 weights are free. We used the [coverage and exact arithmetic argument](../../documentation/method.md) to enumerate every feasible support and multiplicity and check the remaining line assignments. Dependent constraints leave variables free for the next line. An unresolved system would prevent certification.

| Line order, zero-based | Supports | Cases including multiplicities | Completed | Solutions | Unresolved |
|---|---:|---:|---:|---:|---:|
| [Columns 2, 1, 3, 0, 4](checkpoints/search/counts.tsv) | 59,029 | 2,606,550 | 128/128 | 0 | 0 |
| [Rows 4, 1, 0, 2, 3](checkpoints/audit/counts.tsv) | 61,430 | 2,730,588 | 128/128 | 0 | 0 |

Each row of the table represents a complete search. The implementations use different projections, weight elimination and completion algorithms. Both excluded 13. The splitting argument excludes shorter answers, so the 14-term witness attains the minimum.

The result is available for independent review. It has not been peer-reviewed or formally verified in a proof assistant.

## Reproduction

From the repository root, check the saved constructions, regenerate our witness and validate the stored counts with the following commands.

```bash
python3 solver/check.py problems/birkhoff-dense-5-10
python3 solver/construct.py problems/birkhoff-dense-5-10 --width 1500 --seed 8
python3 solver/run.py problems/birkhoff-dense-5-10 report
```

For a fresh computation of both exhaustive searches, run

```bash
python3 solver/run.py problems/birkhoff-dense-5-10 replay --jobs 2
```

See the [experiment log](PROGRESS.md) for sources, controls and the site verdict.
