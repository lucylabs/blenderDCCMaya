from ana import *
R = load('p09_rsurf.out')
def row(tag, j=2):
    r = R[tag]; return np.array(r['cvs']).reshape(r['nu'], r['nv'], 3)[:, j, :], r
inp, ri = row('bump1_u_in'); out, ro = row('bump1_u')
c = BSpline(full(ri['ku'], 3), inp, 3); U = full(ro['ku'], 3)
res = []
def fit(prm, w=None):
    M = basis_matrix(U, 3, prm); Q = c(prm)
    if w is not None: M = M * np.sqrt(w)[:, None]; Q = Q * np.sqrt(w)[:, None]
    return np.linalg.lstsq(M, Q, rcond=None)[0]
for m in range(5, 200):
    res.append((np.abs(fit(np.linspace(0, 1, m)) - out).max(), m, 'unif'))
    res.append((np.abs(fit((np.arange(m) + .5) / m) - out).max(), m, 'mid'))
for k in range(1, 40):
    for br in (np.linspace(0, 1, 4), np.linspace(0, 1, 3), np.unique(np.r_[np.linspace(0,1,4), np.linspace(0,1,3)])):
        prm = np.r_[np.concatenate([np.linspace(a, b, k + 1)[:-1] for a, b in zip(br, br[1:])]), 1.0]
        res.append((np.abs(fit(prm) - out).max(), k, 'perspan%d' % len(br)))
        x, w = np.polynomial.legendre.leggauss(k)
        prm = np.concatenate([(a+b)/2 + (b-a)/2*x for a, b in zip(br, br[1:])]); ww = np.concatenate([(b-a)/2*w for a, b in zip(br, br[1:])])
        if len(prm) >= 5:
            res.append((np.abs(fit(prm, ww) - out).max(), k, 'gauss%d' % len(br)))
res.sort(key=lambda r: r[0]); print(res[:6])
o = BSpline(U, out, 3)
t = np.linspace(0, 1, 100001); dlt = (o(t) - c(t))[:, 1]
z = t[np.where(np.diff(np.sign(dlt)))[0]]; print('zeros of y-diff', z)
G = greville(U, 3); M = basis_matrix(U, 3, G); X = np.linalg.solve(M, c(G)); print('greville interp err', np.abs(X - out).max())
print('end diff', dlt[0], dlt[-1])
