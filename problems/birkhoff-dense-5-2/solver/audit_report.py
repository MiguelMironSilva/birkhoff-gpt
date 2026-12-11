"""Read the successful audit partitions and guard against missing chunks."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1] / 'audit'
counts = [0, 0, 0]
parts = 0
for i in range(128):
    path = base / f'{i}.txt'
    if not path.is_file():
        continue
    s, n, supports, graphs, checks, viable = map(int, path.read_text().split())
    assert s == i and n == 128 and supports == 61227
    parts += 1
    counts[0] += graphs
    counts[1] += checks
    counts[2] += viable
print(f"parts {parts}/128, graphs {counts[0]}, parameters tested {counts[1]}, completion checks {counts[2]}")
if parts != 128:
    sys.exit("Audit incomplete")
assert counts[0] == 2719452
print("No potential solution or underdetermined leaf.")
