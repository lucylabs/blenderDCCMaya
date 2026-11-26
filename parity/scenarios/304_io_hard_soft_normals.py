"""File interop: a cylinder softened at 30 deg (caps hard, sides soft) plus one hardened side edge: per-corner normals."""
PARITY = {'import': ['fbx', 'obj', 'abc'], 'reexport': ['fbx', 'obj'], 'dump': ['normals']}

import maya.cmds as cmds

cyl = cmds.polyCylinder(r=1, h=2, sx=8, sy=1)[0]
cmds.polySoftEdge(cyl, angle=30)
cmds.polySoftEdge(cyl + ".e[16]", angle=0)
cmds.select(clear=True)
