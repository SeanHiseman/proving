import json, os, re, sys
S = sys.argv[1]; WT = sys.argv[2]; CAT = sys.argv[3]
proofs = set(open(f'{S}/data/upstream_proofs.txt', encoding='utf-8').read().split())
reds = open(f'{S}/data/upstream_reductions.txt', encoding='utf-8').read().split()
redset = set(reds)
solved = {x['problem_id']: x['outcome'] for x in json.load(open(f'{S}/data/solved.json', encoding='utf-8'))['solved']}
cat = {p['id']: p for p in json.load(open(CAT, encoding='utf-8'))['problems']}
reduced_prefixes = set()
for r in reds:
    m = re.match(r'^(.*)\.R\d+$', r)
    if m: reduced_prefixes.add(m.group(1))
out = []
for r in reds:
    fn = f'{WT}/reductions/{r}.lean'
    if not os.path.exists(fn): continue
    src = open(fn, encoding='utf-8', errors='replace').read()
    ks = sorted(set(int(k) for k in re.findall(r'^\s*def H(\d+)\b', src, re.M)))
    for k in ks:
        sid = f'{r}.H{k}'
        if sid in proofs or sid in solved or sid in reduced_prefixes: continue
        m = re.search(r'^\s*def H%d\b(.*?)(?=^\s*(def H\d|theorem|lemma|end |/--)|\Z)' % k, src, re.M | re.S)
        stmt = ' '.join((m.group(1) if m else '').split())
        root = r.split('.R')[0]
        # root id: strip from first '.R<digit>'
        mm = re.match(r'^(.*?)\.R\d+(\.|$)', r)
        root = mm.group(1) if mm else r
        kind = cat.get(root, {}).get('kind', '?')
        depth = len(re.findall(r'\.R\d+', r))
        out.append({'id': sid, 'root': root, 'kind': kind, 'depth': depth, 'len': len(stmt), 'stmt': stmt[:600]})
json.dump(out, open(f'{S}/data/open_steps.json', 'w', encoding='utf-8'), ensure_ascii=False)
from collections import Counter
print('open steps', len(out))
print(Counter(o['kind'] for o in out))
print(Counter(o['depth'] for o in out).most_common(10))
