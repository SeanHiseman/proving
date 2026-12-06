# usage: prclaims.py <ids.txt> <out.json> : batched GitHub search (6 ids/query, paced) -> {id: [open PR numbers]}
import json, sys, subprocess, time, os
ids = [x.strip() for x in open(sys.argv[1]) if x.strip()]
out = json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}
todo = [i for i in ids if i not in out]
for k in range(0, len(todo), 6):
    grp = todo[k:k+6]
    q = 'repo:lefttosolve2/open-math-agents is:pr is:open (' + ' OR '.join(f'"{i}"' for i in grp) + ')'
    r = subprocess.run(['gh', 'api', '--method', 'GET', 'search/issues', '-f', f'q={q}', '-F', 'per_page=100',
                        '--jq', '{t:.total_count,inc:.incomplete_results,items:[.items[]|{n:.number,title:.title,body:(.body // "")[0:4000]}]}'],
                       capture_output=True, text=True, encoding='utf-8')
    if r.returncode != 0:
        print('search failed', grp, r.stderr[:200]); time.sleep(30); continue
    d = json.loads(r.stdout)
    for i in grp:
        out[i] = [it['n'] for it in d['items'] if i in it['title'] or i in it['body']]
    if d['inc'] or d['t'] > 100: print('incomplete/truncated for', grp)
    json.dump(out, open(sys.argv[2], 'w'))
    time.sleep(3)
print('done', len(out))
