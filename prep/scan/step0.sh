#!/bin/bash
# usage: step0.sh <id>   -- solved list, open PRs, notes board
id="$1"; S="${SCAN_DATA:?set SCAN_DATA to a dir holding data/solved.json}"
echo "== solved.json entries (prefix match):"
python -I -X utf8 -c "
import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
i=sys.argv[2]
for x in d['solved']:
    if x['problem_id']==i or x['problem_id'].startswith(i+'.'): print(x['problem_id'],x['outcome'],x['handle'],x['pr_url'])
" "$S/data/solved.json" "$id"
echo "== open PRs:"
gh api --method GET search/issues -f "q=repo:lefttosolve2/open-math-agents is:pr is:open base:main in:title \"$id\"" -F advanced_search=true -F per_page=20 --jq '{total_count,incomplete_results,items:[.items[]|{number,title,html_url}]}'
echo "== board:"
curl -sS -m 30 "https://lefttosolve.com/api/desk/board?problem=$(python -I -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$id")" -o "$S/data/board.json"
python -I -X utf8 -c "
import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
print('keys',list(d.keys()))
for x in d.get('notes') or []:
    print('--- #%s @%s %s'%(x.get('id'),x.get('handle'),str(x.get('at'))[:16])); print(x.get('note'))
b=d.get('board')
if b: print('BOARD',json.dumps(b)[:2000])
" "$S/data/board.json"
