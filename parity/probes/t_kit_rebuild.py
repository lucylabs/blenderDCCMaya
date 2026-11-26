"""Check the kit's curves_math_fit.rebuild_uniform against the recorded Maya probe outputs."""
from kitmath import load as kload
from ana import load
import numpy as np
cf = kload('curves_math_fit')
R = {}
for f in ('p01_rebuild_basic.out', 'p02_rebuild_linear.out', 'p03_rebuild_density.out', 'p04_rebuild_periodic.out'):
    R.update(load(f))
P = [(0,0,0),(2,3,0),(4,-1,0),(6,2,0),(8,0,0)]; C = (P, [0,0,0,1,2,2,2], 3)
Z = [(0,0,0),(1,0,0),(2,1,0),(3,1,0)]; L = [(0,0,0),(1,0,0),(1,1,0)]
cases = [('c_s1', C, 1, 3), ('c_s2', C, 2, 3), ('b_tol0.01', C, 4, 3), ('c_s8', C, 8, 3), ('e_lin_s4', (P, [0,1,2,3,4], 1), 4, 3),
         ('L_s2', (L, [0,1,2], 1), 2, 1), ('L_s3', (L, [0,1,2], 1), 3, 1), ('L_d3_s5', (L, [0,1,3], 1), 5, 3),
         ('Z_d2_s1', (Z, [0,1,2,3], 1), 1, 2), ('Z_s1', (Z, [0,1,2,3], 1), 1, 1), ('C_d1s1', C, 1, 1),
         ('helix', ([(1,0,0),(0,1,.5),(-1,0,1),(0,-1,1.5),(1,0,2),(0,1,2.5)], [0,0,0,1,2,3,3,3], 3), 5, 3),
         ('tiny', ([tuple(np.array(c)*.01) for c in P], [0,0,0,1,2,2,2], 3), 4, 3),
         ('C_d1s2kr1', C, 2, 1), ('C_d5s3', C, 3, 5), ('C_d7s1', C, 1, 7),
         ('sq_s4', ([(0,0,0),(2,0,0),(2,2,0),(0,2,0),(0,0,0)], [0,1,2,3,4], 1), 4, 3)]
worst = 0
for tag, (cvs, kn, p), s, d in cases:
    out, k, deg, raw = cf.rebuild_uniform(cvs, kn, p, s, d)
    e = np.abs(np.array(out) - np.array(R[tag]['cvs'])).max(); worst = max(worst, e)
    print('%-10s %.2e knots %s' % (tag, e, 'ok' if np.allclose(k if not raw else k, R[tag]['knots'], atol=1e-6) else (k, R[tag]['knots'])))
out, k, deg, raw = cf.rebuild_uniform([(0,0,0),(1,1,0),(2,0,0)], [0,0,1,1], 2, 2, 3, [1, .5, 1])
e = np.abs(np.array(out) - np.array(R['rat']['cvs'])).max(); print('rat', e); worst = max(worst, e)
print('WORST', worst)
