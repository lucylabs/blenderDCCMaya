"""Edit > Ungroup with Parent under world (ungroup -w) on an inner group: its children go to the world."""
PARITY = {"issues": [464, 478], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
inner = cmds.group(cube, n="inner")
cmds.move(1, 0, 0, inner)
outer = cmds.group(inner, n="outer")
cmds.move(0, 2, 0, outer)
cmds.rotate(0, 45, 0, outer)
cmds.ungroup(inner, world=True)
out_parent = cmds.listRelatives(cube, parent=True)
out_t = cmds.getAttr(cube + ".translate")[0]
out_r = cmds.getAttr(cube + ".rotate")[0]
