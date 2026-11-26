"""Mirror by scale -1 X, then Freeze Transformations: normals and vertex order of the frozen mesh."""
PARITY = {'limit': 'one pivot per object (Maya keeps scale -p in the scale-pivot translate)', "issues": [], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube(w=2)[0]
cmds.move(2, 0, 0, cube)
cmds.scale(-1, 1, 1, cube, p=(0, 0, 0))
out_t = cmds.getAttr(cube + ".translate")[0]
cmds.makeIdentity(cube, apply=True, t=1, r=1, s=1, n=0)
out_s = cmds.getAttr(cube + ".scale")[0]
