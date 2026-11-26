"""Select > All by Type > Polygon Geometry (SelectAllPolygonGeometry) in a mixed scene."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Polygon Geometry']}

import maya.cmds as cmds
import maya.mel as mel

box = cmds.polyCube(n="box")[0]
cmds.move(-3, 0, 0, box)
ball = cmds.polySphere(n="ball")[0]
cmds.move(3, 0, 0, ball)
srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0))[0]
cmds.move(0, 0, 3, srf)
crv = cmds.curve(n="crv", d=3, p=[(0, 0, -3), (1, 1, -3), (2, 0, -3), (3, 1, -3)])
cmds.select(clear=True)
ja = cmds.joint(n="ja", p=(0, 0, 0))
jb = cmds.joint(n="jb", p=(0, 2, 0))
cmds.select(clear=True)
loc = cmds.spaceLocator(n="loc")[0]
cam = cmds.camera()[0]
cmds.move(0, 5, 10, cam)
cmds.select(clear=True)
mel.eval("SelectAllPolygonGeometry")
out_sel = sorted(n for n in cmds.ls(sl=True) if n not in ("persp", "top", "front", "side"))
