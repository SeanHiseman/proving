"""Positive control for bucket_grow.py: delete a point of the K=9 witness and re-insert it. Run from s3."""
import json, sys
sys.path.insert(0, '.')
from bucket_grow import extend
if __name__ == '__main__':
    w = json.load(open('bucket_cex_9_11.json'))
    for s0 in (0, 5, 10):
        old = lambda i: i if i < s0 else i + 1          # 10-point index -> 11-point index
        back = {old(i): i for i in range(10)}
        w10 = dict(K=9, N=10, edges=[[back[p], back[q], d] for p, q, d in w['edges'] if s0 not in (p, q)])
        r = extend(w10, s0, 120)
        print('delete', s0, 'reinsert at', s0, '->', 'SAT' if r and r != 'TIMEOUT' else r, flush=True)
