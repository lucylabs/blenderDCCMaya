"""proximityWrap (579 setup): driven points vs maxDrivers / falloffScale / wrapMode / smoothInfluences, and with the
driver corner moved in-plane only."""
from mhelp import *
def pts(s):
    f = om.MFnMesh(om.MSelectionList().add(s).getDagPath(0))
    return [[round(c, 5) for c in (p.x, p.y, p.z)] for p in f.getPoints(om.MSpace.kWorld)]
def run(attrs=None, move=(0, 1, 0)):
    new()
    g = cmds.polyPlane(w=2, h=2, sx=4, sy=4, n='driven')[0]
    d = cmds.polyPlane(w=2.2, h=2.2, sx=1, sy=1, n='driver')[0]
    pw = cmds.proximityWrap(g)[0]
    cmds.proximityWrap(pw, edit=True, addDrivers=cmds.listRelatives(d, shapes=True))
    for k, v in (attrs or {}).items():
        try:
            cmds.setAttr(pw + '.' + k, v)
        except Exception as e:
            print('ERR', k, e)
    cmds.move(move[0], move[1], move[2], d + '.vtx[3]', r=True)
    return pw, pts(g)
pw, p = run()
show('default', p)
show('attrs', {a: cmds.getAttr(pw + '.' + a) for a in cmds.listAttr(pw, k=True) or [] if not isinstance(cmds.getAttr(pw + '.' + a), list)})
for name, attrs in (('maxDrivers1', {'maxDrivers': 1}), ('falloff0.1', {'falloffScale': 0.1}),
                    ('falloff10', {'falloffScale': 10}), ('smooth0', {'smoothInfluences': 0}),
                    ('mode0', {'wrapMode': 0}), ('mode2', {'wrapMode': 2}), ('mode3', {'wrapMode': 3})):
    show(name, run(attrs)[1])
show('inplane', run(move=(0.3, 0, 0))[1])
