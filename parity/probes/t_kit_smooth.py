"""Check the kit's curves_math_fit.smooth_curve against the recorded Maya smoothCurve probes."""
from kitmath import load as kload
from ana import load
import numpy as np
cf = kload('curves_math_fit')
R = load('p07_smooth_s.out'); R.update(load('p05_smooth.out'))
def chk(tag, cvs, mk, p, s, sel=None):
    X = cf.smooth_curve(cvs, mk, p, s, sel); e = np.abs(np.array(X) - np.array(R[tag]['cvs'])).max(); print('%-10s %.1e' % (tag, e)); return e
N = 13; w = 0
for s in (0.1, 0.5, 1, 1.5, 2.5, 3.5, 4, 10):
    pts = [(i, 0, 0) for i in range(N)]; pts[6] = (6, 1, 0); w = max(w, chk('ctr_s%g' % s, pts, [0,0]+list(range(11))+[10,10], 3, s))
for d, mk in ((2, [0]+list(range(12))+[11]), (5, [0]*4+list(range(9))+[8]*4)):
    pts = [(i, 0, 0) for i in range(N)]; pts[6] = (6, 1, 0); w = max(w, chk('deg%d' % d, pts, mk, d, 1))
pts = [(i, 0, 0) for i in range(9)]; pts[4] = (4, 1, 0); w = max(w, chk('nonuni', pts, [0,0,0,1,3,4,5,8,9,9,9], 3, 1))
ZZ = [(0, 0, 0), (1, 2, 0), (2, -2, 0), (3, 2, 0), (4, -2, 0), (5, 2, 0), (6, 0, 0)]; zk = [0,0,0,1,2,3,4,4,4]
for s in (0.5, 1, 3, 5, 10, 20, 100): w = max(w, chk('zz_s%g' % s, ZZ, zk, 3, s))
w = max(w, chk('zz_cv3', ZZ, zk, 3, 10, {3})); w = max(w, chk('zz_cv1_5', ZZ, zk, 3, 1, {1, 2, 3, 4, 5}))
print('WORST', w)
