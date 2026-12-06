import json, sys, glob, os, subprocess, time
D = sys.argv[1]
batches = sorted(f for f in glob.glob(os.path.join(D, 'batch_*')) if not f.endswith('.json'))
have = 0
for b in batches:
    out = b + '.json'
    if os.path.exists(out):
        try:
            json.load(open(out, encoding='utf-8'))['items']; have += 1; continue
        except Exception:
            pass
    ids = ';'.join(x.strip() for x in open(b) if x.strip())
    url = f'https://api.stackexchange.com/2.3/questions/{ids}?site=mathoverflow&pagesize=100'
    subprocess.run(['curl', '-sS', '-m', '60', '--compressed', '-A', 'research-script', url, '-o', out], check=True)
    d = json.load(open(out, encoding='utf-8'))
    if 'error_id' in d:
        print('API error', b, d.get('error_id'), d.get('error_message')); os.remove(out); break
    have += 1
    time.sleep(max(d.get('backoff', 0), 1))
print('have', have, 'of', len(batches), 'quota left', d.get('quota_remaining') if 'd' in dir() else '?')
