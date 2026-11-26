import numpy as np, itertools
def a_of(Q, u):
    B1 = 3*u*(1-u)**2; B2 = 3*u*u*(1-u); B3 = u**3
    S = Q[-1]
    base = np.outer(B2 + B3, S); dirv = np.outer(B1 - B2, [1, 0, 0]); r = Q - base
    return (dirv*r).sum() / (dirv*dirv).sum()
def poly_samples(V, counts, mode):
    pts = []
    for (a, b), k in zip(zip(V, V[1:]), counts):
        for i in range(k):
            pts.append(a + (b - a) * i / k)
    pts.append(V[-1]); Q = np.array(pts)
    ch = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    return Q, ch / ch[-1]
cases = {'Z': ([(0,0,0),(1,0,0),(2,1,0),(3,1,0)], 1.322276944, 1),
         'Z2': ([(0,0,0),(2,0,0),(4,2,0),(6,2,0)], 2.650259041, 2),
         'Zs': ([(0,0,0),(0.5,0,0),(1,0,0),(1.5,.5,0),(2,1,0),(2.5,1,0),(3,1,0)], 1.316608553, 1)}
for name, (V, T, sc) in cases.items():
    V = np.array(V, float); res = []
    nseg = len(V) - 1
    if nseg == 3:
        for k1 in range(1, 60):
            for k2 in range(1, 80):
                Q, u = poly_samples(V, [k1, k2, k1], 0); res.append((abs(a_of(Q, u) - T), k1, k2))
    else:
        for k1 in range(1, 40):
            for k2 in range(1, 50):
                Q, u = poly_samples(V, [k1, k1, k2, k2, k1, k1], 0); res.append((abs(a_of(Q, u) - T), k1, k2))
    res.sort(); print(name, res[:4])
