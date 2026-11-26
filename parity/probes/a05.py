from ana import *
R = load('p01_rebuild_basic.out')
P = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]
def fit_tan(Q, prm, U, p, T0, T1, w=None):
    M = basis_matrix(U, p, prm); n = M.shape[1]
    # unknowns: a,b (legs) and CVs 2..n-3 (3 each)
    free = list(range(2, n - 2)); N = 2 + 3 * len(free)
    rows = []; rhs = []
    for r in range(len(prm)):
        base = (M[r, 0] + M[r, 1]) * Q[0] + (M[r, -1] + M[r, -2]) * Q[-1]
        for c in range(3):
            row = np.zeros(N); row[0] = M[r, 1] * T0[c]; row[1] = -M[r, -2] * T1[c]
            for j, i in enumerate(free): row[2 + 3*j + c] = M[r, i]
            rows.append(row); rhs.append(Q[r, c] - base[c])
    A = np.array(rows); b = np.array(rhs)
    if w is not None:
        ww = np.repeat(np.sqrt(w), 3); A = A * ww[:, None]; b = b * ww
    x = np.linalg.lstsq(A, b, rcond=None)[0]
    X = np.zeros((n, 3)); X[0] = Q[0]; X[-1] = Q[-1]; X[1] = Q[0] + x[0]*T0; X[-2] = Q[-1] - x[1]*T1
    for j, i in enumerate(free): X[i] = x[2+3*j:5+3*j]
    return X
def test(tag, c):
    r = R[tag]; p = r['deg']; U = full(r['knots'], p); U = U / U[-1]; tgt = np.array(r['cvs']); n = len(tgt)
    a, b = c.t[c.k], c.t[-c.k-1]
    d1 = c.derivative()
    T0 = d1(a) / np.linalg.norm(d1(a)); T1 = d1(b) / np.linalg.norm(d1(b))
    res = []
    for m in list(range(n, 80)) + [200, 1000, 5000]:
        prm = np.linspace(0, 1, m)
        for nm in ('arc', 'chordunif'):
            if nm == 'arc': Q = c(at_arclen(c, prm)); pr = prm
            else:
                Q = c(np.linspace(a, b, m)); ch = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; pr = ch / ch[-1]
            X = fit_tan(Q, pr, U, p, T0, T1)
            res.append((round(np.abs(X - tgt).max(), 6), m, nm))
    res.sort(); print(tag, res[:3])
test('c_s4_kr1', curve(P, [0,0,0,1,2,2,2], 3))
test('c_s2', curve(P, [0,0,0,1,2,2,2], 3))
test('c_s1', curve(P, [0,0,0,1,2,2,2], 3))
test('c_s8', curve(P, [0,0,0,1,2,2,2], 3))
test('e_lin_s4', curve(P, [0,1,2,3,4], 1))
