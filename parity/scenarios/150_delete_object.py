"""Edit > Delete one of three cubes, then create another: names left and the new name."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
c = cmds.polyCube()[0]
cmds.delete(b)
out_left = cmds.ls(type="transform")
out_new = cmds.polyCube()
