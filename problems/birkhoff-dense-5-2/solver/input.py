import json
from pathlib import Path
a = json.loads((Path(__file__).resolve().parents[1] / 'data/instance.json').read_text())['matrix']
for col in [2,3,1,0,4]:
    print(*[r[col] for r in a])
