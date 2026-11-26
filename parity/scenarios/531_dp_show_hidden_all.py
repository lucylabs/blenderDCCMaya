"""Display > Hide on a group child and a cube, then Show > All (showHidden -all); a hidden child of a group stays
under the group."""
PARITY = {"issues": [322, 223], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
c = cmds.polyCube(n="boxC")[0]
g = cmds.group(b, c, n="grp")
cmds.hide(a, c)
out_hidden = [cmds.getAttr(n + ".visibility") for n in (a, b, c, g)]
cmds.showHidden(all=True)
out_shown = [cmds.getAttr(n + ".visibility") for n in (a, b, c, g)]
