# The integer minimum for B5_25_5 is 14

**Computer-assisted result, 11 December 2026.** This claim concerns the [specified 5 × 5 matrix](data/instance.json) and positive integer weights. All row and column sums equal 10,000.

The [14-term witness](data/witness.json) reconstructs every entry exactly, so the minimum is at most 14. If a shorter construction existed, a weight of at least two could be split repeatedly into two positive weights on identical permutations until there were 13 terms. Therefore excluding 13 also excludes every shorter construction.

We used the [exhaustive projection argument](../../documentation/method.md) twice. The first two selected lines have no equal nonempty proper subset sums, as independently checked by the Python counter. Hence their projected graph is connected. Its margin equations have rank nine, leaving four free weights. The programs enumerate every admissible support and multiplicity, retain dependent equations, and test the remaining line assignments using exact integer arithmetic.

| Projection, in zero-based order | Supports | Multigraphs | Parts | Solutions | Unresolved |
|---|---:|---:|---:|---:|---:|
| [Columns 2, 0, 4, 1, 3](checkpoints/search/counts.tsv) | 70,794 | 3,187,348 | 128/128 | 0 | 0 |
| [Rows 4, 2, 3, 0, 1](checkpoints/audit/counts.tsv) | 71,028 | 3,208,074 | 128/128 | 0 | 0 |

Each projection covers the full question separately. Both excluded 13. Combined with the witness, this gives an exact minimum of **14**. The calculation has not been independently peer-reviewed or formally verified. The result makes no claim about arbitrary real weights.

## Replay at the repository root

```bash
python3 solver/check.py problems/birkhoff-dense-5-5
python3 solver/construct.py problems/birkhoff-dense-5-5
python3 solver/run.py problems/birkhoff-dense-5-5 report
python3 solver/run.py problems/birkhoff-dense-5-5 replay --jobs 2
```

The report checks stored counts. Replay recomputes all cases from scratch. See the [experiment log](PROGRESS.md) for source credits, control runs and the site verdict.
