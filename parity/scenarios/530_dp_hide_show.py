"""Display > Hide > Hide Selection (hide) then Display > Show > Show Selection (showHidden) on one of two cubes."""
PARITY = {"issues": [322, 223], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.hide(a)
out_hidden = [cmds.getAttr(a + ".visibility"), cmds.getAttr(b + ".visibility")]
cmds.showHidden(a)
out_shown = [cmds.getAttr(a + ".visibility"), cmds.getAttr(b + ".visibility")]
cmds.hide(b)
