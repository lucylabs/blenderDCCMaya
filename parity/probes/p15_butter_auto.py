"""Butterworth on auto-tangent curves: the source curve sampled every 0.1 frame (also outside the keys) and the result."""
from mhelp import *
def go(tag, vals, **kw):
    new(); c = cmds.polyCube(n='b')[0]
    for i, v in enumerate(vals):
        cmds.setKeyframe(c, at='tx', t=i + 1, v=v)
    src = [cmds.getAttr(c + '.tx', t=1 + i * 0.1 - 3) for i in range(int((len(vals) - 1 + 6) * 10) + 1)]
    cmds.filterCurve(c + '.tx', filter='butterworth', **kw)
    show(tag, dict(src=[round(x, 12) for x in src], v=[round(x, 12) for x in cmds.keyframe(c, at='tx', q=True, vc=True)],
                   t=cmds.keyframe(c, at='tx', q=True, tc=True)))
go('noisy', [0, 0.4, 1.1, 1.3, 2.2, 2.0, 3.1, 3.4, 4.6, 4.2, 5.0, 5.3, 6.4, 6.1, 7.0, 7.6, 8.2, 8.0, 9.1, 9.5])
go('imp', [0.0] * 10 + [1.0] + [0.0] * 10)
go('ramp_end', [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11])
go('quad', [((i - 3) ** 2) * 0.1 for i in range(15)])
