"""Outliner order: reorder -relative 2 then -relative -1 (moves past the end clamp)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cubes = [cmds.polyCube(n=n)[0] for n in ("a", "b", "c", "d", "e")]
g = cmds.group(cubes, n="grp")
cmds.reorder("b", relative=2)
out_r2 = cmds.listRelatives(g, children=True)
cmds.reorder("e", relative=-3)
out_rm3 = cmds.listRelatives(g, children=True)
cmds.reorder("c", relative=10)
out_r10 = cmds.listRelatives(g, children=True)
