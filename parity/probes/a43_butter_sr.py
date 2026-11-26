"""p18: fit the linear end-pad slope per samplingRate (auto ramp, source from p17)."""
import json, numpy as np, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from a38_butter import biquads, run
secs = biquads(7, 240)
F = lambda e: np.array(run(run(list(e), secs)[::-1], secs)[::-1])
src = None
for l in open('p17_butter_dense.out'):
    k, j = l.split(' ', 1)
    if k == 'ramp_auto': src = np.array(json.loads(j)['src'])
n = len(src); FAR = 600; ts = 1 + np.arange(n) / 10
for l in open('p18_butter_sr.out'):
    k, j = l.split(' ', 1); d = json.loads(j); t = np.array(d['t']); m = np.array(d['v'])
    def out(s):
        e = np.r_[src[0] - s * np.arange(FAR, 0, -1), src, src[-1] + s * np.arange(1, FAR + 1)]
        return np.interp(t, ts, F(e)[FAR:FAR + n])
    b = out(0); g = out(1) - b
    # symmetric case: same slope both ends (ramp is symmetric under point reflection)
    s = np.dot(g[1:-1], (m - b)[1:-1]) / np.dot(g[1:-1], g[1:-1])
    print(k, 'nkeys', len(t), 'slope/sample %.6f' % s, 'resid %.1e' % np.abs(b + s * g - m)[1:-1].max(),
          ' src slope', round(src[-1] - src[-2], 6))
print('--- internal grid tied to the output grid?')
def curve(t):   # auto ramp: keys (1..21, 0..20), interior slope 1, end tangents flat
    t = np.asarray(t, float); y = t - 1
    u = t - 1; m = u < 1; y[m] = (-2 * u[m] ** 3 + 3 * u[m] ** 2) * 1 + (u[m] ** 3 - u[m] ** 2) * 1
    u = t - 20; m = u > 0; y[m] = 19 + (2 * u[m] ** 3 - 3 * u[m] ** 2 + 1) * 0 + (u[m] ** 3 - 2 * u[m] ** 2 + u[m]) * 1 + (-2 * u[m] ** 3 + 3 * u[m] ** 2) * 1
    return y
print('analytic src err', np.abs(curve(ts) - src).max())
for l in open('p18_butter_sr.out'):
    k, j = l.split(' ', 1); d = json.loads(j); t = np.array(d['t']); m = np.array(d['v']); sr = int(k[2:])
    for M in (10, 20, 'out10'):
        if M == 'out10':
            h = 24.0 / sr / 10; fs = sr * 10
        else:
            h = 1 / M; fs = 24 * M
        g = 1 + np.arange(int(round(20 / h)) + 1) * h; x = curve(g)
        sc = biquads(7, fs)
        e = np.r_[x[0] - (x[1] - x[0]) * np.arange(FAR, 0, -1), x, x[-1] + (x[-1] - x[-2]) * np.arange(1, FAR + 1)]
        y = np.interp(t, g, np.array(run(run(list(e), sc)[::-1], sc)[::-1])[FAR:FAR + len(g)])
        print(k, M, '%.1e' % np.abs(y - m)[1:-1].max())
print('--- general post-pad deconvolution per sr (internal 0.1 grid)')
P = 80
x = src
for l in open('p18_butter_sr.out'):
    k, j = l.split(' ', 1); d = json.loads(j); t = np.array(d['t']); m = np.array(d['v'])
    if k not in ('sr480', 'sr120', 'sr24'): continue
    def build(qpre, qpost):
        pre = np.r_[qpre[-1] + (qpre[-1] - qpre[-2]) * np.arange(FAR, 0, -1), qpre[::-1]]  # qpre[0] nearest
        post = np.r_[qpost, qpost[-1] + (qpost[-1] - qpost[-2]) * np.arange(1, FAR + 1)]
        return np.r_[pre, x, post]
    q0 = x[-1] + 0.019 * np.arange(1, P + 1); p0 = x[0] - 0.019 * np.arange(1, P + 1)
    off = FAR + P
    def o(qp, qq): return np.interp(t, ts, F(build(qp, qq))[off:off + n])
    base = o(p0, q0); cols = []
    for i in range(P):
        q = q0.copy(); q[i] += 1; cols.append(o(p0, q) - base)
    sel = t > 15
    A = np.array(cols).T[sel][:-1]; r = (m - base)[sel][:-1]
    sol = np.linalg.solve(A.T @ A + 1e-8 * np.eye(P), A.T @ r)
    print(k, 'resid %.1e' % np.abs(A @ sol - r).max(), 'pad-end', np.round((q0 + sol - x[-1])[:30:2], 3))
