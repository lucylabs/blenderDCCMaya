"""Simplify with the error measured against Maya's auto curve through the kept keys (a44: line error misses)."""
import json
C = [json.loads(l.split(' ', 1)[1]) for l in open('p22_simplify_rand.out')]
FPS = 24.0
def sign(x): return (x > 0) - (x < 0)
def slopes(times, values):
    n = len(times); out = [0.0] * n
    for k in range(1, n - 1):
        h0, h1 = times[k] - times[k - 1], times[k + 1] - times[k]
        s0 = (values[k] - values[k - 1]) / h0; s1 = (values[k + 1] - values[k]) / h1
        m = (values[k + 1] - values[k - 1]) / (h0 + h1)
        if sign(s0) != sign(s1) or sign(m) != sign(s0): continue
        lim = min(3.0 * abs(s0), 3.0 * abs(s1)); out[k] = max(-lim, min(lim, m))
    return out
def ev(ts, vs, ms, t):
    i = 0
    while i < len(ts) - 2 and t > ts[i + 1]: i += 1
    h = ts[i + 1] - ts[i]; u = (t - ts[i]) / h
    return ((2*u**3-3*u*u+1)*vs[i] + (u**3-2*u*u+u)*h*ms[i] + (-2*u**3+3*u*u)*vs[i+1] + (u**3-u*u)*h*ms[i+1])
def insert(t, v, tol, tto, samples=None, zone=None):
    rng = max(v) - min(v); thr = tol * rng
    keep = [0, len(t) - 1]
    while True:
        ks = sorted(keep); ts = [t[i] for i in ks]; vs = [v[i] for i in ks]; ms = slopes(ts, vs)
        best = None
        for i in range(len(t)):
            if i in keep: continue
            if zone and any(abs(t[i] - t[j]) < zone - 1e-9 for j in keep): continue
            d = abs(v[i] - ev(ts, vs, ms, t[i]))
            if best is None or d > best[0]: best = (d, i)
        if best is None or best[0] <= thr: return sorted(keep)
        keep.append(best[1])
def remove(t, v, tol, tto, zone=None):
    rng = max(v) - min(v); thr = tol * rng
    keep = list(range(len(t)))
    while len(keep) > 2:
        best = None
        for j in keep[1:-1]:
            ks = [i for i in keep if i != j]; ts = [t[i] for i in ks]; vs = [v[i] for i in ks]; ms = slopes(ts, vs)
            err = max(abs(v[i] - ev(ts, vs, ms, t[i])) for i in range(len(t)))
            if best is None or err < best[0]: best = (err, j)
        if best[0] > thr: break
        keep.remove(best[1])
    return keep
if __name__ == '__main__':
    sub = [c for c in C if c['tto'] is None]
    for name, f in (('insert', insert), ('remove', remove)):
        bad = [c for c in sub if f(c['t'], c['v'], 0.01 if c['tol'] is None else c['tol'], 0) != c['kept']]
        print(name, len(bad), '/', len(sub))
        for c in bad[:4]: print('  ', c['tol'], c['t'], c['v'], 'maya', c['kept'], 'ours', f(c['t'], c['v'], 0.01 if c['tol'] is None else c['tol'], 0))
