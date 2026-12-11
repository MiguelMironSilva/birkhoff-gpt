"""Validate checkpoint files before summarizing a partial or complete sweep."""
import json
from pathlib import Path
import sys


def report():
    root = Path(__file__).resolve().parents[1] / 'results'
    files = sorted(root.glob("*.log"), key=lambda p: int(p.stem))
    totals = dict(parts=0, graphs=0, nodes=[0]*10, leaves=0, positive=0, unresolved=0)
    for p in files:
        cols = p.read_text().split()
        n = int(p.stem)
        assert 0 <= n < 256 and cols[:5] == ['part', f'{n}/256', 'supports', '57262', 'graphs']
        assert cols[6] == 'nodes' and cols[17::2] == ['leaves', 'positive', 'unresolved', 'cpu']
        totals['parts'] += 1
        for key in ['graphs', 'leaves', 'positive', 'unresolved']:
            totals[key] += int(cols[cols.index(key)+1])
        for i in range(10):
            totals['nodes'][i] += int(cols[7+i])
    print(json.dumps(totals, indent=2))
    if list(root.glob('*.out')) or totals['unresolved']:
        sys.exit("Review saved results before interpreting the sweep")
    if totals['parts'] != 256:
        sys.exit("Incomplete sweep")
    assert totals['graphs'] == totals['nodes'][0] == 2506844
    print("Complete. No witness and no undecided systems.")


if __name__ == "__main__":
    report()
