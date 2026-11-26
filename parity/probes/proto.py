"""Numpy prototype of the discovered rebuildCurve (uniform) algorithm."""
from ana import *
from a05 import fit_tan
from scipy.integrate import quad
def span_counts(c):
    br = np.unique(c.t[c.k:-c.k]); d1 = c.derivative()
    out = []
    for a, b in zip(br, br[1:]):
        L = quad(lambda t: np.linalg.norm(d1(t)), a, b, limit=200, epsabs=1e-12)[0]
        out.append(max(6, int(5 * L)))
    return br, out
def rebuild(cvs, mk, p, s, d):
    c = curve(cvs, mk, p)
    n = s + d
    while n < 4 and not (d == 1 and s == 1):
        s *= 2; n = s + d
    br, ks = span_counts(c)
    t = np.r_[np.concatenate([np.linspace(a, b, k + 1)[:-1] for (a, b), k in zip(zip(br, br[1:]), ks)]), br[-1]]
    Q = c(t); ch = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; ch /= ch[-1]
    d1 = c.derivative(); T0 = d1(br[0]); T1 = d1(br[-1]); T0 /= np.linalg.norm(T0); T1 /= np.linalg.norm(T1)
    U = np.r_[[0.0] * d, np.linspace(0, 1, s + 1), [1.0] * d]
    return fit_tan(Q, ch, U, d, T0, T1), s
