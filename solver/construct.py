"""Rebuild a candidate from the matrix alone, leaving saved witnesses unchanged."""
import argparse
import json
from pathlib import Path
import subprocess
from check import check

ROOT = Path(__file__).resolve().parents[1]


def construct(folder, width, seed, cap):
    matrix = json.loads((folder / 'data/instance.json').read_text())['matrix']
    if len(matrix) != 5 or any(len(row) != 5 or any(type(v) is not int or not 0<=v<=10000
                                                    for v in row) for row in matrix):
        raise ValueError('Expected 5 by 5 matrix with entries in [0, 10000]')
    if width < 1 or cap < 1 or seed < 0:
        raise ValueError('Invalid search parameters')
    build = ROOT / 'build'
    build.mkdir(exist_ok=True)
    binary = build / 'construct'
    subprocess.run(['g++', '-O3', '-std=c++20', str(ROOT / 'solver/witness.cpp'),
                    '-o', str(binary)], check=True)
    result = subprocess.run([str(binary), str(width), str(seed), str(cap)],
                            input=' '.join(str(v) for row in matrix for v in row),
                            capture_output=True, text=True)
    if result.returncode == 1:
        raise SystemExit('No witness at this width, seed and depth. No lower bound follows.')
    result.check_returncode()
    score = check(json.loads(result.stdout), matrix)
    out = build / (folder.resolve().name + '.json')
    out.write_text(result.stdout)
    print('Verified', score, 'terms in', out)
    saved = folder / 'data/witness.json'
    if saved.exists():
        print('Identical to saved witness:', saved.read_bytes() == out.read_bytes())


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder', type=Path)
    p.add_argument('--width', type=int, default=500)
    p.add_argument('--seed', type=int, default=0)
    p.add_argument('--cap', type=int, default=14)
    a = p.parse_args()
    construct(a.folder, a.width, a.seed, a.cap)
