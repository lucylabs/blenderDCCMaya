"""polyBevel3 -fraction 0.1 -oaf 1 whole object: the width (fraction base) on simple meshes: planes 1x1 / 2x2 / 3x3,
cubes 1 / 2 / 3 divisions, a cube with one face extruded (sx 1 and sx 3), each as all points before / after."""
from mhelp import *
def pts(s):
    f = om.MFnMesh(om.MSelectionList().add(s).getDagPath(0))
    return [[round(c, 6) for c in (p.x, p.y, p.z)] for p in f.getPoints()]
def run(tag, mk, extrude=None):
    new(); t = mk()
    if extrude:
        cmds.polyExtrudeFacet([t + '.f[%d]' % i for i in extrude], keepFacesTogether=False, localTranslateZ=1.0)
    before = pts(t)
    cmds.polyBevel3(t, fraction=0.1, offsetAsFraction=True, segments=1)
    show(tag, dict(before=before, after=pts(t)))
run('plane1', lambda: cmds.polyPlane(w=1, h=1, sx=1, sy=1)[0])
run('plane2', lambda: cmds.polyPlane(w=1, h=1, sx=2, sy=2)[0])
run('plane3', lambda: cmds.polyPlane(w=1, h=1, sx=3, sy=3)[0])
run('cube1', lambda: cmds.polyCube(w=1, h=1, d=1)[0])
run('cube2', lambda: cmds.polyCube(w=1, h=1, d=1, sx=2, sy=2, sz=2)[0])
run('cube3', lambda: cmds.polyCube(w=1, h=1, d=1, sx=3, sy=1, sz=3)[0])
run('cube1_ext', lambda: cmds.polyCube(w=1, h=1, d=1)[0], extrude=[3])
run('cube3_ext1', lambda: cmds.polyCube(w=1, h=1, d=1, sx=3, sy=1, sz=3)[0], extrude=[15])
run('cube3_ext_center', lambda: cmds.polyCube(w=1, h=1, d=1, sx=3, sy=1, sz=3)[0], extrude=[19])
