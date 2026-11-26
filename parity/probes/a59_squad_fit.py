"""Test Shoemake squad (kit squad_controls, ends = own neighbour) against a58 samples (Maya euler xyz -> quaternion)."""
import json, math, sys
sys.path.insert(0, '../../kit/src/allset/operators')
import numpy as np
from scipy.spatial.transform import Rotation as R
D = {l.split(' ', 1)[0]: json.loads(l.split(' ', 1)[1]) for l in open('a58_squad.out')}
def q_of(e):   # Maya xyz rotate order: R = Rx then Ry then Rz (extrinsic xyz)
    w = R.from_euler('xyz', e, degrees=True).as_quat()   # x y z w
    return (w[3], w[0], w[1], w[2])
# kit maths (copied API, bpy-free module)
import importlib.util
spec = importlib.util.spec_from_file_location('gc', '../../kit/src/allset/operators/graph_curves_203.py')
src = open('../../kit/src/allset/operators/graph_curves_203.py').read()
start = src.index('# --- quaternion maths'); end = src.index('def fit_segment')
ns = {'math': math}
code = compile(src[start:end], 'gc', 'exec')
exec(code, ns)   # probe-only (scratch analysis), not kit code
for name, d in D.items():
    keys = d['keys']; T = [k[0] for k in keys]
    Q = ns['continuous']([q_of(k[1]) for k in keys])
    f = ns['segment_function'](Q, 'SQUAD')
    worst = 0
    for s in d['samples']:
        t = s[0]; i = max(0, min(len(T) - 2, next(j for j in range(len(T) - 1) if t <= T[j + 1] + 1e-9)))
        u = (t - T[i]) / (T[i + 1] - T[i])
        q = np.array(f(i, u)); m = np.array(q_of(s[1:]))
        err = min(np.abs(q - m).max(), np.abs(q + m).max())
        worst = max(worst, err)
    print(name, 'worst quat err', worst)
print('--- variants')
mul, conj, log_, exp_, slerp = ns['_mul'], ns['_conj'], ns['_log'], ns['_exp'], ns['slerp']
def ctrl(Q, variant):
    out = []; n = len(Q)
    for i, q in enumerate(Q):
        nxt = Q[i + 1] if i + 1 < n else q; prv = Q[i - 1] if i > 0 else q
        if variant == 'left':
            a, b = log_(mul(nxt, conj(q))), log_(mul(prv, conj(q)))
            out.append(mul(exp_(tuple(-(x + y) / 4 for x, y in zip(a, b))), q))
        else:
            a, b = log_(mul(conj(q), nxt)), log_(mul(conj(q), prv))
            out.append(mul(q, exp_(tuple(-(x + y) / 4 for x, y in zip(a, b)))))
    return out
for variant in ('right', 'left'):
    for name, d in D.items():
        keys = d['keys']; T = [k[0] for k in keys]
        Q = ns['continuous']([q_of(k[1]) for k in keys]); C = ctrl(Q, variant)
        errs = {}
        for s in d['samples']:
            t = s[0]; i = max(0, min(len(T) - 2, next(j for j in range(len(T) - 1) if t <= T[j + 1] + 1e-9)))
            u = (t - T[i]) / (T[i + 1] - T[i])
            q = np.array(slerp(slerp(Q[i], Q[i + 1], u), slerp(C[i], C[i + 1], u), 2 * u * (1 - u))); m = np.array(q_of(s[1:]))
            errs[i] = max(errs.get(i, 0), min(np.abs(q - m).max(), np.abs(q + m).max()))
        print(variant, name, {k: round(v, 6) for k, v in errs.items()})
