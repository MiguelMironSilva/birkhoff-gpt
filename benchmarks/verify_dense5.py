"""Offline upper-bound checks for the ten dense order-five benchmark cases.

This also compares the construction lengths with the tracked bounds. A
matching construction does not independently establish the lower bound.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'benchmarks'


def validate(name, matrix, terms):
    if not isinstance(terms, list) or not 1 <= len(terms) <= 25:
        raise ValueError(f'{name}: wrong number of terms')
    for weight, assignment in terms:
        if type(weight) is not int or weight <= 0:
            raise ValueError(f'{name}: invalid weight')
        if (not isinstance(assignment, list) or any(type(c) is not int for c in assignment)
                or sorted(assignment) != list(range(5))):
            raise ValueError(f'{name}: invalid assignment')
    if sum(w for w, _ in terms) != 10000:
        raise ValueError(f'{name}: incorrect total')
    # Compute each target cell independently of the solver's checker.
    reconstructed = [[sum(w for w, p in terms if p[row] == col)
                      for col in range(5)] for row in range(5)]
    if reconstructed != matrix:
        raise ValueError(f'{name}: reconstructed matrix differs')


def main():
    data = json.loads((BASE/'dense5.json').read_text())
    with (BASE/'dashboard.csv').open() as stream:
        summary = {r['case']: r for r in csv.DictReader(stream)
                   if r['n'] == '5' and r['family'] == 'Dense'}
    with (BASE/'mip.csv').open() as stream:
        published = {r['case']: (int(r['lower']), int(r['upper'])) for r in csv.DictReader(stream)}
    if set(data) != set(summary) or len(data) != 10:
        raise ValueError('Expected exactly ten dense order-five cases')
    matched = 0
    for i in range(1, 11):
        name = f'B5_25_{i}'
        case = data[name]
        row = summary[name]
        if i in (1, 3, 4, 7, 8, 9):
            terms = case['published_witness']
            if published[name] != (len(terms), len(terms)) or row['project_lower']:
                raise ValueError(f'{name}: expected a published optimum')
            source = 'Schicker'
        else:
            if not row['project_lower'] or not row['project_upper']:
                raise ValueError(f'{name}: missing project bounds')
            folder = ROOT/f'problems/birkhoff-dense-5-{i}/data'
            instance = json.loads((folder/'instance.json').read_text())
            if instance['case'] != name or instance['matrix'] != case['matrix']:
                raise ValueError(f'{name}: different project input')
            terms = json.loads((folder/'witness.json').read_text())
            source = 'Project'
        validate(name, case['matrix'], terms)
        lower = int(row['project_lower'] or row['published_lower'])
        upper = int(row['project_upper'] or row['published_upper'])
        if upper != len(terms) or lower > upper:
            raise ValueError(f'{name}: lengths disagree with dashboard')
        matched += lower == upper
        print(f'{name:10s} {source:9s}  {len(terms)} exact terms, tracked lower bound {lower}')
    print(f'Checked 250 cells in 10 constructions. Matching bounds in {matched}/10 cases.')
    if matched != 10:
        raise SystemExit('Some lower bounds remain open.')


if __name__ == '__main__':
    main()
