from ana import *
R = load('p09_rsurf.out')
def grid(tag):
    r = R[tag]; return np.array(r['cvs']).reshape(r['nu'], r['nv'], 3), r
Pin, ri = grid('sphere_v_in'); Pout, ro = grid('sphere_v')
nin, nout = 8, 4
# T: fine (8) from coarse (4); fine index f center (f-1), coarse j center 2(j-1)
T = np.zeros((nin, nout))
for j in range(nout):
    cf = (2 * (j - 1) + 1) % nin   # fine index with the same center
    T[cf, j] += 6 / 8; T[(cf - 1) % nin, j] += 1 / 8 + 0; T[(cf + 1) % nin, j] += 1 / 8
    T[(cf - 1) % nin, j] += 0.5 - 1/8; T[(cf + 1) % nin, j] += 0.5 - 1/8
# fix: odd neighbours get 1/2 from each adjacent coarse, (the 1/8 terms belong to even fine pts)
T = np.zeros((nin, nout))
for j in range(nout):
    cf = (2 * (j - 1) + 1) % nin
    T[cf, j] += 6 / 8
    for s in (-2, 2): T[(cf + s) % nin, j] += 1 / 8
    for s in (-1, 1): T[(cf + s) % nin, j] += 1 / 2
X = np.einsum('jk,ukc->ujc', np.linalg.pinv(T), Pin[:, :nin, :])
print('err', np.abs(X - Pout[:, :nout, :]).max())
print(np.round(X[1], 4)); print(np.round(Pout[1, :nout], 4))
