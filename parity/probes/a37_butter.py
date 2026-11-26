"""End handling of Maya's butterworth (a36): pad kind, pad length, initial states, detrend."""
import json, numpy as np
from scipy import signal
R = {}
for l in open('p14_butter.out'):
    if l[:1].isalpha() and ' {' in l:
        k, j = l.split(' ', 1); R[k] = json.loads(j)
b, a = signal.butter(4, 7 / 24 * 2 / 10)
zi0 = signal.lfilter_zi(b, a)
def ff(x, L, kind, zimode, detrend):
    x = np.asarray(x, float)
    if detrend:
        line = x[0] + (x[-1] - x[0]) * np.arange(len(x)) / (len(x) - 1); x = x - line
    if L:
        if kind == 'const': ext = np.r_[np.full(L, x[0]), x, np.full(L, x[-1])]
        elif kind == 'odd': ext = np.r_[2 * x[0] - x[L:0:-1], x, 2 * x[-1] - x[-2:-L - 2:-1]]
        elif kind == 'linex':
            s0 = x[1] - x[0]; s1 = x[-1] - x[-2]
            ext = np.r_[x[0] - s0 * np.arange(L, 0, -1), x, x[-1] + s1 * np.arange(1, L + 1)]
        elif kind == 'zero': ext = np.r_[np.zeros(L), x, np.zeros(L)]
    else: ext = x
    zf = zi0 * ext[0] if zimode else np.zeros(4)
    y, _ = signal.lfilter(b, a, ext, zi=zf)
    zb = zi0 * y[-1] if zimode else np.zeros(4)
    y2, _ = signal.lfilter(b, a, y[::-1], zi=zb)
    y = y2[::-1]
    if L: y = y[L:-L]
    if detrend: y = y + line
    return y
def samp(v):
    t = np.arange(0, (len(v) - 1) * 10 + 1) / 10
    return np.interp(t, np.arange(len(v)), v)
tests = {'imp_lin': np.eye(21)[10], 'step_lin': np.r_[np.zeros(10), np.ones(11)], 'ramp_lin': np.arange(21.0),
         'const_lin': np.ones(11)}
res = []
for kind in ('const', 'odd', 'zero', 'linex'):
    for L in (list(range(0, 100, 1)) if kind == 'odd' else [0, 10, 50, 100, 200, 400, 1000, 3000]):
        for zim in (0, 1):
            for dt in (0, 1):
                e = [np.abs(ff(samp(v), L, kind, zim, dt)[::10][1:-1] - R[n]['v'][1:-1]).max() for n, v in tests.items()]
                res.append((max(e), kind, L, zim, dt, ['%.1e' % x for x in e]))
res.sort(key=lambda r: r[0])
for r in res[:12]: print(r)
