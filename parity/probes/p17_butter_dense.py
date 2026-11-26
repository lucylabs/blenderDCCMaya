"""Butterworth with samplingRate 240 (output every 0.1 frame) on flat-end curves, to recover the end padding."""
from mhelp import *
def go(tag, vals, tan='auto', sr=240):
    new(); c = cmds.polyCube(n='b')[0]
    for i, v in enumerate(vals):
        cmds.setKeyframe(c, at='tx', t=i + 1, v=v, itt=tan, ott=tan)
    src = [cmds.getAttr(c + '.tx', t=1 + i * 0.1) for i in range(int((len(vals) - 1) * 10) + 1)]
    cmds.filterCurve(c + '.tx', filter='butterworth', sr=sr)
    show(tag, dict(src=[round(x, 12) for x in src], v=[round(x, 12) for x in cmds.keyframe(c, at='tx', q=True, vc=True)],
                   t=[round(x, 9) for x in cmds.keyframe(c, at='tx', q=True, tc=True)]))
go('ramp_auto', [float(i) for i in range(21)])
go('ramp_end_flat', [0.0] * 10 + [float(i) for i in range(1, 12)], 'flat')
go('ramp_lin', [float(i) for i in range(21)], 'linear')
go('ramp_flat', [float(i) for i in range(21)], 'flat')
