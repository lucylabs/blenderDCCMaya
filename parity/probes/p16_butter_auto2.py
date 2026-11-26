"""Butterworth on simple auto-tangent curves: ramp, step, ramp end; source samples + end tangent angles."""
from mhelp import *
def go(tag, vals, tan='auto'):
    new(); c = cmds.polyCube(n='b')[0]
    for i, v in enumerate(vals):
        cmds.setKeyframe(c, at='tx', t=i + 1, v=v, itt=tan, ott=tan)
    src = [cmds.getAttr(c + '.tx', t=1 + i * 0.1 - 3) for i in range(int((len(vals) - 1 + 6) * 10) + 1)]
    ang = cmds.keyTangent(c, at='tx', q=True, outAngle=True)
    cmds.filterCurve(c + '.tx', filter='butterworth')
    show(tag, dict(src=[round(x, 12) for x in src], v=[round(x, 12) for x in cmds.keyframe(c, at='tx', q=True, vc=True)],
                   ang=ang))
go('ramp_auto', [float(i) for i in range(21)])
go('step_auto', [0.0] * 10 + [1.0] * 11)
go('ramp_end_spline', [0.0] * 10 + [float(i) for i in range(1, 12)], 'spline')
go('ramp_end_lin', [0.0] * 10 + [float(i) for i in range(1, 12)], 'linear')
go('ramp_end_flat', [0.0] * 10 + [float(i) for i in range(1, 12)], 'flat')
