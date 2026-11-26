from ana import *
R = load('p01_rebuild_basic.out')
P = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]
c = curve(P, [0,0,0,1,2,2,2], 3)
t, d = arclen_table(c, 200001); L = d[-1]; print('L', L)
for tag in ('c_s1', 'c_s2', 'b_tol0.01', 'c_s8'):
    r = R[tag]; p = r['deg']; U = full(r['knots'], p); o = BSpline(U, np.array(r['cvs']), p)
    print(tag, 'out L', arclen_table(o)[1][-1])
    for u in np.linspace(0, 1, 9):
        q = o(u)
        # nearest point on input
        P_in = c(t); k = np.argmin(np.linalg.norm(P_in - q, axis=1))
        print('  u %.3f out %s dist %.5f  in t %.4f arcfrac %.4f' % (u, np.round(q, 4), np.linalg.norm(P_in[k]-q), t[k], d[k]/L))
