from ana import *
from kitmath import cm
R = load('p10_rsurf_imp.out')
def A_maya(su, nin):
    cols = []
    for i in range(nin + 3):
        r = R['imp_su%d_in%d_%d' % (su, nin, i)]; cols.append(np.array(r['cvs']).reshape(r['nu'], r['nv'], 3)[:, 2, 1])
    return np.array(cols).T
def refine_matrix(kn, p, new_knots):
    n = len(kn) - p + 1; cols = []
    for j in range(n):
        cv = [(1.0 if k == j else 0.0, 0.0, 0.0) for k in range(n)]; k2 = list(kn)
        for u in new_knots:
            cv, k2 = cm.insert_knot(cv, k2, p, u)[:2]
        cols.append([c[0] for c in cv])
    return np.array(cols).T, k2
for su, nin in ((2, 3), (1, 3), (4, 3), (2, 5)):
    kin = [0, 0] + list(np.linspace(0, 1, nin + 1)) + [1, 1]; kout = [0, 0] + list(np.linspace(0, 1, su + 1)) + [1, 1]
    inner_in = list(np.linspace(0, 1, nin + 1)[1:-1]); inner_out = list(np.linspace(0, 1, su + 1)[1:-1])
    add_to_in = [u for u in inner_out if min([abs(u - v) for v in inner_in] + [1]) > 1e-9]
    add_to_out = [u for u in inner_in if min([abs(u - v) for v in inner_out] + [1]) > 1e-9]
    Ti, kc = refine_matrix(kin, 3, add_to_in); To, kc2 = refine_matrix(kout, 3, add_to_out)
    A = np.linalg.lstsq(To, Ti, rcond=None)[0]
    print(su, nin, 'union-lsq err', np.abs(A - A_maya(su, nin)).max())
