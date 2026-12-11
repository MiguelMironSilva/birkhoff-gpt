"""Independent check of projected graph counts using inclusion constraints.

For each of the 2^20 allowed edge sets, every subset of left vertices
must have a neighborhood with at least as much mass. Work with Python
integers only. Then use stars and bars to count edge multiplicities.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
import json


def margin_sets(x):
    return [sum(x[i] for i in range(5) if m >> i & 1) for m in range(32)]


def count(a, b):
    left, right = margin_sets(a), margin_sets(b)
    assert not set(left[1:-1]) & set(right[1:-1])
    choices = [[m for m in range(1, 32) if not m & (1 << i) and right[m] >= x]
               for i, x in enumerate(a)]
    pools = [(idx, sum(a[i] for i in idx)) for k in range(5, 1, -1)
             for idx in combinations(range(5), k)]
    cases = Counter()
    for ns in product(*choices):
        size = sum(x.bit_count() for x in ns)
        if size < 9 or size > 13:
            continue
        for idx, mass in pools:
            union = 0
            for j in idx:
                union |= ns[j]
            if right[union] < mass:
                break
        else:
            cases[size] += 1
    print('Edges 9 through 13:', [cases[s] for s in range(9, 14)])
    print('Supports', sum(cases.values()))
    total = sum(num*comb(12, k-1) for k, num in cases.items())
    print('Multigraphs', total)
    return total


if __name__ == '__main__':
    matrix = json.loads((Path(__file__).resolve().parents[1] / "data/instance.json").read_text())['matrix']
    assert all(sum(line) == 10000 and min(line) > 0 for line in [*matrix, *zip(*matrix)])
    print('Columns 2 and 3')
    assert count(*list(zip(*matrix))[2:4]) == 2506844
    print('Rows 0 and 1')
    assert count(*matrix[:2]) == 2719452
