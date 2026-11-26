import numpy as np
from scipy.optimize import minimize_scalar
from scipy.interpolate import BSpline
from a10 import Zc, at_arclen
T = 1.322276944
f = np.linspace(0, 1, 2001); Qf = Zc(at_arclen(Zc, f, 200001))
def bez(a): return BSpline(np.r_[0,0,0,0,1,1,1,1], np.array([[0,0,0],[a,0,0],[3-a,1,0],[3,1,0]]), 3)
obj = lambda a: ((bez(a)(at_arclen(bez(a), f, 20001)) - Qf)**2).sum()
print('arc-arc', minimize_scalar(obj, bounds=(0.5, 2.5), method='bounded', options={'xatol': 1e-10}).x, T)
# iterative: param of samples = arclen fraction; fit; then param correction by output arc length (fixed point)
