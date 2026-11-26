"""sculpt stretch: is the inside test bound at creation?  (a) sculpt on a sphere moved -0.8 first (sculptor at the
sphere centre) vs the 473 setup; (b) sculptor scaled 0.5 before / after; (c) radius 1 sphere, sculptor moved in y;
(d) a sphere r 0.5 with a default sculptor moved 0.8; points (world) and sculptor matrices."""
from mhelp import *
def pts(s):
    f = om.MFnMesh(om.MSelectionList().add(s).getDagPath(0))
    return [[round(c, 5) for c in (p.x, p.y, p.z)] for p in f.getPoints(om.MSpace.kWorld)]
def mk(r=1.0):
    new(); return cmds.polySphere(r=r, sx=12, sy=8, n='s')[0]
s = mk(); r = cmds.sculpt(s); show('created_radius', [cmds.getAttr('sphereShape1.radius'), cmds.xform(r[1], q=True, ws=True, m=True)])
show('created_pts', pts(s))
s = mk(); r = cmds.sculpt(s); cmds.move(0.8, 0, 0, r[1]); cmds.move(0, 0, 0, r[1]); show('moved_back', pts(s))
s = mk(); r = cmds.sculpt(s); cmds.scale(0.5, 0.5, 0.5, r[1]); show('scaled05', pts(s))
s = mk(); r = cmds.sculpt(s); cmds.scale(0.5, 0.5, 0.5, r[1]); cmds.move(0.8, 0, 0, r[1]); show('scaled05_dx08', pts(s))
s = mk(); r = cmds.sculpt(s); cmds.move(0, 0.8, 0, r[1]); show('dy08', pts(s))
s = mk(0.5); r = cmds.sculpt(s); show('r05_radius', [cmds.getAttr('sphereShape1.radius'), cmds.xform(r[1], q=True, ws=True, m=True)]); cmds.move(0.8, 0, 0, r[1]); show('r05_dx08', pts(s))
s = mk(); r = cmds.sculpt(s); cmds.move(5, 0, 0, r[1]); show('dx5', pts(s))
s = mk(); r = cmds.sculpt(s); cmds.setAttr('sphereShape1.radius', 0.5); show('rad05', pts(s))
s = mk(); r = cmds.sculpt(s); cmds.move(0.8, 0, 0, r[2]); show('origin_dx08', pts(s))
s = mk(); cmds.move(-0.8, 0, 0, s); cmds.makeIdentity(s, apply=True, t=1); r = cmds.sculpt(s)
show('pre_moved_created', [cmds.xform(r[1], q=True, ws=True, t=True), cmds.xform(r[2], q=True, ws=True, t=True)])
cmds.move(0, 0, 0, r[1]); show('pre_moved', pts(s))
