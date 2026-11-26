"""stitchSurfacePoints: find inputs Maya stitches without 'Invalid NURBS surface to stitch': planes with / without
history, degree 1 / 3, replaceOriginal on / off; list the nodes and shapes it leaves."""
from mhelp import *
def mk(ch=True, d=3, u=2, gap=(4.5, 0.5, 0)):
    new()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=u, v=2, d=d, ch=ch)[0]
    b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=u, v=2, d=d, ch=ch)[0]
    cmds.move(*gap, b)
    return a, b
def run(tag, items, mkkw={}, **kw):
    a, b = mk(**mkkw)
    before = set(cmds.ls())
    try:
        r = cmds.stitchSurfacePoints(*[s % dict(a=a, b=b) for s in items], **kw); ok = True
    except Exception as e:
        r = str(e); ok = False
    d = dict(ok=ok, r=r, new={n: cmds.nodeType(n) for n in set(cmds.ls()) - before})
    d['shapes'] = {s: cmds.listRelatives(s, p=True) for s in cmds.ls(type='nurbsSurface')}
    for s in cmds.ls(type='nurbsSurface'):
        try:
            c = srf(s)['cvs']; d[s] = [c[0], c[-1], c[20] if len(c) > 20 else None]
        except Exception as e:
            d[s] = 'ERR ' + str(e)
    show(tag, d)
run('cv_ch', ['%(a)s.cv[4][0]', '%(b)s.cv[0][0]'], ch=True)
run('cv_ch_rpo', ['%(a)s.cv[4][0]', '%(b)s.cv[0][0]'], ch=True, rpo=True)
run('cv_nohist', ['%(a)s.cv[4][0]', '%(b)s.cv[0][0]'], mkkw=dict(ch=False), ch=True)
run('cv_nohist_rpo', ['%(a)s.cv[4][0]', '%(b)s.cv[0][0]'], mkkw=dict(ch=False), ch=True, rpo=True)
run('cv_d1', ['%(a)s.cv[2][0]', '%(b)s.cv[0][0]'], mkkw=dict(d=1), ch=True)
run('uv_nohist', ['%(a)s.u[1][0.5]', '%(b)s.u[0][0.5]'], mkkw=dict(ch=False), ch=True)
