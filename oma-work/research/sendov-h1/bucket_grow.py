"""Grow a Bucket Half Lemma counterexample one point at a time.  Run from s3.

python bucket_grow.py witness.json [cap_seconds]

Keeps the witness fixed (its points in their linear order), inserts one new point at
each position, and asks bucketsat for a configuration that still fails the lemma.
Repeats from the first success.  This is a greedy probe, not an exhaustive search.
"""
import contextlib
import io
import json
import multiprocessing as mp
import sys

import bucketsat

_orig_encode = bucketsat.encode


def _solve(k, n, fixed, out):
    def enc(k_, n_):
        cl, pool, label = _orig_encode(k_, n_)
        cl.extend([label(p, q, d)] for p, q, d in fixed)
        return cl, pool, label
    bucketsat.encode = enc
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        bucketsat.search(k, n, False)
    lines = buf.getvalue().splitlines()
    out.put(json.loads(lines[-1]) if 'SAT' in lines and lines[-1].startswith('{') else None)


def extend(w, s, cap):
    k, n = w['K'], w['N']
    new = lambda i: i if i < s else i + 1
    fixed = [(new(p), new(q), d) for p, q, d in w['edges']]
    out = mp.Queue()
    proc = mp.Process(target=_solve, args=(k, n + 1, fixed, out))
    proc.start()
    proc.join(cap)
    if proc.is_alive():
        proc.terminate()
        return 'TIMEOUT'
    return out.get()


if __name__ == '__main__':
    w = json.load(open(sys.argv[1]))
    cap = float(sys.argv[2]) if len(sys.argv) > 2 else 120
    while True:
        grown = None
        for s in range(w['N'] + 1):
            r = extend(w, s, cap)
            print(f"N={w['N'] + 1} insert at {s}: "
                  f"{'TIMEOUT' if r == 'TIMEOUT' else ('SAT' if r else 'UNSAT')}", flush=True)
            if r and r != 'TIMEOUT':
                grown = r
                break
        if not grown:
            print(f"stopped: no one-point extension of the N={w['N']} witness fails the lemma "
                  f"(within the caps)", flush=True)
            break
        w = grown
        name = f"bucket_grow_{w['K']}_{w['N']}.json"
        json.dump(w, open(name, 'w'))
        print(f"grown to N={w['N']}, saved {name}", flush=True)
