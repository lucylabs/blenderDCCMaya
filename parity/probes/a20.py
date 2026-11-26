from ana import *
import math
R = load('p07_smooth_s.out'); R.update(load('p05_smooth.out')); R.update(load('p06_smooth_impulse.out'))
def jumps_row(U, p, n, u):
    out = np.zeros(n)
    for j in range(n):
        c = np.zeros(n); c[j] = 1; d = BSpline(U, c, p).derivative(p)
        out[j] = d(u + 1e-9) - d(u - 1e-9)
    return out
def smooth(cvs, mk, p, s, sel=None):
    P = np.array(cvs, float); n = len(P); U = full(mk, p)
    inner = list(mk[p - 1:len(mk) - p + 1])[1:-1]
    start = p // 2 + 1
    rows = {start + q: jumps_row(U, p, n, u) for q, u in enumerate(inner)}
    if sel is not None: rows = {i: r for i, r in rows.items() if i in sel}
    passes, frac = (1, s) if s <= 1 else (math.ceil(s) - 1, 1.0)
    for _ in range(passes):
        D = {i: -(r @ P) / r[i] / 3.0 for i, r in rows.items()}
        for i, dv in D.items(): P[i] += frac * dv
    return P
def chk(tag, cvs, mk, p, s, sel=None):
    X = smooth(cvs, mk, p, s, sel); print(tag, np.abs(X - np.array(R[tag]['cvs'])).max())
N = 13
for s in (0.1, 0.5, 1, 1.5, 2.5, 3.5, 4, 10):
    pts = [(i, 0, 0) for i in range(N)]; pts[6] = (6, 1, 0); chk('ctr_s%g' % s, pts, [0,0]+list(range(11))+[10,10], 3, s)
for d, mk in ((2, [0]+list(range(12))+[11]), (5, [0]*4+list(range(9))+[8]*4)):
    pts = [(i, 0, 0) for i in range(N)]; pts[6] = (6, 1, 0); chk('deg%d' % d, pts, mk, d, 1)
pts = [(i, 0, 0) for i in range(9)]; pts[4] = (4, 1, 0); chk('nonuni', pts, [0,0,0,1,3,4,5,8,9,9,9], 3, 1)
ZZ = [(0, 0, 0), (1, 2, 0), (2, -2, 0), (3, 2, 0), (4, -2, 0), (5, 2, 0), (6, 0, 0)]; zk = [0,0,0,1,2,3,4,4,4]
for s in (0.5, 1, 3, 5, 10, 20, 100): chk('zz_s%g' % s, ZZ, zk, 3, s)
chk('zz_cv3', ZZ, zk, 3, 10, {3}); chk('zz_cv2', ZZ, zk, 3, 1, {2})