print('--- fit middle control')
from scipy.optimize import least_squares
for name in ('k3', 'k3even'):
    d = D[name]; keys = d['keys']; T = [k[0] for k in keys]
    for flip in (True, False):
        Q = ns['continuous']([q_of(k[1]) for k in keys]) if flip else [q_of(k[1]) for k in keys]
        C = ctrl(Q, 'right')
        def res(v, seg):
            c1 = mul(Q[1], exp_((0.0,) + tuple(v)))
            CC = [C[0], c1, C[2]]
            r = []
            for s in d['samples']:
                t = s[0]
                i = max(0, min(len(T) - 2, next(j for j in range(len(T) - 1) if t <= T[j + 1] + 1e-9)))
                if seg is not None and i != seg: continue
                u = (t - T[i]) / (T[i + 1] - T[i])
                q = np.array(slerp(slerp(Q[i], Q[i + 1], u), slerp(CC[i], CC[i + 1], u), 2 * u * (1 - u))); m = np.array(q_of(s[1:]))
                r += list(q - m if np.dot(q, m) > 0 else q + m)
            return r
        a, b = log_(mul(conj(Q[1]), Q[2])), log_(mul(conj(Q[1]), Q[0]))
        vs = np.array([-(x + y) / 4 for x, y in zip(a, b)])[1:]
        for seg in (0, 1, None):
            f = least_squares(res, vs, args=(seg,))
            print(name, flip, seg, 'fit v', np.round(f.x, 6), 'shoemake', np.round(vs, 6), 'cost', f.cost, 'a', np.round(a[1:], 4), 'b', np.round(b[1:], 4))
print('--- fit both controls per segment')
for name in ('k3', 'k4'):
    d = D[name]; keys = d['keys']; T = [k[0] for k in keys]
    Q = [q_of(k[1]) for k in keys]
    for seg in range(len(T) - 1):
        q0, q1 = Q[seg], Q[seg + 1]
        if np.dot(q0, q1) < 0: q1c = tuple(-x for x in q1)
        else: q1c = q1
        def res(v):
            a = mul(q0, exp_((0.0,) + tuple(v[:3]))); b = mul(q1c, exp_((0.0,) + tuple(v[3:])))
            r = []
            for s in d['samples']:
                t = s[0]
                if not (T[seg] - 1e-9 <= t <= T[seg + 1] + 1e-9): continue
                u = (t - T[seg]) / (T[seg + 1] - T[seg])
                q = np.array(slerp(slerp(q0, q1c, u), slerp(a, b, u), 2 * u * (1 - u))); m = np.array(q_of(s[1:]))
                r += list(q - m if np.dot(q, m) > 0 else q + m)
            return r
        f = least_squares(res, np.zeros(6))
        L = log_(mul(conj(q0), q1c))
        print(name, seg, 'a', np.round(f.x[:3], 5), 'b', np.round(f.x[3:], 5), 'cost', f.cost, 'log01', np.round(L[1:], 5), 'dot', np.dot(q0, q1))
print('--- spherical bezier (de Casteljau) fit per segment')
def bez(p0, p1, p2, p3, u):
    a, b, c = slerp(p0, p1, u), slerp(p1, p2, u), slerp(p2, p3, u)
    return slerp(slerp(a, b, u), slerp(b, c, u), u)
FITS = {}
for name in ('k3', 'k4', 'k3even'):
    d = D[name]; keys = d['keys']; T = [k[0] for k in keys]
    Q = ns['continuous']([q_of(k[1]) for k in keys])
    for seg in range(len(T) - 1):
        q0, q1 = Q[seg], Q[seg + 1]
        def res(v):
            a = mul(q0, exp_((0.0,) + tuple(v[:3]))); b = mul(q1, exp_((0.0,) + tuple(v[3:])))
            r = []
            for s in d['samples']:
                t = s[0]
                if not (T[seg] - 1e-9 <= t <= T[seg + 1] + 1e-9): continue
                u = (t - T[seg]) / (T[seg + 1] - T[seg])
                q = np.array(bez(q0, a, b, q1, u)); m = np.array(q_of(s[1:]))
                r += list(q - m if np.dot(q, m) > 0 else q + m)
            return r
        L = np.array(log_(mul(conj(q0), q1))[1:])
        f = least_squares(res, np.r_[L / 3, -L / 3])
        FITS[(name, seg)] = f.x
        print(name, seg, 'a', np.round(f.x[:3], 5), 'b', np.round(f.x[3:], 5), 'cost', f.cost, 'L/3', np.round(L / 3, 5))
