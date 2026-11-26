"""polyBevel3 -fraction 0.1 -oaf 1 (segments 1) on the whole mesh: bevel width (distance the new vertices slide from the
old corner) vs object scale, divisions, extruded legs (400_wf_table steps one at a time)."""
from mhelp import *
def pts(s):
    f = om.MFnMesh(om.MSelectionList().add(s).getDagPath(0))
    return [[round(c, 5) for c in (p.x, p.y, p.z)] for p in f.getPoints()]
def run(tag, sx=3, sz=3, scale=(4, 0.3, 2), legs=True, ltz=2.5, frac=0.1):
    new(); t = cmds.polyCube(w=1, h=1, d=1, sx=sx, sy=1, sz=sz)[0]
    cmds.scale(scale[0], scale[1], scale[2], t)
    if legs:
        cmds.polyExtrudeFacet([t + '.f[%d]' % i for i in (15, 17, 21, 23)], keepFacesTogether=False, localTranslateZ=ltz)
    before = pts(t)
    cmds.polyBevel3(t, fraction=frac, offsetAsFraction=True, segments=1)
    after = pts(t)
    # local-space: vertices on the top face (y = 0.5): sorted unique x and z
    xs = sorted(set(p[0] for p in after if abs(p[1] - 0.5) < 1e-4))
    zs = sorted(set(p[2] for p in after if abs(p[1] - 0.5) < 1e-4))
    show(tag, dict(xs=xs, zs=zs, nb=len(before), na=len(after)))
run('table')
run('nolegs', legs=False)
run('unscaled_legs', scale=(1, 1, 1))
run('unscaled_nolegs', scale=(1, 1, 1), legs=False)
run('legs1', ltz=1.0)
run('legs05', ltz=0.5)
run('legs10', ltz=10.0)
run('s111_legs1', scale=(1, 1, 1), ltz=1.0)
run('frac02', frac=0.2)
