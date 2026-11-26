import numpy as np
from scipy.optimize import minimize_scalar
def Q(u): return np.where(u[:, None] < .5, np.c_[2*u, 0*u], np.c_[np.ones_like(u), 2*u-1])
def C(a, u):  # d1, knots 0,1/3,2/3,1; cvs (0,0),(a,0),(1,1-a),(1,1)
    P = np.array([[0,0],[a,0],[1,1-a],[1,1]]); s = np.minimum((u*3).astype(int), 2); t = u*3 - s
    return P[s]*(1-t)[:, None] + P[s+1]*t[:, None]
for m in [4,5,6,7,8,9,10,11,12,13,16,20,100,10000]:
    u = np.linspace(0, 1, m)
    a = minimize_scalar(lambda a: ((C(a,u)-Q(u))**2).sum(), bounds=(0,1), method='bounded', options={'xatol':1e-12}).x
    print(m, a)
print('target', 0.727272704, 8/11)
