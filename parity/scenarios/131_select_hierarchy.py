"""Select > Hierarchy (select -hi) on a nested group: every node below it, shapes included, in order."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
c = cmds.polySphere()[0]
inner = cmds.group(b, c, n="inner")
outer = cmds.group(a, inner, n="outer")
cmds.select(outer, hierarchy=True)
out_sel = cmds.ls(sl=True)
