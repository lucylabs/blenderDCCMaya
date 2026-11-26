"""Butterworth on the auto ramp (flat end tangents) at several samplingRates: how does sr change the ends?"""
from mhelp import *
for sr in (24, 30, 48, 60, 80, 120, 240, 480):
    new(); c = cmds.polyCube(n='b')[0]
    for i in range(21):
        cmds.setKeyframe(c, at='tx', t=i + 1, v=float(i))
    cmds.filterCurve(c + '.tx', filter='butterworth', sr=sr)
    show('sr%d' % sr, dict(v=[round(x, 12) for x in cmds.keyframe(c, at='tx', q=True, vc=True)],
                           t=[round(x, 9) for x in cmds.keyframe(c, at='tx', q=True, tc=True)]))
