"""Print a private review brief locally. No file writes or provider calls."""
import csv
from pathlib import Path


def brief(*codes):
    with Path(__file__).with_suffix('.csv').open(encoding='utf-8') as stream:
        rows = list(csv.DictReader(stream))
    catalog = {row['id']: row['review'] for row in rows}
    expected = [f'P{i:03}' for i in range(1, 101)]
    expected += [f'E{i:02}' for i in range(1, 21) if i != 7]
    if list(catalog) != expected or len(set(catalog.values())) != len(rows):
        raise ValueError('Review option inventory changed')
    if not codes or any(code not in catalog for code in codes):
        raise ValueError('Missing or unavailable review option')
    return '\n'.join([
        'Private AA1 review only. Preserve current owner, canon and gates. No external actions.',
        *(f'{code} {catalog[code]}' for code in dict.fromkeys(codes)),
        'Cite revision and evidence. Mark gaps unverified. Independent QC and Tee retain their roles.',
    ])

if __name__ == '__main__':
    import sys
    print(brief(*sys.argv[1:]))
