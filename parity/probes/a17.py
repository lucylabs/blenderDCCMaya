from a05 import fit_tan
from ana import *
R = load('p01_rebuild_basic.out')
P = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]
c = curve(P, [0,0,0,1,2,2,2], 3)
d1 = c.derivative(); T0 = d1(0)/np.linalg.norm(d1(0)); T1 = d1(2)/np.linalg.norm(d1(2))
tt, dd = arclen_table(c, 400001)
def span_len(a, b): return np.interp(b, tt, dd) - np.interp(a, tt, dd)
print('span arc lengths', span_len(0,1), span_len(1,2), 'chords', np.linalg.norm(c(1)-c(0)), np.linalg.norm(c(2)-c(1)))
for tag in ('c_s1', 'c_s2', 'b_tol0.01', 'c_s8'):
    r = R[tag]; p = r['deg']; U = full(r['knots'], p); U = U/U[-1]; tgt = np.array(r['cvs']); res = []
    for k1 in range(3, 40):
        for k2 in range(3, 40):
            t = np.r_[np.linspace(0, 1, k1+1)[:-1], np.linspace(1, 2, k2+1)]
            Q = c(t)
            ch = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; ch /= ch[-1]
            X = fit_tan(Q, ch, U, p, T0, T1); res.append((np.abs(X-tgt).max(), k1, k2, 'chord'))
            ar = np.interp(t, tt, dd) / dd[-1]
            X = fit_tan(Q, ar, U, p, T0, T1); res.append((np.abs(X-tgt).max(), k1, k2, 'arc'))
    res.sort(); print(tag, res[:3])
