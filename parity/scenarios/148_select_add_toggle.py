"""select -add / -tgl / -d / -af on four cubes: ls -sl order after each step."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
c = cmds.polyCube()[0]
d = cmds.polyCube()[0]
cmds.select(a)
cmds.select(c, add=True)
out_add = cmds.ls(sl=True)
cmds.select(a, b, tgl=True)
out_toggle = cmds.ls(sl=True)
cmds.select(c, d=True)
out_deselect = cmds.ls(sl=True)
cmds.select(d, af=True)
out_add_first = cmds.ls(sl=True)
