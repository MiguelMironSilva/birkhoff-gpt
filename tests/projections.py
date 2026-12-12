"""Check the live plan adapters using synthetic exact positive cases.

These tests use the same executable inputs as solver/run.py. Python obtains
the correct part indices independently from a planted set of permutations.
"""
import json
import sys
import subprocess

from end_to_end import parts
from planted import ROOT, check, examples
from run import inputs, read_case


def positive(plan, lines, rows):
    assert plan['terms'] == len(rows)
    n = len(lines)
    primary, audit = parts(lines, rows)
    for engine, part in [('search', primary), ('audit', audit)]:
        if engine == 'search':
            # Put the synthetic columns into their original coordinates.
            matrix = [[0]*n for _ in lines]
            for col, values in zip(plan['columns'], lines):
                for row, value in enumerate(values):
                    matrix[row][col] = value
        else:
            matrix = [None]*n
            for row, values in zip(plan['rows'], lines):
                matrix[row] = values
        projected, args = inputs(plan, matrix, engine)
        result = subprocess.run([str(ROOT / 'build' / ('control_'+engine)),
                                 str(part), '1048576', *args],
                                input=' '.join(str(v) for r in projected for v in r),
                                text=True, capture_output=True)
        if engine == 'search':
            result.check_returncode()
            candidate = json.loads(result.stdout.strip().splitlines()[-1])
            assert check(candidate, matrix) == len(rows)
        else:
            assert result.returncode == 1 and result.stderr.startswith('potential solution'), result


if __name__ == '__main__':
    k = int(sys.argv[1]) if len(sys.argv)>1 else 13
    indices = (4, 5) if k == 13 else (0,)
    controls = [data for i, data in enumerate(examples(k)) if i in indices]
    assert len(controls) == len(indices)
    for path in sorted((ROOT / 'problems').glob('*/plan.json')):
        config, _ = read_case(path.parent)
        if config['terms'] != k and not (path.parent / f'checkpoints-{k}').is_dir():
            continue
        config = dict(config, terms=k)
        for (edges, rank), lines, rows in controls:
            positive(config, lines, rows)
            print(config['case'], k, 'terms, both plan adapters passed, projected rank', rank)
