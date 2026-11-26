from ana import *
R = load('p01_rebuild_basic.out')
P = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]
def fit(Q, prm, U, p, fix_ends=True):
    M = basis_matrix(U, p, prm)
    if fix_ends:
        Q2 = Q - np.outer(M[:, 0], Q[0]) - np.outer(M[:, -1], Q[-1])
        X = np.linalg.lstsq(M[:, 1:-1], Q2, rcond=None)[0]
        return np.vstack([Q[0], X, Q[-1]])
    return np.linalg.lstsq(M, Q, rcond=None)[0]
def test(tag, c):
    r = R[tag]; p = r['deg']; U = full(r['knots'], p); U = U / U[-1]; tgt = np.array(r['cvs']); n = len(tgt)
    a, b = c.t[c.k], c.t[-c.k-1]
    res = []
    for m in range(n, 120):
        t = np.linspace(a, b, m); Q = c(t)
        ch = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; ch /= ch[-1]
        for nm, prm in (('chord', ch), ('unif', np.linspace(0, 1, m)), ('cent', None)):
            if prm is None:
                d = np.sqrt(np.linalg.norm(np.diff(Q, axis=0), axis=1)); prm = np.r_[0, np.cumsum(d)]; prm /= prm[-1]
            try:
                X = fit(Q, prm, U, p)
            except Exception: continue
            res.append((np.abs(X - tgt).max(), m, nm))
    res.sort(); print(tag, res[:4])
test('e_lin_s4', curve(P, [0,1,2,3,4], 1))
test('c_s4_kr1', curve(P, [0,0,0,1,2,2,2], 3))
test('c_s2', curve(P, [0,0,0,1,2,2,2], 3))
test('c_s1', curve(P, [0,0,0,1,2,2,2], 3))
test('c_s8', curve(P, [0,0,0,1,2,2,2], 3))
