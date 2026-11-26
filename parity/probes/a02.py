from ana import *
R = load('p01_rebuild_basic.out')
P = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]
def lsq(c, U, p, prm, fix_ends=True):
    U = U / U[-1]
    u = at_arclen(c, prm); Q = c(u); M = basis_matrix(U, p, prm)
    n = M.shape[1]
    if fix_ends:
        Q2 = Q - np.outer(M[:, 0], Q[0]) - np.outer(M[:, -1], Q[-1])
        X = np.linalg.lstsq(M[:, 1:-1], Q2, rcond=None)[0]
        return np.vstack([Q[0], X, Q[-1]])
    return np.linalg.lstsq(M, Q, rcond=None)[0]
def test(tag, c):
    r = R[tag]; p = r['deg']; U = full(r['knots'], p); tgt = np.array(r['cvs'])
    best = []
    for m in list(range(5, 60)) + [100, 200, 500, 1000]:
        X = lsq(c, U, p, np.linspace(0, 1, m))
        best.append((np.abs(X - tgt).max(), m))
    best.sort(); print(tag, best[:4])
test('e_lin_s4', curve(P, [0,1,2,3,4], 1))
test('c_s4_kr1', curve(P, [0,0,0,1,2,2,2], 3))
test('c_s2', curve(P, [0,0,0,1,2,2,2], 3))
test('c_s1', curve(P, [0,0,0,1,2,2,2], 3))
test('c_s8', curve(P, [0,0,0,1,2,2,2], 3))
