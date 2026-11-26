from proto import *
import proto
R = load('p04_rebuild_periodic.out')
class Rat:
    def __init__(s, cvs, mk, p, w):
        s.h = curve([tuple(np.array(c)*wi) + (wi,) for c, wi in zip(cvs, w)], mk, p); s.t = s.h.t; s.k = p
    def __call__(s, t):
        H = s.h(t); return H[..., :3] / H[..., 3:4]
    def derivative(s):
        return lambda t: (s(t + 1e-7) - s(t - 1e-7)) / 2e-7 if 0 < t < 1 else ((s(t+1e-7)-s(t))/1e-7 if t == 0 else (s(t)-s(t-1e-7))/1e-7)
_curve = proto.curve
def run(tag, cvs, mk, p, s, d, w=None):
    if w: proto.curve = lambda *a: Rat(cvs, mk, p, w)
    X, s2 = rebuild(cvs, mk, p, s, d); proto.curve = _curve
    tgt = np.array(R[tag]['cvs']); print(tag, np.abs(X - tgt).max() if X.shape == tgt.shape else (X.shape, tgt.shape))
P = [(0,0,0),(2,3,0),(4,-1,0),(6,2,0),(8,0,0)]
run('helix', [(1,0,0),(0,1,.5),(-1,0,1),(0,-1,1.5),(1,0,2),(0,1,2.5)], [0,0,0,1,2,3,3,3], 3, 5, 3)
run('rat', [(0,0,0),(1,1,0),(2,0,0)], [0,0,1,1], 2, 2, 3, [1, .5, 1])
run('tiny', [tuple(np.array(c)*.01) for c in P], [0,0,0,1,2,2,2], 3, 4, 3)
run('sq_s4', [(0,0,0),(2,0,0),(2,2,0),(0,2,0),(0,0,0)], [0,1,2,3,4], 1, 4, 3)
run('C_d1s2kr1', P, [0,0,0,1,2,2,2], 3, 2, 1)
run('C_d2s1kr1', P, [0,0,0,1,2,2,2], 3, 1, 2)
run('C_d5s3', P, [0,0,0,1,2,2,2], 3, 3, 5)
run('C_d7s1', P, [0,0,0,1,2,2,2], 3, 1, 7)
