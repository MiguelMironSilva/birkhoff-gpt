from planted import ROOT, examples
import subprocess

for (edges, rank), columns, rows in examples():
    values = ' '.join(str(v) for i in (0,1,3,4,2) for v in columns[i])
    mask = sum(1 << (4*i+j-(j>i)) for i, j in {p[:2] for p in rows})
    out = subprocess.run([str(ROOT / 'build' / 'audit_test'), str(mask)], input=values, text=True, capture_output=True)
    assert out.returncode == 1 and out.stderr.startswith("potential solution"), out
    print(f"{edges} edges, rank {rank}, audit stopped at a solution")
