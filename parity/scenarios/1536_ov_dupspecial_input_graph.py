"""Edit > Duplicate Special, Duplicate Input Graph (duplicate -rr -un) on a cube with history."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Duplicate Special']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setAttr("polyCube1.width", 2)
d = cmds.duplicate(c, rr=True, un=True)
out_d = d
out_hist = sorted(cmds.ls(type="polyCube"))
cmds.setAttr("polyCube2.height", 3)
