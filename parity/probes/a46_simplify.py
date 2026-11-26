"""Simplify = forward sweep: from the last kept key extend while every key in between stays within tol * value
range of the straight line (a44/a45: DP and auto-curve errors miss). Time tolerance variants scored on p22."""
import json, itertools
C = [json.loads(l.split(' ', 1)[1]) for l in open('p22_simplify_rand.out')]
FPS = 24.0
def sweep(t, v, tol, tto, mode='none', strict=False, last=False):
    rng = max(v) - min(v); thr = tol * rng; Z = tto * FPS
    keep = [0]; a = 0; n = len(t)
    while a < n - 1:
        j = a + 1
        while j + 1 < n:
            b = j + 1
            ok = True
            for i in (range(j, b) if last else range(a + 1, b)):
                l = v[a] + (v[b] - v[a]) * (t[i] - t[a]) / (t[b] - t[a])
                d = abs(v[i] - l)
                if (d > thr) if not strict else (d >= thr and d > 0):
                    ok = False; break
            if mode == 'gapnext' and not ok and t[j + 1] - t[j] < Z - 1e-9: ok = True
            if mode == 'gapanchor' and not ok and t[j] - t[a] < Z - 1e-9: ok = True
            if not ok: break
            j += 1
        keep.append(j); a = j
    return keep
def run(mode, dtol=0.001, dtto=0.0, subset=None, show=0, **kw):
    bad = []
    for c in (subset or C):
        tol = dtol if c['tol'] is None else c['tol']; tto = dtto if c['tto'] is None else c['tto']
        r = sweep(c['t'], c['v'], tol, tto, mode, **kw)
        if r != c['kept']: bad.append((c, r))
    print(mode, dtol, dtto, kw, 'mismatch', len(bad), '/', len(subset or C))
    for c, r in bad[:show]: print('   ', c['tol'], c['tto'], c['t'], c['v'], 'maya', c['kept'], 'ours', r)
    return bad
sub = [c for c in C if c['tto'] is None]
for dt in (0.01, 0.001, 0.0001):
    run('none', dt, subset=sub, show=2)
for mode in ('none', 'gapnext', 'gapanchor'):
    run(mode, show=3)
print('--- check only the key being dropped')
run('none', subset=sub, show=2, last=True)
for mode in ('none', 'gapnext', 'gapanchor'):
    run(mode, show=4, last=True)
