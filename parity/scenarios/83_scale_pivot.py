"""scale -r 2 2 2 -p 1 0 0 on a cube, then scale -a 1 3 1."""
PARITY = {'limit': 'one pivot per object (Maya keeps scale -p in the scale-pivot translate)', "issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.scale(2, 2, 2, cube, r=True, p=(1, 0, 0))
out_t = cmds.getAttr(cube + ".translate")[0]
out_s = cmds.getAttr(cube + ".scale")[0]
cmds.scale(1, 3, 1, cube, a=True)
out_s2 = cmds.getAttr(cube + ".scale")[0]
out_bbox = cmds.exactWorldBoundingBox(cube)
