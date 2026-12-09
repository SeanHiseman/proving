"""Bucket Half Lemma on the circulant D(K) configurations (i -> i+1..i+m, direction 2i). Run from s3."""
import sys
sys.path.insert(0, '.')
from half_blowup import check_all
from bucket_lift import report
for K in (5, 7, 9, 11, 13, 15):
    m = (K - 1) // 2
    D = {}
    for i in range(K):
        for h in range(1, m + 1):
            j = (i + h) % K
            D[i, j] = (2 * i) % (2 * K)
            D[j, i] = (2 * i + K) % (2 * K)
    assert check_all(K, D, K) is None, K
    report(f'cyclic{K}', K, D, K)
