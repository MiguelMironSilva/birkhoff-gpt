"""Independently reconstruct support and multiplicity counts for every part."""
from collections import Counter
from itertools import combinations, product
from math import comb


def margin_sets(x):
    return [sum(x[i] for i in range(5) if m >> i & 1) for m in range(32)]


def count(a, b, terms, engine, parts):
    left, right = margin_sets(a), margin_sets(b)
    if set(left[1:-1]) & set(right[1:-1]):
        raise ValueError("Choose lines without equal proper subset sums")
    # Ascending neighbor masks, in the same lexicographic order as audit.
    choices = [[m for m in range(1, 32) if not m & (1 << i) and right[m] >= x]
               for i, x in enumerate(a)]
    pools = [(idx, sum(a[i] for i in idx)) for k in range(5, 1, -1)
             for idx in combinations(range(5), k)]
    cases = Counter()
    graphs = [0] * parts
    masks = []
    ordinal = 0
    # Drop the diagonal bit from a row of the adjacency matrix.
    encode = [[sum(1 << (4*i+j-int(j>i)) for j in range(5) if j!=i and m>>j&1)
               for m in range(32)] for i in range(5)]
    for ns in product(*choices):
        size = sum(x.bit_count() for x in ns)
        if not 9 <= size <= terms:
            continue
        for idx, mass in pools:
            union = 0
            for j in idx:
                union |= ns[j]
            if right[union] < mass:
                break
        else:
            cases[size] += 1
            ordinal += 1
            if engine == 'audit':
                graphs[ordinal % parts] += comb(terms-1, size-1)
            else:
                masks.append(sum(encode[i][m] for i, m in enumerate(ns)))
    if engine == 'search':
        for index, mask in enumerate(sorted(masks)):
            graphs[index % parts] += comb(terms-1, mask.bit_count()-1)
    print('Support counts by size', dict(sorted(cases.items())))
    return ordinal, graphs
