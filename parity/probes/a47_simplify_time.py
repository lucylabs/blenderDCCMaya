"""Simplify time rule: per swept key (anchor = Maya's previous kept key) tabulate boolean features vs Maya's
keep / drop and look for a consistent rule (p22)."""
import json, collections
C = [json.loads(l.split(' ', 1)[1]) for l in open('p22_simplify_rand.out')]
FPS = 24.0
tab = collections.defaultdict(collections.Counter)
examples = collections.defaultdict(list)
for c in C:
    if c['tto'] is None: continue
    t, v = c['t'], c['v']; tol = 0.001 if c['tol'] is None else c['tol']; Z = c['tto'] * FPS
    thr = tol * (max(v) - min(v)); kept = set(c['kept'])
    a = 0
    for j in range(1, len(t) - 1):
        b = j + 1
        l = v[a] + (v[b] - v[a]) * (t[j] - t[a]) / (t[b] - t[a])
        V = abs(v[j] - l) <= thr            # value says drop
        A = t[j] - t[a] < Z - 1e-9
        N = t[j + 1] - t[j] < Z - 1e-9
        L = j + 1 == len(t) - 1
        P = t[j] - t[j - 1] < Z - 1e-9
        key = (int(V), int(A), int(N), int(L), int(P))
        lab = 'keep' if j in kept else 'drop'
        tab[key][lab] += 1
        examples[(key, lab)].append((c['t'], c['v'], c['tol'], c['tto'], c['kept'], j))
        if j in kept: a = j
print('V A N L P : counts')
for k in sorted(tab): print(k, dict(tab[k]))
for lab in ('keep', 'drop'):
    print('---', lab)
    for e in examples[((0, 0, 1, 0, 1), lab)][:5]: print(e)
