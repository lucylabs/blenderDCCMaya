"""Deform > Wrap > Remove Influence (RemoveWrapInfluence) of the second wrap driver."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Deform/Wrap/Remove Influence']}

import maya.cmds as cmds
import maya.mel as mel

drv_geo = cmds.polyPlane(w=2, h=2, sx=4, sy=4, n="driven")[0]
drv = cmds.polyPlane(w=2.2, h=2.2, sx=1, sy=1, n="driver")[0]
drv2 = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n="driver2")[0]
cmds.move(0, 0.1, 0, drv2)
cmds.select(drv_geo, drv)
mel.eval("CreateWrap")
cmds.select(drv_geo, drv2)
mel.eval("AddWrapInfluence")
cmds.select(drv_geo, drv2)
mel.eval("RemoveWrapInfluence")
cmds.move(0, 1, 0, drv2 + ".vtx[0]", r=True)
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (drv_geo, i), world=True) for i in (0, 6, 12, 24)]
