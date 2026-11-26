"""Deform > Wrap (CreateWrap) then the driver transform is moved and scaled: deformed positions."""
PARITY = {"issues": [112], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

drv_geo = cmds.polyCube(w=1, h=1, d=1, sx=2, sy=2, sz=2, n="driven")[0]
drv = cmds.polyCube(w=1.2, h=1.2, d=1.2, n="driver")[0]
cmds.select(drv_geo, drv)
mel.eval("CreateWrap")
cmds.move(0.5, 0, 0, drv, r=True)
cmds.scale(1, 2, 1, drv)
out_wrap = cmds.ls(type="wrap")
