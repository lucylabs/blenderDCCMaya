"""sculpt (defaults) on a 12x8 sphere: sculptor attrs and deformed points as the sculptor moves; a single point probe."""
from mhelp import *
def pts(s):
    f = om.MFnMesh(om.MSelectionList().add(s).getDagPath(0))
    return [[round(c, 5) for c in (p.x, p.y, p.z)] for p in f.getPoints(om.MSpace.kWorld)]
def run(dx, attrs=None, sphere=True):
    new()
    if sphere:
        s = cmds.polySphere(r=1, sx=12, sy=8, n='s')[0]
    else:
        s = cmds.polyPlane(w=4, h=4, sx=8, sy=1, n='s')[0]
    r = cmds.sculpt(s)
    if attrs:
        for k, v in attrs.items():
            cmds.setAttr(r[0] + '.' + k, v)
    cmds.move(dx, 0, 0, r[1])
    return r, pts(s)
r, p0 = run(0.0)
a = {k: cmds.getAttr(r[0] + '.' + k) for k in cmds.listAttr(r[0], k=True) or []}
a.update({k: cmds.getAttr(r[0] + '.' + k) for k in ('mode', 'insideMode', 'maximumDisplacement', 'dropoffType', 'dropoffDistance')})
show('attrs', a)
show('sphere', {k: cmds.getAttr('sphereShape1.' + k) for k in ('radius',)})
show('sculptor_t', cmds.xform(r[1], q=True, ws=True, t=True))
show('sculptor_s', cmds.xform(r[1], q=True, r=True, s=True))
show('origin_t', cmds.xform(r[2], q=True, ws=True, t=True))
for dx in (0.0, 0.3, 0.8, 1.5, 2.5):
    r, p = run(dx)
    show('dx%g' % dx, p)
for md in (0.1, 0.5):
    r, p = run(0.8, {'maximumDisplacement': md})
    show('md%g' % md, p)
r, p = run(0.8, {'dropoffDistance': 0.5})
show('dd0.5', p)
r, p = run(0.8, {'mode': 0})
show('flip', p)
r, p = run(0.8, {'mode': 1})
show('project', p)
r, p = run(0.8, {'insideMode': 0})
show('ring', p)
