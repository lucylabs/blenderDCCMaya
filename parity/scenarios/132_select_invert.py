"""Select > Inverse (InvertSelection) with one of three cubes selected."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

import maya.mel as mel

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
c = cmds.polyCube()[0]
cmds.select(b)
mel.eval("InvertSelection")
out_sel = cmds.ls(sl=True)
