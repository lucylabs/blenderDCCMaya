"""Hypotheses for Maya's filterCurve -f simplify, scored on the p22 random cases (+ p19 / p21)."""
import json, itertools
C = [json.loads(l.split(' ', 1)[1]) for l in open('p22_simplify_rand.out')]
FPS = 24.0
def dp(t, v, tol, tto, zone_mult=1.0, pick='best_eligible', dev='line', rel='range', orig_gap=False, strict=False):
    rng = max(v) - min(v)
    Z = tto * FPS * zone_mult
    keep = {0, len(t) - 1}
    def rec(a, b):
        cands = []
        for i in range(a + 1, b):
            if dev == 'line':
                l = v[a] + (v[b] - v[a]) * (t[i] - t[a]) / (t[b] - t[a]); d = abs(v[i] - l)
            cands.append((d, i))
        if not cands: return
        cands.sort(reverse=True)
        thr = tol * (rng if rel == 'range' else abs(v[b] - v[a]))
        for d, i in cands:
            if d <= thr and not (strict and d == 0): return
            ok = (t[i] - t[a] >= Z - 1e-9 and t[b] - t[i] >= Z - 1e-9)
            if orig_gap: ok = ok and (i + 1 >= len(t) or t[i + 1] - t[i] >= Z - 1e-9)
            if ok:
                keep.add(i); rec(a, i); rec(i, b); return
            if pick == 'stop': return
    rec(0, len(t) - 1)
    return sorted(keep)
def score(**kw):
    bad = []
    for c in C:
        tol = 0.01 if c['tol'] is None else c['tol']
        tto = 0.0 if c['tto'] is None else c['tto']
        r = dp(c['t'], c['v'], tol, tto, **kw)
        if r != c['kept']: bad.append((c, r))
    return bad
for zm, pick, og in itertools.product((1.0, 2.0), ('best_eligible', 'stop'), (False, True)):
    b = score(zone_mult=zm, pick=pick, orig_gap=og)
    print(zm, pick, og, 'mismatch', len(b), '/', len(C))
print('--- tto None subset')
sub = [c for c in C if c['tto'] is None]
for rel in ('range', 'ends'):
    bad = [c for c in sub if dp(c['t'], c['v'], 0.01 if c['tol'] is None else c['tol'], 0.0, rel=rel) != c['kept']]
    print(rel, len(bad), '/', len(sub))
for c in sub[:0] + [c for c in sub if dp(c['t'], c['v'], 0.01 if c['tol'] is None else c['tol'], 0.0) != c['kept']][:8]:
    print(c['tol'], c['t'], c['v'], 'maya', c['kept'], 'ours', dp(c['t'], c['v'], 0.01 if c['tol'] is None else c['tol'], 0.0))
print('--- default tol scan (tto None)')
for dtol in (0.01, 0.005, 0.002, 0.001, 0.0001):
    for rel in ('range',):
        bad = [c for c in sub if dp(c['t'], c['v'], dtol if c['tol'] is None else c['tol'], 0.0, rel=rel) != c['kept']]
        print(dtol, rel, len(bad), '/', len(sub), [(c['tol'], c['t'], c['v'], c['kept'], dp(c['t'], c['v'], dtol if c['tol'] is None else c['tol'], 0.0)) for c in bad][:3])
