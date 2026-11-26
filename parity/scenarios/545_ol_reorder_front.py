"""Outliner order: group of three cubes, reorder -front on the last child; listRelatives -children order."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cubes = [cmds.polyCube(n=n)[0] for n in ("a", "b", "c")]
g = cmds.group(cubes, n="grp")
out_before = cmds.listRelatives(g, children=True)
cmds.reorder("c", front=True)
out_after = cmds.listRelatives(g, children=True)
