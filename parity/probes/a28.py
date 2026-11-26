from ana import *
R = load('p11_rsurf_per.out')
np.set_printoptions(precision=5, suppress=True, linewidth=160)
def A(sv, ns=8):
    base = R['per_sv%d_%d' % (sv, ns)]; nb = base['nv'] - 3
    B = np.array(base['cvs']).reshape(base['nu'], base['nv'], 3)[1, :nb, 1]
    cols = []
    for i in range(ns):
        r = R['per_sv%d_%d' % (sv, i)]; cols.append(np.array(r['cvs']).reshape(r['nu'], r['nv'], 3)[1, :nb, 1] - B)
    return np.array(cols).T
for sv in (4, 6, 8, 3, 5):
    print(sv); print(A(sv))
