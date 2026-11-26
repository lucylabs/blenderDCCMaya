"""Trax Editor > Create > Pose (pose -name pose1) of a character, then the cube moved and the pose applied."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Create/Pose']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.move(1, 2, 0, c)
ch = cmds.character(c + ".translateX", c + ".translateY", n="char1")
out_p = cmds.pose(ch, name="pose1")
cmds.move(5, 5, 0, c)
cmds.pose(ch, apply=True, name="pose1")
out_all = cmds.pose(ch, q=True, allPoses=True)
out_t = cmds.getAttr(c + ".translate")
