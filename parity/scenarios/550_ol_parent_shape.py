"""parent -relative -shape: the mesh shape of cube A moved under locator-free transform B (B moved); A keeps no shape."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shp = cmds.listRelatives(a, shapes=True)[0]
b = cmds.group(empty=True, n="holder")
cmds.move(0, 3, 0, b)
cmds.parent(shp, b, relative=True, shape=True)
out_a_shapes = cmds.listRelatives(a, shapes=True)
out_b_shapes = cmds.listRelatives(b, shapes=True)
out_bbox = cmds.exactWorldBoundingBox(b)
