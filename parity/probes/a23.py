from ana import *
from kitmath import cm
R = load('p09_rsurf.out')
def row(tag, j=2):
    r = R[tag]; return np.array(r['cvs']).reshape(r['nu'], r['nv'], 3)[:, j, :], r
inp, ri = row('bump1_u_in'); out, ro = row('bump1_u')
cvs = [tuple(p) for p in inp]; kn = ri['ku']
a, k2 = cm.insert_knot(cvs, kn, 3, 0.5)[:2]
for order in ((1/3, 2/3), (2/3, 1/3)):
    c2, kk = a, k2
    for u in order:
        c2, kk = cm.remove_knot(c2, kk, 3, u)
    print(order, np.round(np.array(c2), 5).tolist(), kk)
print(out.round(5).tolist())
