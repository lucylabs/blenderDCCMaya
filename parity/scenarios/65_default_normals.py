"""Default normals of a cylinder and of a soft-edged (30 deg) cube: per face-corner normals. Note: in headless mayapy a fresh polyCylinder reports every edge hard (polyInfo -ev); confirm against GUI Maya before treating the side-normal difference as a kit bug."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["normals"], "accepted": "Cylinder side normals not compared: headless mayapy reports every edge of a fresh polyCylinder hard (polyInfo -ev, flat side normals); GUI Maya shows soft sides with hard cap rims, which the kit builds (decision 2026-11-24)", "accepted_skip": {"normals": ["pCylinderShape1"]}}

import maya.cmds as cmds

cyl = cmds.polyCylinder(sx=8)[0]
cube = cmds.polyCube()[0]
cmds.move(3, 0, 0, cube)
cmds.polySoftEdge(cube, angle=30, ch=1)
