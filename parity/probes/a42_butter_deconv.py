"""Recover the end padding Maya uses (p17, dense output): least squares for the post-pad samples."""
import json, numpy as np, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from a38_butter import biquads, run
secs = biquads(7, 240)
def F(ext):
    return np.array(run(run(list(ext), secs)[::-1], secs)[::-1])
R = {}
for l in open('p17_butter_dense.out'):
    k, j = l.split(' ', 1); R[k] = json.loads(j)
P = 80; FAR = 600
for name in ('ramp_auto', 'ramp_flat'):
    d = R[name]; xs = np.array(d['src']); m = np.array(d['v']); n = len(xs)
    # pre-pad: linex (start is fine?) -- unknown post pad values q[0..P-1], then held linear with slope from q
    def build(q):
        pre = xs[0] - (xs[1] - xs[0]) * np.arange(FAR, 0, -1)
        tail = q[-1] + (q[-1] - q[-2]) * np.arange(1, FAR + 1)
        return np.r_[pre, xs, q, tail]
    q0 = xs[-1] + (xs[-1] - xs[-2]) * np.arange(1, P + 1)
    base = F(build(q0))[FAR:FAR + n]
    cols = []
    for i in range(P):
        q = q0.copy(); q[i] += 1
        cols.append(F(build(q))[FAR:FAR + n] - base)
    A = np.array(cols).T[n - 60:n - 1]; r = (m - base)[n - 60:n - 1]
    lam = 1e-6
    sol = np.linalg.solve(A.T @ A + lam * np.eye(P), A.T @ r)
    q = q0 + sol
    print(name, 'resid %.1e' % np.abs(A @ sol - r).max())
    print('  pad - end value      ', np.round(q[:40:2] - xs[-1], 3))
    print('  odd reflection - end ', np.round((xs[-1] - xs[-2:-42:-1])[::2], 3))
    print('  even reflection - end', np.round((xs[-2:-42:-1] - xs[-1])[::2], 3))
print('--- samp-slope linear pad on dense outputs')
for name, d in R.items():
    xs = np.array(d['src']); m = np.array(d['v']); n = len(xs)
    ext = np.r_[xs[0] - (xs[1] - xs[0]) * np.arange(FAR, 0, -1), xs, xs[-1] + (xs[-1] - xs[-2]) * np.arange(1, FAR + 1)]
    y = F(ext)[FAR:FAR + n]
    e = np.abs(y - m); print(name, 'interior %.1e' % e[1:-1].max(), 'ends', e[0], e[-1])
