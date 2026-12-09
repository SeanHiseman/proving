"""Search for a counterexample to the Bucket Half Lemma. Run from s3.

python bucketsat.py K N [--plain]   (--plain tests the unrestricted Half Lemma)
python bucketsat.py --check-stored
"""
import argparse
from itertools import combinations
import json
from pathlib import Path
import sys

from pysat.solvers import Solver

from half_blowup import mis3, phi_map
sys.path.append(str(Path(__file__).resolve().parent.parent))
from lmodel import encode


def bad_partners(k, js):
    ph = phi_map(k, js)
    mod = 2 * (k - 2)
    return [[e for e in range(2 * k)
             if min((ph[d] - ph[e]) % mod, (ph[e] - ph[d]) % mod) > k - 4]
            for d in range(2 * k)]


def bad_terms(triple, rays, partners):
    i, j, h = triple
    for p, q, r in ((i, j, h), (j, h, i), (h, i, j)):
        other = rays[p, r]
        for d, lit in rays[p, q].items():
            for e in partners[d]:
                if e in other:
                    yield lit, other[e]


def minus_terms(k, n, c, p, rays):
    return [rays[p, q][d] for q in range(n) if q != p
            for d in (k + c - 1, k + c) if d in rays[p, q]]


def build(k, n, plain):
    clauses, pool, label = encode(k, n)
    pairs = list(combinations(range(n), 2))
    rays = {}
    for p, q in pairs:
        rays[p, q] = {d: label(p, q, d) for d in range(k)}
        rays[q, p] = {d + k: lit for d, lit in rays[p, q].items()}
    choices = (combinations(range(k), 2) if plain else
               [((c - 1) % k, c) for c in range(k)])
    subsets = list(combinations(range(n), (n + 1) // 2))
    conjunctions = {}
    for js in choices:
        partners = bad_partners(k, js)
        bad = {}
        for t in combinations(range(n), 3):
            witnesses = []
            for a, b in bad_terms(t, rays, partners):
                key = tuple(sorted((a, b)))
                if key not in conjunctions:
                    w = pool.id(('angle', key))
                    conjunctions[key] = w
                    clauses.extend(([-w, a], [-w, b]))
                witnesses.append(conjunctions[key])
            bad[t] = pool.id(('bad', js, t))
            clauses.append([-bad[t]] + witnesses)
        minus = []
        if not plain:
            for p in range(n):
                lit = pool.id(('minus', js[1], p))
                terms = minus_terms(k, n, js[1], p, rays)
                clauses.append([-lit] + terms)
                clauses.extend([lit, -a] for a in terms)
                minus.append(lit)
        for u in subsets:
            hits = [bad[t] for t in combinations(u, 3)]
            if plain:
                clauses.append(hits)
            else:
                clauses.append(hits + [minus[p] for p in u])
                clauses.append(hits + [-minus[p] for p in u])
    return clauses, pool, rays, pairs


def search(k, n, plain):
    clauses, pool, rays, pairs = build(k, n, plain)
    print(f'K={k} N={n} plain={plain} vars={pool.top} clauses={len(clauses)}', flush=True)
    with Solver(name='cadical195', bootstrap_with=clauses) as solver:
        del clauses
        if not solver.solve():
            print('UNSAT', flush=True)
            return
        model = set(solver.get_model())
        edges = [[p, q, next(d for d, lit in rays[p, q].items() if lit in model)]
                 for p, q in pairs]
        print('SAT', flush=True)
        print(json.dumps(dict(K=k, N=n, edges=edges)), flush=True)


def check_stored():
    # Ground the same bucket and bad-angle terms with singleton direction domains.
    # Optimizing the remaining point choices avoids listing C(40,20) subsets.
    data = {row['tag']: row for row in json.loads(Path('hl_data.json').read_text())}
    count = 0
    for row in json.loads(Path('hl_bucket.json').read_text()):
        k, n = row['K'], row['N']
        rays = {}
        for p, q, d in data[row['tag']]['edges']:
            rays[p, q] = {d: True}
            rays[q, p] = {(d + k) % (2 * k): True}
        for ref in row['classes']:
            c = ref['c']
            partners = bad_partners(k, ((c - 1) % k, c))
            minus = {p for p in range(n) if minus_terms(k, n, c, p, rays)}
            maxima = []
            for name, side in [('plus', sorted(set(range(n)) - minus)), ('minus', sorted(minus))]:
                bad = [t for t in combinations(range(len(side)), 3)
                       if any(bad_terms(tuple(side[i] for i in t), rays, partners))]
                alpha, status, _ = mis3(len(side), bad)
                assert status in ('OPTIMAL', 'TRIVIAL'), (row['tag'], c, name, status)
                assert (len(side), len(bad), len(side) - alpha) == (
                    ref[name], ref['flips_' + name], ref['tau_' + name]), (row['tag'], c, name)
                maxima.append(alpha)
            assert max(maxima) - (n + 1) // 2 == ref['margin']
            count += 1
        print(f"{row['tag']} agrees; {count} class margins so far", flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--check-stored']:
        check_stored()
    else:
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument('K', type=int)
        parser.add_argument('N', type=int)
        parser.add_argument('--plain', action='store_true')
        args = parser.parse_args()
        search(args.K, args.N, args.plain)
