"""Offline analysis helpers (numpy/scipy), no Maya."""
import json, numpy as np
from scipy.interpolate import BSpline
def full(mk, p):  # maya knots -> full
    return np.array([mk[0]] + list(mk) + [mk[-1]], float)
def curve(cvs, mk, p):
    return BSpline(full(mk, p), np.array(cvs, float), p)
def load(path):
    out = {}
    for line in open(path):
        if line[:1].isalnum() and ' {' in line:
            t, j = line.split(' ', 1)
            try:
                out[t] = json.JSONDecoder().raw_decode(j)[0]
            except ValueError:
                pass
    return out
def arclen_table(c, n=20001):
    t = np.linspace(c.t[c.k], c.t[-c.k-1], n)
    P = c(t); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    return t, d
def at_arclen(c, fr, n=200001):
    t, d = arclen_table(c, n)
    return np.interp(np.asarray(fr) * d[-1], d, t)
def greville(U, p):
    n = len(U) - p - 1
    return np.array([U[i+1:i+p+1].mean() for i in range(n)])
def basis_matrix(U, p, params):
    n = len(U) - p - 1
    M = np.zeros((len(params), n))
    for j in range(n):
        c = np.zeros(n); c[j] = 1
        M[:, j] = BSpline(U, c, p, extrapolate=False)(params)
    M[np.isnan(M)] = 0
    # fix end param
    for r, u in enumerate(params):
        if u >= U[-1] - 1e-12: M[r] = 0; M[r, -1] = 1
    return M
