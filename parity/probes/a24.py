from ana import *
R = load('p10_rsurf_imp.out')
def resp(su, nin, i):
    r = R['imp_su%d_in%d_%d' % (su, nin, i)]; C = np.array(r['cvs']).reshape(r['nu'], r['nv'], 3)[:, 2, :]
    return BSpline(full(r['ku'], 3), C, 3)
def inc(nin, i):
    y = np.zeros(nin + 3); y[i] = 1; kn = [0, 0] + list(np.linspace(0, 1, nin + 1)) + [1, 1]
    return BSpline(full(kn, 3), y, 3)
t = np.linspace(0, 1, 200001)
for su, nin in ((1, 3), (2, 3), (2, 5), (4, 3)):
    D = np.array([resp(su, nin, i)(t)[:, 1] - inc(nin, i)(t) for i in range(nin + 3)])
    s = np.abs(D).max(0); idx = [k for k in range(1, len(t) - 1) if s[k] < s[k-1] and s[k] <= s[k+1] and s[k] < 1e-4]
    print(su, nin, 'common zeros', [(round(t[k], 5), float(s[k])) for k in idx], 'ends', s[0], s[-1])
