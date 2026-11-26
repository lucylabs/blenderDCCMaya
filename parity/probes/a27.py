from ana import *
R = load('p09_rsurf.out')
def grid(tag):
    r = R[tag]; return np.array(r['cvs']).reshape(r['nu'], r['nv'], 3), r
t = np.linspace(0, 1, 4001)[:-1] + 1e-7
def per_basis(spans, p=3):
    U = np.arange(-p, spans + p + 1) / spans   # full knots
    n = spans + p
    B = np.zeros((len(t), n))
    for j in range(n):
        c = np.zeros(n); c[j] = 1; B[:, j] = BSpline(U, c, p, extrapolate=False)(t)
    B = np.nan_to_num(B); W = B[:, :spans].copy(); W[:, :p] += B[:, spans:]
    return W
def open_basis(knots_inner, p=3):
    U = np.r_[[0.0] * (p + 1), knots_inner, [1.0] * (p + 1)]; n = len(U) - p - 1
    B = np.zeros((len(t), n))
    for j in range(n):
        c = np.zeros(n); c[j] = 1; B[:, j] = BSpline(U, c, p, extrapolate=False)(t)
    return np.nan_to_num(B)
def T(fine, coarse): return np.linalg.lstsq(fine, coarse, rcond=None)[0]
Pin, ri = grid('sphere_v_in'); Pout, ro = grid('sphere_v')
P8 = Pin[:, :8, :]; tgt = Pout[:, :4, :]
B8p, B4p = per_basis(8), per_basis(4)
B8o = open_basis(np.arange(1, 8) / 8); B4o = open_basis(np.arange(1, 4) / 4)
# open version of input: exact conversion
O8 = np.einsum('ij,ujc->uic', T(B8o, B8p), P8)
# H1: periodic direct union lsq (= what I tried)
X1 = np.einsum('ij,ujc->uic', np.linalg.pinv(T(B8p, B4p)), P8)
# H2: open lsq 8->4 then project onto periodic via CV-lsq
O4 = np.einsum('ij,ujc->uic', np.linalg.pinv(T(B8o, B4o)), O8)
X2 = np.einsum('ij,ujc->uic', np.linalg.pinv(T(B4o, B4p)), O4)
# H3: one step periodic-4 against open-8 refined
X3 = np.einsum('ij,ujc->uic', np.linalg.pinv(T(B8o, B4p)), O8)
for nm, X in (('H1', X1), ('H2', X2), ('H3', X3)):
    print(nm, np.abs(X - tgt).max())
T84 = T(B8p, B4p)
T11 = np.vstack([T84, T84[:3]])
X5 = np.einsum('ij,ujc->uic', np.linalg.pinv(T11), Pin)
print('H5', np.abs(X5 - tgt).max())
