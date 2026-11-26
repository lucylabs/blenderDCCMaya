from ana import *
import itertools
R = load('p09_rsurf.out')
def row(tag, j=2):
    r = R[tag]; return np.array(r['cvs']).reshape(r['nu'], r['nv'], 3)[:, j, :], r
inp, ri = row('bump1_u_in'); out, ro = row('bump1_u')
c = BSpline(full(ri['ku'], 3), inp, 3); U = full(ro['ku'], 3)
br = np.linspace(0, 1, 4); res = []
for ks in itertools.product(range(1, 30), repeat=3):
    prm = np.r_[np.concatenate([np.linspace(a, b, k + 1)[:-1] for (a, b), k in zip(zip(br, br[1:]), ks)]), 1.0]
    if len(prm) < 5: continue
    M = basis_matrix(U, 3, prm); X = np.linalg.lstsq(M, c(prm), rcond=None)[0]
    res.append((np.abs(X - out).max(), ks))
res.sort(key=lambda r: r[0]); print(res[:5])
