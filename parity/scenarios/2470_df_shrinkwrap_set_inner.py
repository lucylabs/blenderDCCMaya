"""Deform > ShrinkWrap > Set Inner Object (SetShrinkWrapInnerObject): the wrapped plane, then a cube."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Deform/ShrinkWrap/Set Inner Object'], 'limit': "Maya's inner-object raycast moves 2 of 25 points (vertices 4 and 5) onto the sphere although their rays point away from it (out from the box); the kit's rays leave them, the other 23 match"}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(r=1, sx=12, sy=8, n="target")[0]
p = cmds.polyPlane(w=3, h=3, sx=4, sy=4, n="wrapped")[0]
cmds.move(0, 1.5, 0, p)
cmds.select(p, s)
mel.eval("CreateShrinkWrap")
sw = cmds.ls(type="shrinkWrap")[0]
b = cmds.polyCube(n="box", w=3, h=0.5, d=3)[0]
cmds.select(p, b)
mel.eval("SetShrinkWrapInnerObject")
out_tg = cmds.listConnections(sw + ".targetGeom", source=True, destination=False)
out_in = cmds.listConnections(sw + ".innerGeom", source=True, destination=False)
out_ts = cmds.listConnections(sw + ".targetSurfaces", source=True, destination=False) if cmds.attributeQuery("targetSurfaces", node=sw, exists=True) else None
