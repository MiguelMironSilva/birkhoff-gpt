# Exhaustive search for a 13-term decomposition of B5_25_2

## What the computation decides

The [input](data/instance.json) has positive integer entries and all line sums equal 10,000. An assignment is a permutation of five columns, one column per row. Its weight contributes that same positive integer to the five chosen cells. Indices below start at zero.

A sum with fewer than 13 terms could be expanded to 13 by splitting weights. At each step the number of terms is less than 10,000, so some term weighs at least two. We therefore allow repeated assignments in the exclusion search. This argument makes the computational lower bound independent of any published lower bound.

The upper bound comes from [a separate construction](data/witness.json). A beam search repeatedly chooses a permutation through positive entries and subtracts their minimum. A step always preserves equal line sums and clears at least one positive entry. We keep at most 2,000 distinct residuals, preferring a small number of positive entries with small binary lengths. This heuristic need only produce one valid answer. Run `./witness.sh` to regenerate and verify it.

## From permutations to a small graph

The two exclusion programs approach the matrix from opposite directions.

| Program | First two lines | Third | Fourth | Forced final line |
|---|---|---|---|---|
| [Search](solver/search.cpp) | Columns 2, 3 | Column 1 | Column 0 | Column 4 |
| [Audit](solver/audit.cpp) | Rows 0, 1 | Row 4 | Row 2 | Row 3 |

For clarity, consider the audit. A term choosing column i on the first row and column j on the second gives an edge from left vertex i to right vertex j, with i different from j. Its weight contributes to the margins on both ends. For the other search, interchange rows and columns.

There are 20 possible edges. Each of the two selected lines has 30 nonempty proper subsets. Comparing their sums across the lines gives no equal pair, as checked by [count.py](solver/count.py). A disconnected graph would violate this fact because the mass on either side of a connected component is the sum of its edge weights. Every vertex is used since each target entry is positive. So the support is connected and has at least nine distinct edges.

For each support of size 9 through 13, consider every subset of left vertices S. Its total mass cannot exceed the total mass of its set of right neighbors. Discard supports that fail any such inequality. We need only necessity of this test. For each surviving support of size m, the number of positive multiplicities summing to 13 is the binomial coefficient C(12, m−1). A repeated edge is permitted even when the corresponding permutations would be identical.

| Distinct edges | Column supports | Row supports |
|---:|---:|---:|
| 9 | 856 | 932 |
| 10 | 4,708 | 5,126 |
| 11 | 12,088 | 13,084 |
| 12 | 19,086 | 20,433 |
| 13 | 20,524 | 21,652 |
| **Total supports** | **57,262** | **61,227** |
| **Including multiplicities** | **2,506,844** | **2,719,452** |

The primary program iterates over 20-bit masks. The audit generates neighbor sets one vertex at a time. Python independently cross-checks the counts.

## Four unknown weights

The unsigned vertex-edge incidence matrix of a connected bipartite graph on ten vertices has rank nine. Negating the right rows gives the oriented incidence matrix. The sum of rows then vanishes, and a spanning tree gives nine independent columns by leaf elimination. Therefore 13 weights leave exactly four free variables. The primary program removes the tree leaves. The audit row-reduces nine margin equations, asserting every pivot is a unit. Both choose actual term weights as the free variables.

At every subsequent step, each term weight is represented as

```
w_i = (b_i + c_i1 x_1 + ... + c_id x_d) / q
```

where q is positive and the remaining x variables are weights in [1, 10000]. Choosing a subset of terms for a cell imposes one affine equation by summing these expressions and subtracting its target. If all variable coefficients vanish, a nonzero constant rules out that branch. A zero constant leaves the dimension unchanged. Otherwise eliminate one variable with a nonzero coefficient.

The audit uses cross multiplication with signed overflow checks. After making the pivot a_p positive in the equation a_0 + sum a_j x_j = 0, the new denominator is q times a_p. Replace each retained coefficient c_ij by a_p c_ij − c_ip a_j, treating b_i as coefficient zero. No rounding occurs. The primary search instead uses fraction-free elimination, cancelling the previous denominator by the determinantal identity for successive pivots. It eliminates from the opposite end of the variable list. The audit is self-contained and does not rely on this cancellation.

## Covering all completions

