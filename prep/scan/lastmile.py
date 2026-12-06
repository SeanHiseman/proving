import json, os, re, sys
from functools import lru_cache
sys.setrecursionlimit(100000)
S = sys.argv[1]; WT = sys.argv[2]; CAT = sys.argv[3]
proofs = set(open(f'{S}/data/upstream_proofs.txt', encoding='utf-8').read().split())
reds = open(f'{S}/data/upstream_reductions.txt', encoding='utf-8').read().split()
solved = {x['problem_id']: x['outcome'] for x in json.load(open(f'{S}/data/solved.json', encoding='utf-8'))['solved']}
cat = {p['id']: p for p in json.load(open(CAT, encoding='utf-8'))['problems']}
hyps = {}
for r in reds:
    fn = f'{WT}/reductions/{r}.lean'
    if not os.path.exists(fn): hyps[r] = None; continue
    src = open(fn, encoding='utf-8', errors='replace').read()
    hyps[r] = sorted(set(int(k) for k in re.findall(r'^\s*def H(\d+)\b', src, re.M)))
reds_of = {}
for r in reds:
    m = re.match(r'^(.*)\.R\d+$', r)
    if m: reds_of.setdefault(m.group(1), []).append(r)
@lru_cache(None)
def closed(x):  # problem or step id
    if x in proofs or solved.get(x) in ('open','known','warmup','step','pending'): return True
    return any(rclosed(r) for r in reds_of.get(x, []))
@lru_cache(None)
def rclosed(r):
    hs = hyps.get(r)
    if not hs: return False
    return all(closed(f'{r}.H{k}') for k in hs)
# open leaf steps: not closed, no reductions of their own
# For each leaf, does closing it close the root? Walk up: leaf -> reduction r -> all other H closed? -> parent x closed?
def root_of(r):
    m = re.match(r'^(.*?)\.R\d+(\.|$)', r); return m.group(1) if m else r
res = []
for r, hs in hyps.items():
    if not hs: continue
    for k in hs:
        sid = f'{r}.H{k}'
        if closed(sid) or reds_of.get(sid): continue
        # walk up
        cur_r, cur_step, ok = r, sid, True
        while True:
            others = [f'{cur_r}.H{j}' for j in hyps[cur_r] if f'{cur_r}.H{j}' != cur_step]
            if not all(closed(o) for o in others): ok = False; break
            m = re.match(r'^(.*)\.R\d+$', cur_r); parent = m.group(1)
            if closed(parent): ok = False; break  # parent already closed some other way
            pm = re.match(r'^(.*)\.R\d+$', parent)
            if not re.search(r'\.R\d+\.H\d+$', parent): break  # parent is the root
            cur_step = parent; cur_r = re.match(r'^(.*)\.H\d+$', parent).group(1)
        if ok:
            root = root_of(r)
            res.append((cat.get(root, {}).get('kind', '?'), cat.get(root, {}).get('difficulty', '?'), sid))
res.sort()
print(len(res))
for x in res: print(*x)
