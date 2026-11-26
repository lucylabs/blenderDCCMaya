"""Deform > Proximity Wrap (proximityWrap + -addDrivers): a dense plane driven by a 1x1 plane whose corner moves."""
PARITY = {"limit": "Maya's proximityWrap surface mode (wrapMode 1, the default) is its own binding: driven points take the bent driver's rotation and leave its surface (vertex 14 x 1.083, z 0.007). probes/p59: wrapMode 0 (offset) / 2 (snap) give the Blender Surface Deform result the kit uses (vertex 14 (1, 0.477, 0)), and maxDrivers, falloffScale, smoothInfluences don't change the surface result here, so it isn't a falloff setting", "issues": [112], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

drv_geo = cmds.polyPlane(w=2, h=2, sx=4, sy=4, n="driven")[0]
drv = cmds.polyPlane(w=2.2, h=2.2, sx=1, sy=1, n="driver")[0]
pw = cmds.proximityWrap(drv_geo)[0]
cmds.proximityWrap(pw, edit=True, addDrivers=cmds.listRelatives(drv, shapes=True))
cmds.move(0, 1, 0, drv + ".vtx[3]", r=True)
out_pw = pw
out_type = cmds.nodeType(pw)
