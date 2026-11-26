import numpy as np
from a10 import Zc, at_arclen
T = 1.322276944
def a_of(u, w):
    Qu = Zc(at_arclen(Zc, u, 400001))
    B0 = (1-u)**3; B1 = 3*u*(1-u)**2; B2 = 3*u*u*(1-u); B3 = u**3
    base = np.outer(B2, [3, 1, 0]) + np.outer(B3, [3, 1, 0])
    dirv = np.outer(B1 - B2, [1, 0, 0])
    r = Qu - base
    return (w[:, None]*dirv*r).sum() / (w[:, None]*dirv*dirv).sum()
res = []
for m in range(3, 200):
    u = np.linspace(0, 1, m)
    w1 = np.ones(m); w2 = np.ones(m); w2[[0, -1]] = .5
    res.append((abs(a_of(u, w1)-T), m, 'unif'))
    res.append((abs(a_of(u, w2)-T), m, 'trap'))
    um = (np.arange(m) + .5)/m; res.append((abs(a_of(um, np.ones(m))-T), m, 'mid'))
    if m < 40:
        x, w = np.polynomial.legendre.leggauss(m); res.append((abs(a_of((x+1)/2, w)-T), m, 'gauss'))
res.sort(); print(res[:6])
