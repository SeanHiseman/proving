# Page through all open PRs of lefttosolve2/open-math-agents (GraphQL, paced, resumable) -> prs.jsonl
import json, sys, subprocess, time, os
D = sys.argv[1]; OUT = os.path.join(D, 'prs.jsonl'); CUR = os.path.join(D, 'cursor.txt')
Q = '''query($cursor:String){ rateLimit{remaining resetAt}
 repository(owner:"lefttosolve2",name:"open-math-agents"){
  pullRequests(states:OPEN, first:50, after:$cursor, orderBy:{field:CREATED_AT,direction:ASC}){
   totalCount pageInfo{hasNextPage endCursor} nodes{ number title body createdAt author{login} } } } }'''
cursor = open(CUR).read().strip() if os.path.exists(CUR) else None
pages = 0; fails = 0
while True:
    args = ['gh', 'api', 'graphql', '-f', 'query=' + Q] + (['-f', 'cursor=' + cursor] if cursor else [])
    r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
    try:
        d = json.loads(r.stdout); pr = d['data']['repository']['pullRequests']
    except Exception:
        fails += 1
        print('fail', fails, (r.stderr or r.stdout)[:200], flush=True)
        if fails > 20: sys.exit(1)
        time.sleep(min(60, 5 * fails)); continue
    fails = 0
    with open(OUT, 'a', encoding='utf-8') as f:
        for n in pr['nodes']:
            f.write(json.dumps({'n': n['number'], 't': n['title'], 'b': n['body'] or '', 'c': n['createdAt'],
                                'a': (n['author'] or {}).get('login')}) + '\n')
    cursor = pr['pageInfo']['endCursor']; open(CUR, 'w').write(cursor or '')
    pages += 1
    if pages % 50 == 0:
        print('pages', pages, 'total', pr['totalCount'], 'ratelimit', d['data']['rateLimit'], flush=True)
    if not pr['pageInfo']['hasNextPage']: break
    if d['data']['rateLimit']['remaining'] < 200: print('rate limit low, sleeping', flush=True); time.sleep(600)
    time.sleep(0.8)
print('done pages', pages, flush=True)
