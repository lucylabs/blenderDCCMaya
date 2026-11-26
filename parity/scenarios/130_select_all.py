"""Select > All (select -all) with two meshes and a locator: ls -sl and the selected transforms."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polySphere(r=0.5)[0]
cmds.move(2, 0, 0, b)
loc = cmds.spaceLocator()[0]
cmds.select(all=True)
out_sel = cmds.ls(sl=True)
out_sel_transforms = cmds.ls(sl=True, transforms=True)
