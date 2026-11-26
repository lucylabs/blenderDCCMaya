from a05 import fit_tan, full, load, curve, at_arclen
import numpy as np
R = load('p02_rebuild_linear.out'); R.update(load('p01_rebuild_basic.out'))
Zc = curve([(0,0,0),(1,0,0),(2,1,0),(3,1,0)], [0,1,2,3], 1)
Lc = curve([(0,0,0),(1,0,0),(1,1,0)], [0,1,2], 1)
P = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]
Cc = curve(P, [0,0,0,1,2,2,2], 3)
def run(tag, c):
    r = R[tag]; p = r['deg']; U = full(r['knots'], p); U = U/U[-1]; tgt = np.array(r['cvs'])
    d1 = c.derivative(); a, b = c.t[c.k], c.t[-c.k-1]; T0 = d1(a)/np.linalg.norm(d1(a)); T1 = d1(b)/np.linalg.norm(d1(b))
    br = np.unique(U); out = []
    for g in range(1, 12):
        x, w = np.polynomial.legendre.leggauss(g)
        prm = np.concatenate([(lo+hi)/2 + (hi-lo)/2*x for lo, hi in zip(br, br[1:])])
        ww = np.concatenate([(hi-lo)/2*w for lo, hi in zip(br, br[1:])])
        Q = c(at_arclen(c, prm))
        X = fit_tan(Q, prm, U, p, T0, T1, w=ww); out.append((round(np.abs(X-tgt).max(), 8), g, 'gauss'))
        X = fit_tan(Q, prm, U, p, T0, T1); out.append((round(np.abs(X-tgt).max(), 8), g, 'gauss-unw'))
    for k in range(1, 20):  # uniform samples per output span
        prm = np.concatenate([np.linspace(lo, hi, k+1)[:-1] for lo, hi in zip(br, br[1:])] + [[1.0]])
        Q = c(at_arclen(c, prm)); X = fit_tan(Q, prm, U, p, T0, T1); out.append((round(np.abs(X-tgt).max(), 8), k, 'perspan'))
    out.sort(); print(tag, out[:3])
for t in ('Z_s2', 'Z_d3_s1', 'Z_d3_s2', 'Z_d2_s1', 'Z_d3_s3', 'Z_d3_s4', 'Z_s3'): run(t, Zc)
for t in ('L_s3', 'L_s5', 'L_d3_s3', 'L_d3_s5'): run(t, Lc)
for t in ('c_s1', 'c_s2', 'b_tol0.01', 'c_s8'): run(t, Cc)
