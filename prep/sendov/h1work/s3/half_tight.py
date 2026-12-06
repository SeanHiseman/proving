"""ROUND10: exact max_J alpha on stored samples; are the ratio-1/2 cases below N = B Lemma-U cases?"""
import pickle
from half_blowup import full_dirs, alpha_all

for f, k in (("samp_7_8.pkl", 7), ("hard_7_8.pkl", 7), ("samp_9_16.pkl", 9)):
    rows = []
    for i, c in enumerate(pickle.load(open(f, "rb"))):
        n, d = full_dirs(c, k)
        a = max(v[0] for v in alpha_all(n, d, k, seconds=60).values())
        rows.append((a / n, len({v % k for v in d.values()}), i, n, a))
    tight = [r for r in rows if r[0] == 0.5]
    print(f, "configs", len(rows), "min ratio", min(rows)[0], "| ratio-1/2 cases:", len(tight),
          "| of those using every class:", sum(1 for r in tight if r[1] == k),
          "| (ratio, classes used, index, N, alpha):", tight)
