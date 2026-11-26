from a05 import fit_tan, basis_matrix, full, load, curve, at_arclen
import numpy as np
R = load('p02_rebuild_linear.out'); R.update(load('p01_rebuild_basic.out'))
P = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]
Zc = curve([(0,0,0),(1,0,0),(2,1,0),(3,1,0)], [0,1,2,3], 1)
Cc = curve(P, [0,0,0,1,2,2,2], 3)
def samp(c, k):
    br = np.unique(c.t[c.k:-c.k]); t = np.concatenate([np.linspace(a, b, k+1)[:-1] for a, b in zip(br, br[1:])] + [[br[-1]]])
    return t
def test(tag, c, ks=range(1, 40)):
    r = R[tag]; p = r['deg']; U = full(r['knots'], p); U = U/U[-1]; tgt = np.array(r['cvs'])
    d1 = c.derivative(); a, b = c.t[c.k], c.t[-c.k-1]; T0 = d1(a)/np.linalg.norm(d1(a)); T1 = d1(b)/np.linalg.norm(d1(b))
    out = []
    for k in ks:
        t = samp(c, k); Q = c(t)
        ch = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; ch /= ch[-1]
        X = fit_tan(Q, ch, U, p, T0, T1); out.append((round(np.abs(X-tgt).max(), 7), k, 'chord'))
        al = at_arclen(c, np.linspace(0,1,2001)); # arc-length param of each sample
        from ana import arclen_table
        tt, dd = arclen_table(c, 200001); pr = np.interp(t, tt, dd)/dd[-1]
        X = fit_tan(Q, pr, U, p, T0, T1); out.append((round(np.abs(X-tgt).max(), 7), k, 'arc'))
    out.sort(); print(tag, out[:3])
for t in ('Z_s2', 'Z_d3_s1', 'Z_d3_s2', 'Z_d2_s1', 'Z_d3_s3', 'Z_d3_s4', 'Z_s3'):
    test(t, Zc)
for t in ('c_s1', 'c_s2', 'b_tol0.01', 'c_s8'):
    test(t, Cc)
