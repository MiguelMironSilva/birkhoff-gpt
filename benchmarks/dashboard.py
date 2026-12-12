"""Generate a GitHub-readable index and CSV from fixed external and project data."""
from pathlib import Path
import csv
import io
import json
import sys
from collections import Counter
from itertools import groupby

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent


def read(name):
    with (BASE / name).open() as src:
        return {r['case']: (int(r['lower']), int(r['upper'])) for r in csv.DictReader(src)}


def interval(lo, hi):
    return str(lo) if lo == hi else f'{lo}–{hi}'


def records():
    ref = read('table8.csv')
    mip = read('mip.csv')
    project = json.loads((BASE/'project.json').read_text())
    site = json.loads((BASE/'site.json').read_text())
    assert len(ref) == 375 and set(mip) <= ref.keys() and set(project) <= ref.keys()
    seen = set()
    for name, (lo, hi) in ref.items():
        size, terms, number = map(int, name[1:].split('_'))
        family = 'Dense' if terms == size**2 else 'Sparse'
        assert terms in (size, size**2)
        slug = f'birkhoff-{family.lower()}-{size}-{number}'
        url = ''
        if slug in site:
            url = 'https://solveopenproblems.com/p/'+slug
            seen.add(slug)
        mlo, mhi = mip.get(name, (lo, hi))
        lower, upper = max(lo, mlo), min(hi, mhi)
        local = project.get(name)
        if local:
            assert (ROOT / local['evidence']).is_file()
            assert lower <= local['lower'] <= local['upper'] <= upper
        assert 0 < lower <= upper
        yield dict(case=name, family=family, n=size, table8_lower=lo, table8_upper=hi,
                   published_lower=lower, published_upper=upper,
                   site_best=site.get(slug,''), project_lower=local['lower'] if local else '',
                   project_upper=local['upper'] if local else '',
                   verification=local['status'] if local else ('Published optimum' if lower==upper else 'Unexamined'),
                   evidence=local['evidence'] if local else '', challenge=url)
    assert seen==set(site)


def table(rows, prefix):
    lines = ['| Case | Published bounds | Site best | Project bounds | Verification |',
             '|---|---:|---:|---:|---|']
    for r in rows:
        name = r['case']
        if r['challenge']:
            name = f"[{name}]({r['challenge']})"
        status = r['verification']
        project = '—'
        if r['evidence']:
            status = f"[{status}]({prefix}{r['evidence']})"
            project = interval(r['project_lower'],r['project_upper'])
        pub = interval(r['published_lower'],r['published_upper'])
        lines.append(f"| {name} | {pub} | {r['site_best'] or '—'} | {project} | {status} |")
    return '\n'.join(lines)


def generate():
    rows = list(records())
    fmt = io.StringIO()
    writer = csv.DictWriter(fmt, fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    yield BASE/'dashboard.csv',fmt.getvalue()
    published = sum(r['published_lower']==r['published_upper'] for r in rows)
    results = sum(r['project_lower']!='' and r['project_lower']==r['project_upper'] for r in rows)
    assert not any(r['project_lower']!='' and r['published_lower']==r['published_upper'] for r in rows)
    active = [r for r in rows if r['challenge']]
    unresolved = [r for r in rows if r['published_lower']<r['published_upper']
                  and (r['project_lower']=='' or r['project_lower']<r['project_upper'])]
    gaps = Counter((r['family'], r['n']) for r in unresolved)
    listed = Counter((r['family'], r['n']) for r in unresolved if r['challenge'])
    remaining = ['| Family | Size | Remaining gaps | Also on site |',
                 '|---|---:|---:|---:|']
    for family, n in sorted(gaps):
        anchor = family.lower()+'-'+str(n)+'--'+str(n)
        remaining.append(f'| {family} | [{n} × {n}](#{anchor}) | {gaps[family, n]} | {listed[family, n]} |')
    remaining.append(f'| **Total** | | **{len(unresolved)}** | **{sum(listed.values())}** |')
    title = ['# Birkhoff benchmark dashboard',
             f'**{len(rows)} instances** · {published} with matching published bounds · {results} closed here · {len(rows)-published-results} remaining gaps',
             '[Challenge subset](benchmarks/challenges.md) · [Download CSV](benchmarks/dashboard.csv) · [Sources and definitions](benchmarks/README.md)',
             'Snapshot of 12 December 2026. Bounds are inclusive. A single value indicates matching bounds. A dash means no entry for that source. Linked case names open the challenge. Project results link to the evidence.',
             '## Project results', table([r for r in rows if r['evidence']], ''),
             '## Remaining gaps', 'Only sizes with an open interval in the tracked sources appear here. The site subset is included in the benchmark total.',
             '\n'.join(remaining)]
    for family in ['Dense','Sparse']:
        group = [r for r in rows if r['family']==family]
        title.append(f'## {family} matrices')
        for n, items in groupby(group,lambda x:x['n']):
            title += [f'### {family} {n} × {n}', table(items,'')]
    yield ROOT/'DASHBOARD.md','\n\n'.join(title)+'\n'
    yield BASE/'challenges.md',f"""# {len(active)} Birkhoff challenges

[All 375 benchmarks](../DASHBOARD.md) · [Sources and definitions](README.md)

Bounds refer to positive integer weights. Published optima incorporate Schicker's results on dense 5 × 5 cases. A site score verifies a construction only.

## Remaining gaps

{table([r for r in unresolved if r['challenge']], '../')}

## Matching bounds

{table([r for r in active if r not in unresolved], '../')}
"""


if __name__=='__main__':
    for path, body in generate():
        if '--check' in sys.argv:
            if path.read_text()!=body:
                sys.exit('Stale dashboard file '+str(path))
        else:
            path.write_text(body)
