"""Exact independent checker for a challenge-format JSON file."""
from pathlib import Path
import json
import sys




def check(terms, matrix):
    n = len(matrix)
    if type(terms) is not list or not 1 <= len(terms) <= n*n:
        raise ValueError("Wrong number of terms")
    total = [[0]*n for _ in range(n)]
    for w, p in terms:
        if type(w) is not int or w <= 0:
            raise ValueError("Weight must be a positive integer")
        if type(p) is not list or any(type(c) is not int for c in p) or sorted(p) != list(range(n)):
            raise ValueError("Invalid permutation")
        for r, c in enumerate(p):
            total[r][c] += w
    if total != matrix:
        raise ValueError("Incorrect weighted sum")
    return len(terms)


def verify(folder, filename="witness.json"):
    raw = (folder / 'data' / filename).read_bytes()
    data = json.loads((folder / 'data/instance.json').read_text())
    a = data['matrix']
    if any(len(r)!=len(a) or any(type(x) is not int or x<0 for x in r)
           or sum(r)!=data['scale'] for r in [*a, *zip(*a)]):
        raise ValueError('Malformed matrix')
    if len(a)==5 and len(raw)>8192:
        raise ValueError('Oversized 5x5 construction')
    return check(json.loads(raw.decode('ascii')), a)


if __name__ == '__main__':
    case = Path(sys.argv[1])
    for name in ['baseline.json', 'witness.json']:
        print(case.name, name, 'exact reconstruction with', verify(case, name), 'terms')
