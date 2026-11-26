"""Workflow: shape with a lattice then bake. Cylinder, lattice 2x4x2, top lattice points scaled and moved, then the
history is deleted (the shape keeps the deformation)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCylinder(r=1, h=4, sx=12, sy=8, n="vase")[0]
ffd, lat, base = cmds.lattice(c, divisions=(2, 4, 2), objectCentered=True)
cmds.scale(1.6, 1, 1.6, lat + ".pt[0:1][3][0:1]", relative=True)
cmds.move(0, 0.5, 0, lat + ".pt[0:1][3][0:1]", r=True)
cmds.scale(0.6, 1, 0.6, lat + ".pt[0:1][1][0:1]", relative=True)
cmds.delete(c, constructionHistory=True)
out_exists = cmds.objExists(lat)
out_bbox = cmds.exactWorldBoundingBox(c)
