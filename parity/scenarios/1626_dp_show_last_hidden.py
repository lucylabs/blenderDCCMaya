"""Display > Show > Show Last Hidden (showLastHidden) after hiding the box and then the ball."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/Show Last Hidden']}

import maya.cmds as cmds
import maya.mel as mel

box = cmds.polyCube(n="box")[0]
cmds.move(-3, 0, 0, box)
ball = cmds.polySphere(n="ball")[0]
cmds.move(3, 0, 0, ball)
tube = cmds.polyCylinder(n="tube")[0]
cmds.move(0, 0, -6, tube)
plain = cmds.polyPlane(n="plain")[0]
cmds.move(0, 0, 6, plain)
srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0))[0]
cmds.move(0, 0, 3, srf)
crv = cmds.curve(n="crv", d=3, p=[(0, 0, -3), (1, 1, -3), (2, 0, -3), (3, 1, -3)])
cmds.select(clear=True)
ja = cmds.joint(n="ja", p=(0, 0, 0))
jb = cmds.joint(n="jb", p=(0, 2, 1))
jc = cmds.joint(n="jc", p=(0, 4, 0))
ikh = cmds.ikHandle(n="ikh", sj=ja, ee=jc)[0]
cmds.select(clear=True)
loc = cmds.spaceLocator(n="loc")[0]
cam = cmds.camera()[0]
cmds.move(0, 5, 10, cam)
cmds.select(clear=True)
cl = cmds.cluster(box + ".vtx[0:1]", n="clu")
lt = cmds.lattice(ball, divisions=(2, 2, 2), objectCentered=True, n="lat")
bend = cmds.nonLinear(tube, type="bend", n="bnd")
lamp = cmds.pointLight(n="lamp")
cmds.select(clear=True)
cmds.select(box)
mel.eval("HideSelectedObjects")
cmds.select(ball, crv)
mel.eval("HideSelectedObjects")
mel.eval("ShowLastHidden")
out_vis = {n: cmds.getAttr(n + ".visibility") for n in sorted(cmds.ls(dag=True, transforms=True)) if n not in ("persp", "top", "front", "side")}
