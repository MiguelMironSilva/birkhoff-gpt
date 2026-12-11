"""Exact independent checker for a challenge-format JSON file."""
from pathlib import Path
import json
import sys

DATA = Path(__file__).resolve().parents[1] / "data" / "instance.json"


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


if __name__ == "__main__":
    raw = Path(sys.argv[1]).read_bytes()
    if len(raw) > 8192:
        raise ValueError("File too large")
    print("Exact reconstruction. Terms =", check(json.loads(raw.decode("ascii")), json.loads(DATA.read_text())["matrix"]))
