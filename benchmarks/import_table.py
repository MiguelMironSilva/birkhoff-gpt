"""Extract Czégel's per-instance columns from the arXiv v2 HTML file."""
import html
import re
import sys
from pathlib import Path

raw = Path(sys.argv[1]).read_text()
raw = re.sub(r'<(script|style|svg|annotation)\b.*?</\1>', '', raw, flags=re.S)
s = html.unescape(re.sub('<[^>]+>', ' ', raw, flags=re.S))
s = '\n'.join(' '.join(line.split()) for line in s.splitlines() if line.strip())
rows = re.findall(r'^(B\d+_\d+_\d+)\n(\d+)\n(\d+)\n(\d+)\n', s, re.M)
assert len(rows)==len({row[0] for row in rows})==375
assert all(int(hi)-int(lo)==int(gap) for _,lo,hi,gap in rows)
print('case,lower,upper')
for name,lo,hi,gap in rows:
    print(name,lo,hi,sep=',')
