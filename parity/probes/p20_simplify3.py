"""Simplify on 3-key curves: removal threshold of the middle key vs its offset, spacing, tol, tto."""
from mhelp import *
import json
c = None
def kept(times, vals, **kw):
    global c
    if c: cmds.delete(c)
    c = cmds.polyCube(n='b')[0]
    for t, v in zip(times, vals):
        cmds.setKeyframe(c, at='tx', t=t, v=v)
    cmds.filterCurve(c + '.tx', filter='simplify', **kw)
    return cmds.keyframe(c, at='tx', q=True, tc=True)
new()
res = {}
for d in (1, 2, 4):
    for slope in (0.0, 1.0):
        for tol in (0.01, 0.1):
            for tto in (0.05, 0.5, 1.0, 3.0):
                lo, hi = 0.0, 4.0     # bisection on the offset at which the middle key is kept
                if len(kept([1, 1 + d, 1 + 2 * d], [0, slope * d + hi, 2 * slope * d], tol=tol, tto=tto)) == 2:
                    res['d%g_s%g_tol%g_tto%g' % (d, slope, tol, tto)] = '>4'; continue
                for _ in range(30):
                    mid = (lo + hi) / 2
                    if len(kept([1, 1 + d, 1 + 2 * d], [0, slope * d + mid, 2 * slope * d], tol=tol, tto=tto)) == 3: hi = mid
                    else: lo = mid
                res['d%g_s%g_tol%g_tto%g' % (d, slope, tol, tto)] = round(hi, 6)
for k, v in res.items(): print(k, v)
