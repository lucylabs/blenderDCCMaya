"""Edit > Duplicate Special, Instance leaf nodes (duplicate -ilf) of a moved group with a cube."""
PARITY = {'limit': "two Blender objects can't share a name", "issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
grp = cmds.group(cube, n="grp")
cmds.move(0, 2, 0, grp)
out_dup = cmds.duplicate(grp, instanceLeaf=True)
cmds.move(3, 0, 0, out_dup[0])
out_children = cmds.listRelatives(out_dup[0], children=True)
out_parents_of_shape = cmds.listRelatives("pCubeShape1", allParents=True)
