"""Butterworth filterCurve: impulse / step / ramp responses, cutoff and samplingRate variations, tangent types."""
from mhelp import *
def anim(tag, vals, times=None, tan='auto', **kw):
    new(); c = cmds.polyCube(n='b')[0]
    times = times or list(range(1, len(vals) + 1))
    for t, v in zip(times, vals):
        cmds.setKeyframe(c, at='tx', t=t, v=v, itt=tan, ott=tan)
    try:
        cmds.filterCurve(c + '.tx', filter='butterworth', **kw)
    except Exception as e:
        print(tag, 'FAILED', e); return
    ts = cmds.keyframe(c, at='tx', q=True, tc=True); vs = cmds.keyframe(c, at='tx', q=True, vc=True)
    show(tag, dict(t=[round(x, 6) for x in ts], v=[round(x, 9) for x in vs],
                   itt=cmds.keyTangent(c, at='tx', q=True, itt=True), ott=cmds.keyTangent(c, at='tx', q=True, ott=True)))
print('fps', cmds.currentUnit(q=True, t=True))
imp = [0.0] * 21; imp[10] = 1.0
anim('imp_lin', imp, tan='linear')
anim('imp_auto', imp, tan='auto')
anim('imp_spline', imp, tan='spline')
anim('imp_step', imp, tan='step')
anim('step_lin', [0.0] * 10 + [1.0] * 11, tan='linear')
anim('ramp_lin', [float(i) for i in range(21)], tan='linear')
anim('imp_lin_cf3', imp, tan='linear', cof=3)
anim('imp_lin_cf1', imp, tan='linear', cof=1)
anim('imp_lin_cf11', imp, tan='linear', cof=11)
anim('imp_lin_sr48', imp, tan='linear', sr=48)
anim('imp_lin_sr12', imp, tan='linear', sr=12)
anim('imp_lin_sr100', imp, tan='linear', sr=100)
anim('imp_sparse', [0, 0, 1, 0, 0], times=[1, 5, 9, 13, 17], tan='linear')
anim('imp_long', [0.0] * 30 + [1.0] + [0.0] * 30, tan='linear')
anim('const_lin', [1.0] * 11, tan='linear')
anim('two', [0.0, 1.0], tan='linear')
anim('three', [0.0, 1.0, 0.0], tan='linear')
anim('frac', [0, 1, 0, 0, 0], times=[1, 2.5, 4, 5.5, 7], tan='linear')
