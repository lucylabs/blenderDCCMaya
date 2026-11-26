"""Simplify: is the middle of 3 keys (offset 1, flat ends) kept, vs spacing d and timeTolerance; also scale tests."""
from mhelp import *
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
for d in (1, 1.2, 1.5, 1.8, 2, 2.5, 3, 4, 8, 20):
    row = []
    for tto in (0.01, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.75, 1, 2):
        row.append(len(kept([1, 1 + d, 1 + 2 * d], [0, 1, 0], tto=tto)))
    print('d', d, row)
for scale in (0.01, 1, 100):
    print('vscale', scale, len(kept([1, 3, 5], [0, scale, 0], tto=0.05)), len(kept([1, 3, 5], [0, 2*scale + 0.03*scale, 4*scale], tto=0.05)), len(kept([1, 3, 5], [0, 2*scale + 0.05*scale, 4*scale], tto=0.05)))
print('5 keys', kept([1, 2, 3, 4, 5], [0, 1, 0, 1, 0], tto=0.05), kept([1, 3, 5, 7, 9], [0, 1, 0, 1, 0], tto=0.05))
print('t offset', kept([101, 103, 105], [0, 1, 0], tto=0.05), kept([0.5, 2.5, 4.5], [0, 1, 0], tto=0.05))
print('asym', [len(kept([1, 1 + a, 5], [0, 1, 0], tto=0.05)) for a in (0.5, 1, 1.5, 2, 2.5, 3, 3.5)])
