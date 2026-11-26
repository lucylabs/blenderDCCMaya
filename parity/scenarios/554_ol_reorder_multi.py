"""reorder -front on two children at once (their relative order is kept)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cubes = [cmds.polyCube(n=n)[0] for n in ("a", "b", "c", "d")]
g = cmds.group(cubes, n="grp")
cmds.reorder("c", "d", front=True)
out_after = cmds.listRelatives(g, children=True)
