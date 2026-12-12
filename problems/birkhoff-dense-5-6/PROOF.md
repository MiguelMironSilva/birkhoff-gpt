# The integer minimum for B5_25_6 is 14

**Computer-assisted result · 12 December 2026.** For the [specified matrix](data/instance.json), each row and column totals 10,000. We seek the fewest permutation matrices whose sum, weighted by positive integers, equals this matrix. The [published interval](PROGRESS.md) was 12–14.

## Upper bound

The [14 assignments and their weights](data/witness.json) reproduce the matrix exactly. For example, only the first and fifth assignments send row 0 to column 1. Their weights give 2,496 + 12 = 2,508.

## Lower bound

Suppose a construction had fewer than 13 terms. Since its weights sum to 10,000, some weight w exceeds one. Replace that term by two copies of the same permutation with weights 1 and w − 1. Repeat until there are 13 terms. The searches allow copies, so exclusion at 13 rules out every shorter construction. We also tested 12 directly as a separate check.

The [coverage argument](../../documentation/method.md) applies to each of the two projections below. Take the column search as an example. The first two columns in its order have margins (1785, 3993, 1399, 2124, 699) and (2939, 1764, 461, 2319, 2517). A term chooses two distinct rows, giving one of 20 possible edges between the two sets of five rows. There is no common nonempty proper subset sum of the margins. Consequently the graph is connected, and the ten margin equations have rank nine. For 13 terms this leaves four free weights. Enumerating edge sets, multiplicities and consistent assignments to the remaining columns tests every possible solution. The row program uses a different pair of lines and a different elimination implementation.

| Terms | Projection in zero-based order | Supports | Multigraphs | Parts | Solutions | Unresolved |
|---:|---|---:|---:|---:|---:|---:|
| 12 | [Columns 3, 0, 4, 1, 2](checkpoints-12/search/counts.tsv) | 45,241 | 691,517 | 128/128 | 0 | 0 |
| 12 | [Rows 4, 2, 0, 1, 3](checkpoints-12/audit/counts.tsv) | 47,306 | 724,594 | 128/128 | 0 | 0 |
| 13 | [Columns 3, 0, 4, 1, 2](checkpoints/search/counts.tsv) | 69,495 | 3,129,094 | 128/128 | 0 | 0 |
| 13 | [Rows 4, 2, 0, 1, 3](checkpoints/audit/counts.tsv) | 72,530 | 3,277,464 | 128/128 | 0 | 0 |

Each projection covers the full problem on its own. Both exclude 13, so the witness is **optimal at 14 terms**. This result concerns positive integer weights. It has not undergone independent peer review or formal verification.

## Reproduction

Run at the repository root. The reports check saved manifests and part counts against a separate Python enumeration. The two replays redo the exhaustive computations in fresh directories.

```bash
case_dir=problems/birkhoff-dense-5-6
python3 solver/check.py "$case_dir"
python3 solver/construct.py "$case_dir" --width 1500 --seed 0
cmp build/birkhoff-dense-5-6.json "$case_dir/data/witness.json"
python3 solver/run.py "$case_dir" report --terms 12
python3 solver/run.py "$case_dir" report
python3 solver/run.py "$case_dir" replay --terms 12 --jobs 2
python3 solver/run.py "$case_dir" replay --jobs 2
```

See the [experiment log](PROGRESS.md) for attribution, control tests, detailed counts and the submission result.
