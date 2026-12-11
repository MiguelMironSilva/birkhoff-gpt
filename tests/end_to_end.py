"""End-to-end checks including generation, part indexing and solution output.

The tested executables receive the target and a part number only. Python
independently enumerates and orders the plausible supports for that target
to locate the part containing a planted witness.
"""
import itertools
import json
import subprocess
from planted import ROOT, check, examples
import sys
from count import margin_sets


def parts(lines, rows):
    first, second = lines[:2]
    right = margin_sets(second)
    plant = tuple(sum(1 << p[1] for p in set(q[:2] for q in rows) if p[0] == j)
                  for j in range(5))

    def mask(sets):
        return sum(1 << (4*i + j - (j > i)) for i, m in enumerate(sets)
                   for j in range(5) if m >> j & 1)

    ranges = [[m for m in range(1,32) if not m >> i & 1 and right[m] >= first[i]]
              for i in range(5)]
    tests = [(ns, sum(first[j] for j in ns)) for k in range(5,1,-1)
             for ns in itertools.combinations(range(5),k)]
    primary, audit = 0, 1
    target = mask(plant)
    for vec in itertools.product(*ranges):
        if not 9 <= sum(m.bit_count() for m in vec) <= len(rows):
            continue
        for positions, minimum in tests:
            u = 0
            for j in positions:
                u |= vec[j]
            if right[u] < minimum:
                break
        else:
            primary += mask(vec) < target
            audit += vec < plant
    return primary, audit


def run(k):
    order = (2, 0, 4, 1, 3)
    for idx, (signature, lines, rows) in enumerate(examples(k)):
        if idx not in (0, 4, 5):
            continue
        a, b = parts(lines, rows)
        raw = ' '.join(str(v) for line in lines for v in line)
        test = subprocess.run([str(ROOT / 'build/control_search'), str(a), '1048576', '20413'],
                              text=True, input=raw, capture_output=True, check=True)
        candidate = json.loads(test.stdout.splitlines()[-1])
        matrix = [[line[order.index(c)] for c in range(5)] for line in zip(*lines)]
        assert check(candidate, matrix) == k
        raw = ' '.join(str(v) for j in [0,1,3,4,2] for v in lines[j])
        test = subprocess.run([str(ROOT / 'build/control_audit'), str(b), '1048576'],
                              text=True, input=raw, capture_output=True)
        assert test.returncode == 1 and test.stderr.startswith('potential solution'), test
        print(f'Passed both end-to-end controls for k={k}, {signature}, partitions {a}, {b}')


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv)>1 else 13)
