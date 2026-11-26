"""Butterworth end padding: odd (point) reflection about the end samples vs linear extension (p17, sr 240)."""
import json, numpy as np, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from a38_butter import biquads, run
secs = biquads(7, 240)
F = lambda e: np.array(run(run(list(e), secs)[::-1], secs)[::-1])
def pads(x, kind, P=600):
    n = len(x)
    if kind == 'odd':
        k = np.arange(1, P + 1) % (2 * (n - 1))
        pre = 2 * x[0] - x[np.minimum(np.arange(P, 0, -1), n - 1)]
        post = 2 * x[-1] - x[np.maximum(n - 1 - np.arange(1, P + 1), 0)]
    elif kind == 'even':
        pre = x[np.minimum(np.arange(P, 0, -1), n - 1)]
        post = x[np.maximum(n - 1 - np.arange(1, P + 1), 0)]
    elif kind == 'hold':
        pre = np.full(P, x[0]); post = np.full(P, x[-1])
    else:
        pre = x[0] - (x[1] - x[0]) * np.arange(P, 0, -1); post = x[-1] + (x[-1] - x[-2]) * np.arange(1, P + 1)
    return np.r_[pre, x, post], P
for l in open('p17_butter_dense.out'):
    k, j = l.split(' ', 1); d = json.loads(j); x = np.array(d['src']); v = np.array(d['v'])
    for kind in ('odd', 'even', 'hold', 'lin'):
        for P in (12, 24, 48, 100, 600):
            if kind != 'odd' and P != 600:
                continue
            e, P = pads(x, kind, P)
            y = F(e)[P:P + len(x)]
            err = np.abs(y - v)[1:-1]
            print(k, kind, P, 'max %.2e' % err.max(), 'first', np.round(y[1:4], 4), np.round(v[1:4], 4))
