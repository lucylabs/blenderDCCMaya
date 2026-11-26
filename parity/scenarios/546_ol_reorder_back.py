"""Outliner order: reorder -back on the first child of a group of four."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cubes = [cmds.polyCube(n=n)[0] for n in ("a", "b", "c", "d")]
g = cmds.group(cubes, n="grp")
cmds.reorder("a", back=True)
out_after = cmds.listRelatives(g, children=True)
