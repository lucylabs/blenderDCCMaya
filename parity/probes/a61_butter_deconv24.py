"""Butterworth sr 24 (p18 auto ramp): if Maya filtered the key-rate samples at fs = 24, what end pads would it need?
Least squares for P pad samples each side (filter linear in them); print the pads."""
import json, numpy as np, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from a38_butter import biquads, run
R = {}
for l in open('p18_butter_sr.out'):
    k, j = l.split(' ', 1); R[k] = json.loads(j)
tgt = np.array(R['sr24']['v']); x = np.arange(21, dtype=float)
for fs, P in ((24.0, 12), (24.0, 20)):
    secs = biquads(7, fs)
    F = lambda e: np.array(run(run(list(e), secs)[::-1], secs)[::-1])
    base = F(np.r_[np.zeros(P), x, np.zeros(P)])[P:P + 21]
    cols = []
    for k in range(2 * P):
        e = np.zeros(2 * P + 21); e[k if k < P else P + 21 + (k - P)] = 1
        cols.append(F(e)[P:P + 21])
    A = np.array(cols).T
    sol, res, rk, sv = np.linalg.lstsq(A[1:-1], (tgt - base)[1:-1], rcond=None)
    print(fs, P, 'resid', np.abs(A[1:-1] @ sol - (tgt - base)[1:-1]).max(), 'rank', rk)
    print(' pre', np.round(sol[:P], 4)); print(' post', np.round(sol[P:], 4))
