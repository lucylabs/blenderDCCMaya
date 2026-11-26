"""Unparent (parent -world) puts the object at the end of the world list; group goes where its first member was."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

for n in ("a", "b", "c", "d"):
    cmds.polyCube(n=n)
cam = ("persp", "top", "front", "side")
g = cmds.group("b", "c", n="grp")
out_after_group = [n for n in cmds.ls(assemblies=True) if n not in cam]
cmds.parent("b", world=True)
out_after_unparent = [n for n in cmds.ls(assemblies=True) if n not in cam]
out_grp = cmds.listRelatives(g, children=True)
