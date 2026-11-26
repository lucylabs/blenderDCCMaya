"""filterCurve -f simplify: resulting keys, tangent types / angles / weights on simple curves and tolerances."""
from mhelp import *
def go(tag, vals, times=None, tan='auto', weighted=False, **kw):
    new(); c = cmds.polyCube(n='b')[0]
    times = times or list(range(1, len(vals) + 1))
    for t, v in zip(times, vals):
        cmds.setKeyframe(c, at='tx', t=t, v=v, itt=tan, ott=tan)
    if weighted: cmds.keyTangent(c, at='tx', weightedTangents=True)
    try:
        cmds.filterCurve(c + '.tx', filter='simplify', **kw)
    except Exception as e:
        print(tag, 'FAILED', e); return
    q = lambda **f: cmds.keyTangent(c, at='tx', q=True, **f)
    show(tag, dict(t=cmds.keyframe(c, at='tx', q=True, tc=True), v=[round(x, 9) for x in cmds.keyframe(c, at='tx', q=True, vc=True)],
                   itt=q(itt=True), ott=q(ott=True), ia=[round(x, 6) for x in q(inAngle=True)], oa=[round(x, 6) for x in q(outAngle=True)],
                   iw=[round(x, 6) for x in q(inWeight=True)], ow=[round(x, 6) for x in q(outWeight=True)],
                   wt=cmds.keyTangent(c, at='tx', q=True, weightedTangents=True),
                   ev=[round(cmds.getAttr(c + '.tx', t=1 + i * 0.5), 6) for i in range(int((times[-1] - 1) * 2) + 1)]))
noisy = [0, 0.4, 1.1, 1.3, 2.2, 2.0, 3.1, 3.4, 4.6, 4.2, 5.0, 5.3, 6.4, 6.1, 7.0, 7.6, 8.2, 8.0, 9.1, 9.5]
bump = [t * 0.5 + (2.0 if t == 10 else 0.0) for t in range(1, 21)]
go('noisy_tt05_tol01', noisy, tto=0.05, tol=0.1)
go('noisy_default', noisy)
go('bump_tt05', bump, tto=0.05)
go('bump_default', bump)
go('line_lin', [t * 0.5 for t in range(1, 21)], tan='linear')
go('line_auto', [t * 0.5 for t in range(1, 21)])
go('bump_lin', bump, tan='linear')
for tol in (0.001, 0.01, 0.05, 0.1, 0.3, 1.0):
    go('noisy_tol%g' % tol, noisy, tol=tol)
for tt in (0.01, 0.5, 1, 2, 5):
    go('noisy_tt%g' % tt, noisy, tto=tt)
go('sine', [__import__('math').sin(i * 0.4) for i in range(20)])
go('sine_tol001', [__import__('math').sin(i * 0.4) for i in range(20)], tol=0.001)
go('flat', [1.0] * 10)
go('imp', [0.0] * 10 + [1.0] + [0.0] * 10)
