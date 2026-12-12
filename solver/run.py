"""Run, resume or inspect an exact projection experiment. One instance per run."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from itertools import chain
from threading import Event
from check import check
from count import count

ROOT = Path(__file__).resolve().parents[1]
FLAGS = ['-std=c++20', '-O3', '-march=native']
ENGINES = ['search', 'audit']


def digest(x):
    return hashlib.sha256(x).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_case(folder):
    config = json.loads((folder / 'plan.json').read_text())
    data = json.loads((folder / 'data/instance.json').read_text())
    matrix = data['matrix']
    require(len(matrix) == 5 and all(len(r) == 5 for r in matrix), 'Expected 5 by 5')
    require(config['case'] == data['case'], 'Unexpected input identifier')
    require(all(type(config[k]) is int for k in ('terms','parts')), 'Expected integer counts')
    require(10 <= config['terms'] <= 13 and 1 <= config['parts'] <= 65536, 'Unsupported plan')
    require(config['terms'] <= data['scale'] <= 10000, 'Unsupported scale')
    for line in [*matrix, *zip(*matrix)]:
        require(all(type(x) is int and x > 0 for x in line) and sum(line) == data['scale'], 'Invalid margin')
    for key in ('rows', 'columns'):
        require(sorted(config[key]) == list(range(5)), 'Invalid line order')
    return config, matrix


def inputs(config, matrix, engine):
    if engine == 'search':
        order = config['columns']
        lines = [list(zip(*matrix))[j] for j in order]
        args = [''.join(map(str, order))]
    else:
        # The audit fills internal rows in order 0,1,4,2,3.
        lines = [matrix[config['rows'][j]] for j in (0,1,3,4,2)]
        args = []
    return lines, args


def parse(engine, result, part, parts, matrix):
    out, err = result.stdout.strip(), result.stderr.strip()
    if engine == 'search':
        if out:
            if 'UNRESOLVED' in out:
                raise RuntimeError('Underdetermined system. Inspect the saved output.')
            require(check(json.loads(out), matrix) > 0, 'Invalid candidate')
            raise RuntimeError('Valid construction found. Inspect the saved output.')
        p = err.split()
        require(len(p)==25 and p[:3]==['part', f'{part}/{parts}', 'supports']
                and p[4]=='graphs' and p[6]=='nodes' and p[17::2]==['leaves','positive','unresolved','cpu'],
                'Unexpected search format')
        require(int(p[22])==0 and p[5]==p[7], 'Incomplete enumeration')
        return [int(p[i]) for i in (3,5,18,20)]
    else:
        require(not err, 'Audit diagnostic')
        p = list(map(int, out.split()))
        require(len(p)==6 and p[:2]==[part,parts], 'Unexpected audit format')
        return p[2:]


def atomic(path, text):
    with tempfile.NamedTemporaryFile(mode='w', dir=path.parent, delete=False) as f:
        f.write(text)
    os.replace(f.name, path)


def run(folder, engine, mode, base, jobs, terms=None):
    plan, matrix = read_case(folder)
    if terms is not None:
        require(10 <= terms <= min(13, sum(matrix[0])), 'Unsupported term count')
        plan = dict(plan, terms=terms)
    k, parts = plan['terms'], plan['parts']
    source = ROOT / 'solver' / (engine + '.cpp')
    flags = FLAGS + [f'-DTERMS={k}']
    if engine == 'audit':
        flags += ['-fsanitize=signed-integer-overflow', '-fno-sanitize-recover=all']
    lines, args = inputs(plan, matrix, engine)
    key = digest(json.dumps([plan, matrix, engine, flags, digest(source.read_bytes()),
                             lines, args], sort_keys=True).encode())
    folder_out = base / engine
    folder_out.mkdir(parents=True, exist_ok=True)
    manifest = folder_out / 'manifest.json'
    metadata = {'case': plan['case'], 'engine': engine, 'terms': k,
                'source_sha256': digest(source.read_bytes()), 'run_sha256': key,
                'columns_or_rows': plan['columns' if engine == 'search' else 'rows'],
                'parts': parts, 'flags': flags}
    if manifest.exists():
        require(json.loads(manifest.read_text()) == metadata, 'Checkpoint mismatch. Use a fresh directory.')
    else:
        require(mode != 'report' and not any(folder_out.iterdir()), 'Missing manifest')
        atomic(manifest, json.dumps(metadata, indent=2)+'\n')
    supports, expected = count(lines[0], lines[1], k, engine, parts)
    print('Expected', supports, 'supports and', sum(expected), 'multigraphs')
    require(not list(folder_out.glob('stop-*')), 'Review the saved stop condition before resuming')
    tsv = folder_out / 'counts.tsv'
    records = {}
    if tsv.exists():
        for row in tsv.read_text().splitlines()[1:]:
            i, ns, graphs, tested, fixed = map(int, row.split())
            require(i not in records and 0 <= i < parts and ns==supports
                    and graphs==expected[i] and tested>=fixed>=0, 'Invalid part')
            records[i] = [ns, graphs, tested, fixed]
    pending = [i for i in range(parts) if i not in records]
    if pending and mode != 'report':
        binpath = ROOT / 'build' / (engine+'-'+key[:16])
        binpath.parent.mkdir(exist_ok=True)
        subprocess.run(['g++', *flags, str(source), '-o', str(binpath)], check=True)
        stopped = Event()

        def work(i):
            if stopped.is_set():
                raise RuntimeError('A different part stopped. Inspect its output.')
            cmd = [str(binpath), str(i), str(parts), *args]
            r = subprocess.run(cmd, input=' '.join(map(str, chain.from_iterable(lines))), text=True,
                               capture_output=True)
            try:
                r.check_returncode()
                row = parse(engine, r, i, parts, matrix)
                require(row[:2] == [supports, expected[i]], 'Wrong number of graphs')
                return i, row
            except Exception:
                stopped.set()
                atomic(folder_out / f'stop-{i}.txt', r.stdout + '\n' + r.stderr)
                raise
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            for i, row in pool.map(work, pending):
                records[i] = row
                body = 'part\tsupports\tgraphs\tlast_equations\tfixed_weight_checks\n'
                body += ''.join('\t'.join(map(str, [j, *records[j]]))+'\n' for j in sorted(records))
                atomic(tsv, body)
                print(engine, len(records), '/', parts, flush=True)
    totals = [sum(r[i] for r in records.values()) for i in (1,2,3)]
    print(plan['case'], engine, f'{len(records)}/{parts}', 'graphs, equations, checks', totals, flush=True)
    require(len(records)==parts and totals[0]==sum(expected) and not list(folder_out.glob('stop-*')),
            'Sweep incomplete or flagged for review')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('problem', type=Path)
    cli.add_argument('mode', choices=['resume','report','replay'])
    cli.add_argument('--engine', choices=ENGINES+['both'], default='both')
    cli.add_argument('--jobs', type=int, default=2)
    cli.add_argument('--output', type=Path, help='Use a specific checkpoint directory for resume or report')
    cli.add_argument('--terms', type=int, choices=range(10,14),
                     help='Override the plan count and use checkpoints-K for that sweep')
    opt = cli.parse_args()
    folder = opt.problem.resolve()
    checkpoint_dir = 'checkpoints' if opt.terms is None else f'checkpoints-{opt.terms}'
    base = opt.output or folder / checkpoint_dir
    if opt.output and opt.mode=='replay':
        cli.error('Use resume for an explicit checkpoint directory')
    if opt.mode == 'replay':
        (ROOT/'build').mkdir(exist_ok=True)
        base = Path(tempfile.mkdtemp(prefix='replay-', dir=ROOT/'build'))
        print('Fresh replay', base, flush=True)
    for e in (ENGINES if opt.engine=='both' else [opt.engine]):
        run(folder, e, opt.mode, base, opt.jobs, opt.terms)
