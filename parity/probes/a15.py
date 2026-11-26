import numpy as np
from a10 import Zc
T = 1.322276944; L = 2 + 2**.5
def a_of(u, Qu, w):
    B1 = 3*u*(1-u)**2; B2 = 3*u*u*(1-u); B3 = u**3
    base = np.outer(B2 + B3, [3, 1, 0]); dirv = np.outer(B1 - B2, [1, 0, 0]); r = Qu - base
    return (w[:, None]*dirv*r).sum() / (w[:, None]*dirv*dirv).sum()
for k in (2, 3, 4, 5, 6, 8, 10, 16, 50, 1000):
    t = np.r_[np.concatenate([np.linspace(i, i+1, k+1)[:-1] for i in range(3)]), 3.0]
    Q = Zc(t); ch = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; u = ch/ch[-1]
    print(k, a_of(u, Q, np.ones(len(u))) - T, a_of(t/3, Q, np.ones(len(u))) - T)
