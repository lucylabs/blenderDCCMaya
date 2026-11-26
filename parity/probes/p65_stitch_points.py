"""stitchSurfacePoints: which inputs Maya accepts (CV corners / edge CVs / surface points u[][]), what it returns
and where the points end up."""
from mhelp import *
def mk():
    new()
    a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]
    cmds.move(4.5, 0.5, 0, b)
    return a, b
def run(tag, items, **kw):
    a, b = mk()
    try:
        r = cmds.stitchSurfacePoints(*[s % dict(a=a, b=b) for s in items], **kw)
        ok = True
    except Exception as e:
        r = str(e); ok = False
    d = dict(ok=ok, r=r)
    if ok:
        try:
            for s in cmds.ls(type='nurbsSurface'):
                d[s] = srf(s)['cvs']
            d['tf'] = cmds.ls(transforms=True)
            d['hist'] = {s: cmds.listHistory(s) for s in ('srfA', 'srfB') if cmds.objExists(s)}
        except Exception as e:
            d['dumperr'] = str(e)
    show(tag, d)
run('cv_corner', ['%(a)s.cv[4][0]', '%(b)s.cv[0][0]'], ch=True)
run('cv_corner_noch', ['%(a)s.cv[4][0]', '%(b)s.cv[0][0]'], ch=False)
run('uv_edge', ['%(a)s.u[1][0.5]', '%(b)s.u[0][0.5]'], ch=True)
run('uv_corner', ['%(a)s.u[1][0]', '%(b)s.u[0][0]'], ch=True)
run('uv_edge_noch', ['%(a)s.u[1][0.5]', '%(b)s.u[0][0.5]'], ch=False)
