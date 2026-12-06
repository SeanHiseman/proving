"""ROUND10: how many tested blow-ups use every line class?  (Lemma U: an unused class => Half Lemma.)"""
import json, pickle, random
from collections import Counter
from half_blowup import blowup, full_dirs
from half_scan import decode_edges
from half_search import sub_conf, weights

def used(N, D, k):
    return len({v % k for v in D.values()})

if __name__ == "__main__":
    out = Counter()
    for f in ("deletion_examples.json", "deletion_extended.json"):
        for e in json.load(open(f)):
            c = decode_edges(e["n"], e["edges"]); k = e["K"]
            N, D, _ = blowup(c, k); out["witness canonical", used(N, D, k) == k] += 1
            rng = random.Random(1)
            for _ in range(20):
                N, D, _ = blowup(c, k, rng=rng); out["witness random-level", used(N, D, k) == k] += 1
    rng = random.Random(5)
    for f, k in (("confs_9_20.pkl", 9), ("confs_11_40.pkl", 11)):
        confs = pickle.load(open(f, "rb")); done = 0
        while done < 200:
            c = rng.choice(confs); n = 1 + max(max(e) for e in c)
            keep = sorted(rng.sample(range(n), rng.randint(4, min(n - 1, 16)))); sc = sub_conf(c, keep)
            if sum(weights(sc, k)) == len(keep): continue
            done += 1
            N, D, _ = blowup(sc, k); out[f"sub-skeleton K={k} canonical", used(N, D, k) == k] += 1
            N, D, _ = blowup(sc, k, rng=rng); out[f"sub-skeleton K={k} random-level", used(N, D, k) == k] += 1
    for key in sorted(out): print(key, out[key])
