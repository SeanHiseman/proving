# Build Lean chunk files that evaluate OEIS statements of shape `∀ n : ℕ, BODY` at small n with bounded inner quantifiers.
import json, re, sys, os
S, OUTD, CHUNK = sys.argv[1], sys.argv[2], int(sys.argv[3])
W = f'{S}/upwt/statements'
ids = json.load(open(f'{S}/sweep/oeis_evalable.json'))
if len(sys.argv) > 4: ids = ids[:int(sys.argv[4])]
N, B1, B2 = 60, 400, 40          # outer range; bound for a single inner binder; bound per binder when nested
QRE = r'([∃∀])\s*\(?((?:[^\s,:()]+\s+)*[^\s,:()]+)\s*:\s*(ℕ|ℤ)\)?\s*,\s*'
def bound_quants(body):
    # every inner ℕ/ℤ binder gets the same bound b, chosen so that b ** (number of binders) <= about 2e5
    nb = sum(len(m.group(2).split()) for m in re.finditer(QRE, body))
    b = max(6, min(B1, int(2e5 ** (1 / max(nb, 1)))))
    def rep(m):
        q, vs, ty = m.group(1), m.group(2).split(), m.group(3)
        if ty == 'ℤ': b2 = max(3, b // 2)
        else: b2 = b
        if ty == 'ℕ':
            return ''.join(f'{q} {v} < {b2}, ' for v in vs)
        return ''.join(f'{q} {v} ∈ Finset.Icc (-{b2} : ℤ) {b2}, ' for v in vs)
    return re.sub(QRE, rep, body)
made, skipped = [], []
chunks = []
for k in ids:
    src = open(f'{W}/{k}.lean', encoding='utf-8').read()
    src = re.sub(r'/-.*?-/', '', src, flags=re.S); src = re.sub(r'--[^\n]*', '', src)
    if re.search(r'^import (?!Mathlib)', src, re.M): skipped.append((k, 'import')); continue
    m = re.search(r'theorem main\s*:(.*?):=\s*by\s*sorry', src, re.S)
    if not m: skipped.append((k, 'main')); continue
    st = ' '.join(m.group(1).split())
    h = re.match(r'∀ (\w+) : ℕ, (.*)$', st)
    if not h: skipped.append((k, 'shape')); continue
    var, body = h.group(1), bound_quants(h.group(2))
    pre = src[:m.start()]
    pre = re.sub(r'^import .*\n', '', pre, flags=re.M)
    pre = re.sub(r'^\s*namespace\s+\S+\s*$', '', pre, flags=re.M)
    pre = re.sub(r'^\s*(open|set_option)[^\n]*$', lambda x: x.group(0), pre, flags=re.M)
    ns = 'E_' + re.sub(r'\W', '_', k)
    block = (f'namespace {ns}\n{pre.strip()}\n'
             f'#eval ("{k}", ((List.range {N}).filter fun {var} : ℕ => !decide ({body})).take 8)\n'
             f'end {ns}\n')
    chunks.append(block); made.append(k)
os.makedirs(OUTD, exist_ok=True)
for i in range(0, len(chunks), CHUNK):
    with open(f'{OUTD}/chunk_{i // CHUNK:03d}.lean', 'w', encoding='utf-8', newline='\n') as f:
        f.write('import Mathlib\nset_option maxRecDepth 100000\nset_option maxHeartbeats 2000000\n\n' + '\n'.join(chunks[i:i + CHUNK]))
json.dump({'made': made, 'skipped': skipped}, open(f'{OUTD}/manifest.json', 'w'))
print('made', len(made), 'skipped', len(skipped), 'chunks', -(-len(chunks) // CHUNK))