1. On the third line, each term has exactly three available positions. For a chosen cell enumerate subsets of the as-yet unassigned eligible terms. Include all terms that have no later option. Cells with positive targets need at least one term. The last cell receives all remaining terms, and its sum is automatic by the line total.
2. Terms with the same first two positions are interchangeable up to relabeling the variables and all later choices. Within each group take the next copies in order. The primary search takes the lowest remaining indices, the audit the highest. No symmetry restriction is needed for the fourth line.
3. If the constant numerator is below q and all variable coefficients are nonpositive, the weight cannot reach one. With a single variable, intersect its range with the lower bounds on all weights. Once an equation fixes the final variable, require integrality and positivity of all 13 weights.
4. The third line adds at most four independent equations. If fewer are independent, continue imposing fourth-line cells with the free variables still present. Neither program discards a branch merely because its rank is deficient. A system still underdetermined after the fourth line is flagged for review or stops the audit.
5. For fixed weights, each term has exactly two positions left. The primary search partitions by fourth-line cell. The audit first checks whether the most constrained target is a subset sum, then tries both orientations of every remaining pair, rejecting any choice exceeding a cell budget. When weights become fixed partway through the fourth line, both programs reconsider **all** fourth-line choices. This can repeat work but cannot lose a solution. A term's last position is forced. The remaining totals are then exact by the perpendicular line sums.

The audit stops immediately on any potential match or unresolved leaf. Its arithmetic is compiled with signed overflow detection and termination on error. Completion of every partition without such a stop is the negative certificate by exhaustive computation. Logs summarize runs. Re-executing the programs is necessary to independently check the computation.

## Tests and scope

Run `tests/run.sh` to generate 12 deterministic positive controls with 9–12 distinct edges and projected ranks 10–13 after three lines. These tests supply the planted support to isolate the algebra and completion logic. Each returned primary witness is independently reconstructed in Python. The audit must stop at a possible solution in every test. Both test builds enable undefined-behavior checks. The graph generator has a separate Python count check.

Three additional end-to-end tests independently compute the partition numbers for planted examples in Python. The production executables see only a numerical matrix and a partition selection. Both must detect the planted solution, including cases with three-line ranks 10, 11 and 13. This exercises generation and partition indexing as well as the solver core.

This argument concerns exactly the given integer matrix and positive integer weights. It does not settle decompositions at higher precision, decompositions with arbitrary real weights, or other benchmark instances.

## Arithmetic bounds for the primary implementation

The following bounds apply to the fixed input and the 32-bit signed arithmetic used for individual coefficients in the primary program. Counts use wider integers. The independent audit uses 64-bit cross products with overflow checks instead.

Start with nine independent incidence rows, obtained by omitting one redundant vertex equation. At every step maintain a square basis consisting of the nine tree columns and the k extra pivot columns selected so far, on these nine rows plus k independent cell equations. The remaining 4 − k free variables are the actual weights outside the basis. The denominator q is the absolute determinant of this basis. Each numerator coefficient is a signed column replacement determinant by Cramer's rule, with the corresponding free column or the target vector replacing a basis column. A free variable itself has coefficient q.

Initially q = 1. Upon adding a cell equation, the pivot coefficient in that equation after substitution is the signed determinant of the enlarged basis. This follows by taking the Schur complement of the old basis, since the substituted equation was multiplied by q. Therefore normalizing the updated expressions to the absolute pivot coefficient gives exactly the new Cramer numerators. In particular, the divisions by the old q in `restrict_to` are exact.

For a bound on these minors, an extra row can be replaced by its complementary subset of the 13 terms, adjusting the target to 10,000 minus its previous value. The all-ones equation with target 10,000 is the sum of the five vertex rows on the complete side. This row operation changes a determinant only by sign, including for a replaced column. We can thus assume at most six ones per extra row. Every minor of the initial incidence block has absolute value at most one by total unimodularity. Expanding the k extra rows gives

- q and each variable coefficient bounded by 6^k in absolute value,
- each constant numerator bounded by 20,000 × 6^k + k × 10,000 × 6^(k−1), with second term zero when k = 0.

The second bound follows by expanding the target column first. The nine original targets sum to at most 20,000, and each extra target is at most 10,000.

Cross products in `restrict_to` only occur for k ≤ 2. A variable coefficient is then at most 36 and a constant at most 840,000. Before cancellation, a substituted subset equation has variable coefficients at most 13 × 36 = 468 and constant at most 13 × 840,000 + 10,000 × 36 = 11,280,000. A difference of products is bounded by 468 × 840,000 + 11,280,000 × 36 = 799,200,000. At k = 3 only the single-variable test remains. The analogous coefficient and constant bounds are 216 and 5,400,000. A substituted constant is then at most 72,360,000 in magnitude. A candidate final weight is range-checked before multiplication and is at most 10,000. All these quantities fit signed 32-bit integers.
