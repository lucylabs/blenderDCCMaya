"""Simplify model (p19-p22): forward sweep from the last kept key a; key j is dropped when
  (value) |v_j - line(a, j+1)(t_j)| <= tol * (value range of the curve), or
  (time)  t_{j+1} - t_j < tto * fps  and  t_j - t_{a+1} < tto * fps (the run of keys after a is still short).
Default tol 0.001? (scored), default tto 0."""
import json
C = [json.loads(l.split(' ', 1)[1]) for l in open('p22_simplify_rand.out')]
def simplify(t, v, tol, tto, fps=24.0, run_from='first'):
    n = len(t); thr = tol * (max(v) - min(v)); Z = tto * fps
    keep = [0]; a = 0
    for j in range(1, n - 1):
        b = j + 1
        l = v[a] + (v[b] - v[a]) * (t[j] - t[a]) / (t[b] - t[a])
        drop = abs(v[j] - l) <= thr
        if not drop and t[b] - t[j] < Z - 1e-9:
            start = t[a + 1] if run_from == 'first' else t[a]
            drop = t[j] - start < Z - 1e-9
        if not drop:
            keep.append(j); a = j
    keep.append(n - 1)
    return keep
if __name__ == '__main__':
    for dtol in (0.01, 0.001):
        for rf in ('first', 'anchor'):
            bad = [c for c in C if simplify(c['t'], c['v'], dtol if c['tol'] is None else c['tol'], 0.0 if c['tto'] is None else c['tto'], run_from=rf) != c['kept']]
            print(dtol, rf, 'mismatch', len(bad), '/', len(C))
            for c in bad[:3]: print('   ', c, simplify(c['t'], c['v'], dtol if c['tol'] is None else c['tol'], 0.0 if c['tto'] is None else c['tto'], run_from=rf))
print('--- streak variant: the time-drop run restarts after a value drop / keep')
def simplify2(t, v, tol, tto, fps=24.0, reset_on_value=True):
    n = len(t); thr = tol * (max(v) - min(v)); Z = tto * fps
    keep = [0]; a = 0; start = None
    for j in range(1, n - 1):
        b = j + 1
        l = v[a] + (v[b] - v[a]) * (t[j] - t[a]) / (t[b] - t[a])
        if abs(v[j] - l) <= thr:
            if reset_on_value: start = None
            continue
        if t[b] - t[j] < Z - 1e-9:
            if start is None: start = t[j]
            if t[j] - start < Z - 1e-9:
                continue
        keep.append(j); a = j; start = None
    keep.append(n - 1)
    return keep
for r in (True, False):
    bad = [c for c in C if simplify2(c['t'], c['v'], 0.001 if c['tol'] is None else c['tol'], 0.0 if c['tto'] is None else c['tto'], reset_on_value=r) != c['kept']]
    print(r, 'mismatch', len(bad))
    for c in bad[:6]: print('   ', c, simplify2(c['t'], c['v'], 0.001 if c['tol'] is None else c['tol'], 0.0 if c['tto'] is None else c['tto'], reset_on_value=r))
print('--- chain variant: run = keys after the anchor linked by gaps < tto')
def simplify3(t, v, tol, tto, fps=24.0, bound='anchor'):
    n = len(t); thr = tol * (max(v) - min(v)); Z = tto * fps
    keep = [0]; a = 0
    for j in range(1, n - 1):
        b = j + 1
        l = v[a] + (v[b] - v[a]) * (t[j] - t[a]) / (t[b] - t[a])
        if abs(v[j] - l) <= thr:
            continue
        if t[b] - t[j] < Z - 1e-9:
            k = j
            lo = a + 1 if bound == 'anchor' else 1
            while k > lo and t[k] - t[k - 1] < Z - 1e-9: k -= 1
            if t[j] - t[k] < Z - 1e-9:
                continue
        keep.append(j); a = j
    keep.append(n - 1)
    return keep
for bd in ('anchor', 'none'):
    bad = [c for c in C if simplify3(c['t'], c['v'], 0.001 if c['tol'] is None else c['tol'], 0.0 if c['tto'] is None else c['tto'], bound=bd) != c['kept']]
    print(bd, 'mismatch', len(bad))
    for c in bad[:6]: print('   ', c, simplify3(c['t'], c['v'], 0.001 if c['tol'] is None else c['tol'], 0.0 if c['tto'] is None else c['tto'], bound=bd))
print('--- p19 / p21 checks with simplify3 (default tol 0.001, tto 0)')
P = {}
for l in open('p19_simplify.out'):
    k, j = l.split(' ', 1); P[k] = json.loads(j)
import math
noisy = [0, 0.4, 1.1, 1.3, 2.2, 2.0, 3.1, 3.4, 4.6, 4.2, 5.0, 5.3, 6.4, 6.1, 7.0, 7.6, 8.2, 8.0, 9.1, 9.5]
bump = [t * 0.5 + (2.0 if t == 10 else 0.0) for t in range(1, 21)]
ins = {'noisy': noisy, 'bump': bump, 'line': [t * 0.5 for t in range(1, 21)], 'sine': [math.sin(i * 0.4) for i in range(20)],
       'flat': [1.0] * 10, 'imp': [0.0] * 10 + [1.0] + [0.0] * 10}
for k, d in P.items():
    base = k.split('_')[0]; kw = {'tol': 0.001, 'tto': 0.0}
    for part in k.split('_')[1:]:
        if part.startswith('tol'): kw['tol'] = float(part[3:]) if part != 'tol01' else 0.1
        if part.startswith('tt') and not part.startswith('tol'): kw['tto'] = {'tt05': 0.05}.get(part, None) or float(part[2:])
    if k == 'sine_tol001': kw['tol'] = 0.001
    v = ins[base]; t = list(range(1, len(v) + 1))
    r = [t[i] for i in simplify3(t, v, kw['tol'], kw['tto'])]
    print(k, kw, 'OK' if r == d['t'] else ('MISMATCH maya %s ours %s' % (d['t'], r)))
print('--- run start = last value-dropped key since the anchor, else the key after the anchor (+ chain breaks)')
def simplify4(t, v, tol, tto, fps=24.0, chain=True):
    n = len(t); thr = tol * (max(v) - min(v)); Z = tto * fps
    keep = [0]; a = 0; start = None
    for j in range(1, n - 1):
        b = j + 1
        l = v[a] + (v[b] - v[a]) * (t[j] - t[a]) / (t[b] - t[a])
        if abs(v[j] - l) <= thr:
            start = t[j]
            continue
        if chain and j > a + 1 and t[j] - t[j - 1] >= Z - 1e-9:
            start = t[j]
        s = t[a + 1] if start is None else start
        if t[b] - t[j] < Z - 1e-9 and t[j] - s < Z - 1e-9:
            continue
        keep.append(j); a = j; start = None
    keep.append(n - 1)
    return keep
allc = [(c['t'], c['v'], 0.001 if c['tol'] is None else c['tol'], 0.0 if c['tto'] is None else c['tto'], c['kept']) for c in C]
allc.append((list(range(1, 21)), bump, 0.001, 0.05, [0, 9, 12, 19]))
for ch in (True, False):
    bad = [x for x in allc if simplify4(*x[:4], chain=ch) != x[4]]
    print('chain', ch, 'mismatch', len(bad), '/', len(allc))
    for x in bad[:4]: print('   ', x, simplify4(*x[:4], chain=ch))
