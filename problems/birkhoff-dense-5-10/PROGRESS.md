# B5_25_10 research log

12 December 2026. [Site challenge](https://solveopenproblems.com/p/birkhoff-dense-5-10) · [Matrix and source credits](data/instance.json) · [Plan](plan.json)

## Starting point

[Czégel, Table 8](https://arxiv.org/html/2610.25837v2#A4.T8) gives an integer lower bound of 13 and an upper bound of 14. [Schicker's earlier run](https://github.com/ZIB-AOPT/QOBLIB/tree/55384509a610f040bea517a6c16079ce5c4edf0d/03-birkhoff/submissions/20260111_MIP_Schicker/B5_25_10) reports 12–14. The site's current score was 14. All 25 entries match case 10 of the dense order-five QOBLIB input at that revision.

## Search design

The first sweep projects onto columns 2 and 1, the second onto rows 4 and 1. Both pairs have no common proper nonempty subset sum. We chose the pairs with the fewest eligible multigraphs of their orientation, then timed sample parts to choose the third line. Indices start at zero. Each sweep covers all 13-term possibilities separately, including repeated permutations. See the [coverage argument](../../documentation/method.md).

## Constructive search

The beam search used the input matrix alone. Width 500 and seeds 0–8 did not reach 14. Width 1,500 and seed 1 recovered the published weighted terms, with the first two in reverse order. A repeated construction provides an upper bound only.

At width 1,500 with seed 8 the same program produced [a distinct witness](data/witness.json) with zero weighted terms in common with the supplied baseline. The weights sum to 10,000. The independent Python checker reconstructed all 25 entries and the local challenge verifier scored it at 14. Rebuilding it with the command below gave a byte-for-byte match.

```bash
python3 solver/construct.py problems/birkhoff-dense-5-10 --width 1500 --seed 8
```

## Validation

The solver controls passed for 10 through 13 terms, including twelve positive controls per solver at 13 terms, six end-to-end cases and the interrupted-run and invalid-checkpoint tests. A separate [projection test](../../tests/projections.py) exercised the configured orders for this instance on two synthetic 13-term examples. One had three-line rank 10 and required additional constraints from the fourth line. The other reached rank 13 after three lines. Both engines detected both solutions.

## Column search

The column order was 2, 1, 3, 0, 4. The [128 parts](checkpoints/search/counts.tsv) cover 59,029 distinct supports. There were 892, 4,906, 12,552, 19,689 and 20,990 supports at sizes 9 through 13 respectively. Positive edge multiplicities yielded 2,606,550 cases. The solver tested 1,908,798,882 last-parameter equations and performed 204,537,744 fixed-weight checks, including repeated calls. No 13-term construction or unresolved leaf was found. Python independently recomputed the case count of every part.

## Row audit

The order was 4, 1, 0, 2, 3. The [128 parts](checkpoints/audit/counts.tsv) covered 61,430 distinct supports. Counts at sizes 9 through 13 were 936, 5,148, 13,136, 20,502 and 21,708. This gives 2,730,588 cases including multiplicities. The audit tested 2,070,007,263 last-parameter equations and performed 227,110,645 fixed-weight checks. None of the cases led to a possible answer or an unresolved system. Python verified all part sizes. Neither sweep encountered an arithmetic or process error.

## Reproducibility and site result

The two sweeps used the unmodified v1.0.0 solver sources, GCC 14.2, Python 3.12.14 and two CPU cores under Linux x86-64. The controls also passed from a fresh clone at commit 90b749f. See the [proof and replay instructions](PROOF.md).

On 12 December 2026, Solve Open Problems accepted submission `f3b82a2c-a761-4abb-82a8-881c44972321` as a 14-term match for the record, worth zero points. The checker validates the construction only. The exclusion of 13 is a separate computational result.
