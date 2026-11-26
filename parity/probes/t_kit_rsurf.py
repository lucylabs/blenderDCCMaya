"""Check curves_math_fit.rebuild_lines (Maya rebuildSurface model) against the recorded probes."""
from kitmath import load as kload
from ana import load
import numpy as np
cf = kload('curves_math_fit')
R = load('p09_rsurf.out'); R.update(load('p12_rsurf2.out'))
def rebuild(P, ku, kv, du_in, dv_in, su, du, sv, dv, dr):
    P = [[tuple(c) for c in row] for row in P]; nu, nv = len(P), len(P[0])
    norm = lambda k, p: [(x - k[p - 1]) / (k[len(k) - p] - k[p - 1]) for x in k]
    if dr in (1, 2):
        rows = [P[i] for i in range(nu)]
        rows, _ = cf.rebuild_lines(rows, norm(kv, dv_in), dv_in, sv, dv); P2 = rows
    else:
        P2 = P
    if dr in (0, 2):
        nv2 = len(P2[0]); cols = [[P2[i][j] for i in range(nu)] for j in range(nv2)]
        ends = {0: (P[0][0], P[-1][0]), nv2 - 1: (P[0][-1], P[-1][-1])} if dr == 2 else None
        cols, _ = cf.rebuild_lines(cols, norm(ku, du_in), du_in, su, du, ends)
        P2 = [[cols[j][i] for j in range(nv2)] for i in range(len(cols[0]))]
    return np.array(P2)
w = 0
for tag, su, du, sv, dv, dr in (('pl666', 6, 1, 3, 1, 2), ('pl_u', 2, 3, 3, 3, 0), ('pl_v', 3, 3, 2, 3, 1), ('pl_uv', 2, 3, 2, 3, 2),
                                ('pl_u4', 4, 3, 3, 3, 0), ('u_d2s3', 3, 2, 3, 3, 0), ('u_d1s6', 6, 1, 3, 3, 0), ('uv_u2v3', 2, 3, 3, 3, 2)):
    ri, ro = R[tag + '_in'], R[tag]
    P = np.array(ri['cvs']).reshape(ri['nu'], ri['nv'], 3)
    X = rebuild(P, ri['ku'], ri['kv'], 3, 3, su, du, sv, dv, dr)
    e = np.abs(X - np.array(ro['cvs']).reshape(ro['nu'], ro['nv'], 3)).max(); w = max(w, e); print('%-8s %.1e' % (tag, e))
print('WORST', w)
