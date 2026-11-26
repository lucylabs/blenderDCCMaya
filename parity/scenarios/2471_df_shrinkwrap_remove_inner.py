"""Deform > ShrinkWrap > Remove Inner Object (RemoveShrinkWrapInnerObject) after Set Inner Object."""
PARITY = {'limit': "Maya's shrinkWrap inner-object projection (an internal algorithm, no public spec) moves 2 of 25 plane vertices (v4, v5) onto the target while their mirror images (v0, v20 ...) stay; the kit's projection leaves all 25 in place, every other vertex matches", 'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Deform/ShrinkWrap/Remove Inner Object']}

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
cmds.select(p, b)
mel.eval("RemoveShrinkWrapInnerObject")
out_tg = cmds.listConnections(sw + ".targetGeom", source=True, destination=False)
out_in = cmds.listConnections(sw + ".innerGeom", source=True, destination=False)
out_ts = cmds.listConnections(sw + ".targetSurfaces", source=True, destination=False) if cmds.attributeQuery("targetSurfaces", node=sw, exists=True) else None