print('--- middle tangent candidates')
def lg(q): return np.array(log_(q)[1:])
def rot_local(q, w):   # world-frame pure vector w -> q's local frame: q^-1 w q
    return np.array(mul(mul(conj(q), (0.0,) + tuple(w)), q)[1:])
for name, i in (('k3', 1), ('k4', 1), ('k4', 2)):
    d = D[name]; Q = ns['continuous']([q_of(k[1]) for k in d['keys']])
    qp, q, qn = Q[i - 1], Q[i], Q[i + 1]
    target = FITS[(name, i)][:3]
    Ln, Lp = lg(mul(conj(q), qn)), lg(mul(conj(q), qp))
    c = {}
    c['(Ln-Lp)/6'] = (Ln - Lp) / 6
    c['log(qp^-1 qn)/6 local qp->q'] = None
    w = lg(mul(qn, conj(qp)))      # world-frame rotation from qp to qn
    c['world(qn qp^-1)/6 ->local'] = rot_local(q, w) / 6
    w2 = lg(mul(conj(qp), qn))     # in qp's frame
    c['qp-frame(qp^-1 qn)/6'] = w2 / 6
    # rotation half-way: slerp-based
    mid = slerp(qp, qn, 0.5)
    c['local of mid frame'] = rot_local(q, np.array(mul(mul(mid, (0.0,) + tuple(w2)), conj(mid))[1:])) / 6
    for k, v in c.items():
        if v is not None: print(name, i, k, np.round(v, 5), 'target', np.round(target, 5), 'ratio', np.round(target / v, 4))
print('--- euler-control hypothesis')
for name in ('k3',):
    d = D[name]; E = [np.array(k[1], float) for k in d['keys']]; Q = ns['continuous']([q_of(e) for e in E])
    for frac in (1/6, 1/3):
        c = q_of(E[0] + (E[1] - E[0]) * frac)
        print(frac, np.round(lg(mul(conj(Q[0]), c)), 5), 'target', np.round(FITS[('k3', 0)][:3], 5))
    # middle: euler tangent (E2 - E0)/2 per segment-unit, /3 -> control euler
    for frac in (1/6, 1/3):
        c = q_of(E[1] + (E[2] - E[0]) * frac / 2 * 1)
        print('mid', frac, np.round(lg(mul(conj(Q[1]), c)), 5), 'target', np.round(FITS[('k3', 1)][:3], 5))
print('--- decompose target = a Ln + b Lp + c Ln x Lp')
for name, i in (('k3', 1), ('k4', 2)):
    d = D[name]; Q = ns['continuous']([q_of(k[1]) for k in d['keys']])
    qp, q, qn = Q[i - 1], Q[i], Q[i + 1]
    Ln, Lp = lg(mul(conj(q), qn)), lg(mul(conj(q), qp))
    M = np.c_[Ln, Lp, np.cross(Ln, Lp)]
    x = np.linalg.solve(M, FITS[(name, i)][:3])
    print(name, i, np.round(x, 5), '|Ln|', np.linalg.norm(Ln), '|Lp|', np.linalg.norm(Lp), 'T', d['keys'][i-1][0], d['keys'][i][0], d['keys'][i+1][0])
print('--- 4D euclidean control candidates')
for name, i in (('k3', 1), ('k4', 2), ('k3', 0)):
    d = D[name]; Q = [np.array(x) for x in ns['continuous']([q_of(k[1]) for k in d['keys']])]
    q = Q[i]
    tgt = FITS[(name, i)][:3]
    if i == 0:
        cands = {'q+(qn-q)/3': q + (Q[1] - q) / 3, 'q+(qn-q)/6': q + (Q[1] - q) / 6}
    else:
        qp, qn = Q[i - 1], Q[i + 1]
        cands = {k: q + (qn - qp) * f for k, f in (('1/6', 1/6), ('1/4', 1/4), ('1/3', 1/3), ('1/5', 0.2), ('0.19', 0.19))}
    for k, c in cands.items():
        c = c / np.linalg.norm(c)
        print(name, i, k, np.round(lg(mul(conj(tuple(q)), tuple(c))), 5), 'target', np.round(tgt, 5))
