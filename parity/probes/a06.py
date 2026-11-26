from a05 import *
import json
g = np.array(json.load(open('../golden/621_nc_rebuild_linear8.json'))['nurbs']['curveShape1']['cvs'])
c = curve(P, [0,0,0,1,2,2,2], 3)
U = full([0,1,2,3,4,5,6,7,8], 1) / 8.0
a, b = 0, 2; d1 = c.derivative(); T0 = d1(a)/np.linalg.norm(d1(a)); T1 = d1(b)/np.linalg.norm(d1(b))
res = []
for m in list(range(9, 100)) + [200, 1000, 5000]:
    prm = np.linspace(0, 1, m)
    for nm in ('arc', 'chordunif'):
        if nm == 'arc': Q = c(at_arclen(c, prm)); pr = prm
        else:
            Q = c(np.linspace(a, b, m)); ch = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; pr = ch/ch[-1]
        X = fit_tan(Q, pr, U, 1, T0, T1)
        res.append((round(np.abs(X-g).max(), 6), m, nm))
res.sort(); print(res[:5])
X = fit_tan(c(at_arclen(c, np.linspace(0,1,5000))), np.linspace(0,1,5000), U, 1, T0, T1); print(np.round(X-g,4))
