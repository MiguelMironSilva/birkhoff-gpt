"""Small negative control for the checkpoint and replay workflow on B5_25_5."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
problem = root / 'problems/birkhoff-dense-5-5'
runner = root / 'solver/run.py'


def invoke(folder, *args, failure=None):
    r = subprocess.run([sys.executable, str(runner), str(folder), *args], capture_output=True, text=True)
    if failure:
        assert r.returncode and failure in r.stderr, r
    else:
        assert r.returncode == 0, r


# The literature already excludes 10 terms. This small sweep exercises
# both command-line engines, interrupted runs and rejection of stale data.
with tempfile.TemporaryDirectory() as name:
    case = Path(name)
    (case/'data').mkdir()
    shutil.copy(problem/'data/instance.json', case/'data')
    plan = json.loads((problem/'plan.json').read_text())
    plan.update(parts=3)
    (case/'plan.json').write_text(json.dumps(plan))
    invoke(case, 'resume', '--terms', '10')
    assert not (case/'checkpoints').exists()
    file = case/'checkpoints-10/search/counts.tsv'
    data = file.read_text()
    file.write_text(data[:data.rindex('\n', 0, -1)+1])
    invoke(case, 'resume', '--engine', 'search', '--terms', '10')
    assert file.read_text() == data
    file.write_text(data + data.splitlines()[-1] + '\n')
    invoke(case, 'report', '--engine', 'search', '--terms', '10', failure='Invalid part')
    file.write_text(data)
    plan['parts'] += 1
    (case/'plan.json').write_text(json.dumps(plan))
    invoke(case, 'resume', '--terms', '10', failure='Checkpoint mismatch')
print('Passed interrupted run, duplicate count and stale manifest checks')
