"""Edit > Delete a group: its children go too."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
c = cmds.polyCube()[0]
grp = cmds.group(a, b, n="grp")
cmds.delete(grp)
out_exists = [cmds.objExists(n) for n in (a, b, c, grp)]
