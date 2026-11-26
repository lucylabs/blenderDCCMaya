"""Ungroup an inner group: its children move up to the outer group."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

a = cmds.polyCube()[0]
inner = cmds.group(a, n="inner")
outer = cmds.group(inner, n="outer")
cmds.move(1, 0, 0, inner)
cmds.move(0, 1, 0, outer)
cmds.ungroup(inner)
out_parent = cmds.listRelatives(a, parent=True)
out_t = cmds.getAttr(a + ".translate")[0]
