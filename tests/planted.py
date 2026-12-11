"""Generate planted witnesses with independent or dependent first three columns."""
import itertools
import json
from pathlib import Path
import random
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "solver"))
from check import check

rng = random.Random(23104)
order = (2, 3, 1, 0, 4)
perms = list(itertools.permutations(range(5)))


def rank_mod_p(vectors, p=1000003):
    base = {}
    for vec in vectors:
        v = list(vec)
        for k, row in base.items():
            c = v[k]
            v = [(a - b*c) % p for a, b in zip(v, row)]
        if any(v):
            k = next(i for i, x in enumerate(v) if x)
            base[k] = [(a*pow(v[k], -1, p)) % p for a in v]
    return len(base)


def sums(v):
    return {sum(y) for i in range(1, 5) for y in itertools.combinations(v, i)}


def examples(k=13):
    cases = set()
    for trial in range(100000):
        rows = rng.sample(perms, k)
        cuts = [0] + sorted(rng.sample(range(1, 10000), k-1)) + [10000]
        w = [b-a for a, b in zip(cuts, cuts[1:])]
        columns = [[sum(t for p, t in zip(rows, w) if p[c] == r)
                    for r in range(5)] for c in range(5)]
        if any(min(x) == 0 for x in columns) or sums(columns[0]) & sums(columns[1]):
            continue
        vectors = [[int(x == r) for x in p for r in range(5)] for p in rows]
        if rank_mod_p(vectors) != k:
            continue
        case = len({p[:2] for p in rows}), rank_mod_p([v[:15] for v in vectors])
        if case in cases:
            continue
        cases.add(case)
        yield case, columns, rows
        if len(cases) == (12 if k==13 else 1):
            return
    raise RuntimeError('too few tests')


def run():
    for (edges, rank), columns, rows in examples():
        inp = ' '.join(str(v) for col in columns for v in col)
        mask = sum(1 << (4*i+j-(j>i)) for i, j in {p[:2] for p in rows})
        result = subprocess.run([str(ROOT / 'build' / 'planted'), str(mask)], input=inp,
                                text=True, capture_output=True, check=True)
        a = [[x[order.index(c)] for c in range(5)] for x in zip(*columns)]
        answer = json.loads(result.stdout.strip().splitlines()[-1])
        assert check(answer, a) == 13
        print(f"{edges} distinct edges, rank {rank} in first three columns, exact witness")


if __name__ == '__main__':
    run()
