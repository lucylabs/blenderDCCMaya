"""1197: fit the Bezier of segment 1 -> 8 (Maya golden samples) with a weighted in-handle of 8 at key 8."""
import json, numpy as np
from scipy.optimize import least_squares
g = json.load(open('../golden/1197_ge_weighted_tangents.json'))['anim']['box.translateY']['samples']
fr = np.arange(2, 8); ys = np.array([g[str(f)] for f in fr])
def bez(P, t):
    # solve x(u) = t by bisection, return y(u)
    out = []
    for tt in t:
        lo, hi = 0.0, 1.0
        for _ in range(80):
            u = (lo + hi) / 2
            x = (1-u)**3*P[0][0] + 3*(1-u)**2*u*P[1][0] + 3*(1-u)*u*u*P[2][0] + u**3*P[3][0]
            lo, hi = (u, hi) if x < tt else (lo, u)
        out.append((1-u)**3*P[0][1] + 3*(1-u)**2*u*P[1][1] + 3*(1-u)*u*u*P[2][1] + u**3*P[3][1])
    return np.array(out)
def res(p):
    a, ay, b, by = p
    return bez([(1, 0), (1 + a, ay), (8 - b, 10 - by), (8, 10)], fr) - ys
for x0 in ([2.3, 0, 2.3, 1], [1, 1, 7, 5], [2, 2, 6.9, 3]):
    r = least_squares(res, x0, bounds=([0, -50, 0, -50], [30, 50, 30, 50]))
    print(np.round(r.x, 5), 'resid %.2e' % np.abs(r.fun).max())
