from a10 import *
from scipy.optimize import minimize_scalar
from scipy.interpolate import BSpline
L = 2 + 2**.5
def Q(prm): return Zc(at_arclen(Zc, prm))
def bez(a, u):
    P = np.array([[0,0,0],[a,0,0],[3-a,1,0],[3,1,0]]); return BSpline(np.r_[0,0,0,0,1,1,1,1], P, 3)(u)
u = np.linspace(0, 1, 20001); Qu = Q(u)
f = lambda a: ((bez(a, u) - Qu)**2).sum()
print('L2 cont', minimize_scalar(f, bounds=(0, 3), method='bounded', options={'xatol': 1e-12}).x, 'target 1.322276944')
# closest-point (geometric) error
from scipy.spatial import cKDTree
dense = Zc(np.linspace(0, 3, 30001)); tree = cKDTree(dense)
g = lambda a: (tree.query(bez(a, u))[0]**2).sum()
print('geom pts->Z', minimize_scalar(g, bounds=(0, 3), method='bounded', options={'xatol': 1e-12}).x)
def h(a):
    bd = bez(a, np.linspace(0,1,20001)); t2 = cKDTree(bd); return (t2.query(dense)[0]**2).sum()
print('geom Z->bez', minimize_scalar(h, bounds=(0, 3), method='bounded', options={'xatol': 1e-12}).x)
print('max-dev', minimize_scalar(lambda a: tree.query(bez(a, u))[0].max(), bounds=(0, 3), method='bounded', options={'xatol': 1e-12}).x)