print('--- magnitude: |target| vs tangent-plane projection of 4D difference')
for name, i in (('k3', 1), ('k4', 1), ('k4', 2), ('k3', 0), ('k4', 3), ('k3', 2)):
    d = D[name]; Q = [np.array(x) for x in ns['continuous']([q_of(k[1]) for k in d['keys']])]
    n = len(Q); q = Q[i]
    seg = i if i < n - 1 else i - 1
    v = FITS[(name, seg)][:3] if i < n - 1 else -FITS[(name, seg)][3:]
    qp = Q[i - 1] if i > 0 else None; qn = Q[i + 1] if i + 1 < n else None
    diff = (qn if qn is not None else q) - (qp if qp is not None else q)
    dt = diff - q * np.dot(q, diff)
    ang_n = math.acos(min(1, abs(np.dot(q, Q[i + 1])))) if qn is not None else None
    ang_p = math.acos(min(1, abs(np.dot(q, Q[i - 1])))) if qp is not None else None
    print(name, i, '|v|', round(np.linalg.norm(v), 5), '|dt|', round(np.linalg.norm(dt), 5), 'ratio', round(np.linalg.norm(v) / np.linalg.norm(dt), 5), 'angles', ang_p, ang_n)
print('--- angle qp..qn')
for name, i in (('k3', 1), ('k4', 2)):
    d = D[name]; Q = [np.array(x) for x in ns['continuous']([q_of(k[1]) for k in d['keys']])]
    phi = math.acos(min(1, abs(np.dot(Q[i - 1], Q[i + 1]))))
    v = np.linalg.norm(FITS[(name, i)][:3])
    print(name, i, 'phi', phi, 'phi/6', phi / 6, '|v|', v, 'v/phi', v / phi, 'sum/6', (math.acos(abs(np.dot(Q[i-1],Q[i]))) + math.acos(abs(np.dot(Q[i],Q[i+1])))) / 6)
print('--- lambda in c ~ q + lambda (qn - qp)')
for name, i in (('k3', 1), ('k4', 2), ('k4', 1)):
    d = D[name]; Q = [np.array(x) for x in ns['continuous']([q_of(k[1]) for k in d['keys']])]
    q, qp, qn = Q[i], Q[i - 1], Q[i + 1]
    dd = qn - qp; r = np.dot(q, dd); dt = np.linalg.norm(dd - q * r)
    al = np.linalg.norm(FITS[(name, i)][:3]); ta = math.tan(al)
    lam = ta / (dt - ta * r)
    print(name, i, 'lambda', lam, 'r', r, '|d|', np.linalg.norm(dd), '|dt|', dt)
print('--- Shoemake 1985 Bezier: a_n = Bisect(Double(q_{n-1}, q_n), q_{n+1}), b_n = Double(a_n, q_n), controls at 1/3')
def double(p, q): return tuple(2 * np.dot(p, q) * np.array(q) - np.array(p))
def bisect(p, q):
    v = np.array(p) + np.array(q); return tuple(v / np.linalg.norm(v))
for name, d in D.items():
    keys = d['keys']; T = [k[0] for k in keys]
    Q = ns['continuous']([q_of(k[1]) for k in keys]); n = len(Q)
    A, B = [], []
    for i in range(n):
        qp = Q[i - 1] if i > 0 else Q[i]; qn = Q[i + 1] if i + 1 < n else Q[i]
        a = bisect(double(qp, Q[i]), qn) if i + 1 < n else None
        if i + 1 == n:
            a = bisect(double(qp, Q[i]), Q[i])   # last key: its own next
        A.append(slerp(Q[i], a, 1 / 3)); B.append(slerp(Q[i], double(a, Q[i]), 1 / 3))
    worst = 0
    for s in d['samples']:
        t = s[0]; i = max(0, min(n - 2, next(j for j in range(n - 1) if t <= T[j + 1] + 1e-9)))
        u = (t - T[i]) / (T[i + 1] - T[i])
        q = np.array(bez(Q[i], A[i], B[i + 1], Q[i + 1], u)); m = np.array(q_of(s[1:]))
        worst = max(worst, min(np.abs(q - m).max(), np.abs(q + m).max()))
    print(name, 'worst', worst)
