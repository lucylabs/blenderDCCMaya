"""Deform > Wrap (CreateWrap, default options): a 4x4 plane wrapped to a 1x1 plane above it; the driver's vertex
moved: deformed positions."""
PARITY = {"tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

drv_geo = cmds.polyPlane(w=2, h=2, sx=4, sy=4, n="driven")[0]
drv = cmds.polyPlane(w=2.2, h=2.2, sx=1, sy=1, n="driver")[0]
cmds.select(drv_geo, drv)
mel.eval("CreateWrap")
cmds.move(0, 1, 0, drv + ".vtx[3]", r=True)
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (drv_geo, i), world=True) for i in (0, 12, 24)]
