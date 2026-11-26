"""Select All by Type style queries (ls -type mesh / nurbsCurve / joint / locator / transform, -geometry)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
crv = cmds.circle()[0]
cmds.select(clear=True)
j = cmds.joint(p=(0, 0, 0))
loc = cmds.spaceLocator()[0]
_startup = ("persp", "top", "front", "side")
out_mesh = cmds.ls(type="mesh")
out_curves = cmds.ls(type="nurbsCurve")
out_joints = cmds.ls(type="joint")
out_locators = cmds.ls(type="locator")
out_transforms = [t for t in cmds.ls(type="transform") if not t.startswith(_startup)]
out_geometry = cmds.ls(geometry=True)
