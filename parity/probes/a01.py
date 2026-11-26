from ana import *
R = load('p01_rebuild_basic.out')
P = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]
def test(tag, cin, p_in):
    r = R[tag]; p = r['deg']; U = full(r['knots'], p); n = len(r['cvs'])
    tgt = np.array(r['cvs'])
    c = cin
    for name, prm in [('greville', greville(U, p)), ('uniform', np.linspace(0, 1, n))]:
        u = at_arclen(c, prm)
        Q = c(u)
        M = basis_matrix(U, p, prm)
        X = np.linalg.solve(M, Q)
        print(tag, name, 'interp err', np.abs(X - tgt).max())
test('e_lin_s4', curve(P, [0,1,2,3,4], 1), 1)
test('c_s4_kr1', curve(P, [0,0,0,1,2,2,2], 3), 3)
test('c_s2', curve(P, [0,0,0,1,2,2,2], 3), 3)
test('c_s8', curve(P, [0,0,0,1,2,2,2], 3), 3)
