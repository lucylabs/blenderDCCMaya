from a05 import fit_tan, basis_matrix, full, load, curve, at_arclen
import numpy as np
R = load('p02_rebuild_linear.out')
Lc = curve([(0,0,0),(1,0,0),(1,1,0)], [0,1,2], 1)
Zc = curve([(0,0,0),(1,0,0),(2,1,0),(3,1,0)], [0,1,2,3], 1)
def test(tag, c, T0, T1):
    r = R[tag]; p = r['deg']; U = full(r['knots'], p); U = U/U[-1]; tgt = np.array(r['cvs']); s = r['spans']
    out = []
    for m in range(4, 80):
        prm = np.linspace(0, 1, m); Qp = c(at_arclen(c, prm))
        X = fit_tan(Qp, prm, U, p, np.array(T0), np.array(T1))
        out.append((round(np.abs(X-tgt).max(), 7), m))
    out.sort(); print(tag, 's', s, out[:3])
for t in ('L_s3', 'L_s5', 'L_d3_s2', 'L_d3_s3', 'L_d3_s4', 'L_d3_s5', 'L_d3_s6', 'L_d3_s8'):
    test(t, Lc, (1,0,0), (0,1,0))
s2 = 2**-.5
for t in ('Z_s2', 'Z_d3_s1', 'Z_d3_s2', 'Z_d2_s1', 'Z_d3_s3', 'Z_d3_s4', 'Z_s3', 'Z_s4'):
    test(t, Zc, (1,0,0), (1,0,0))
