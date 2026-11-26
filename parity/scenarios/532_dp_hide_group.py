"""Display > Hide on a group: only the group's visibility goes off (children keep visibility 1); ls -visible."""
PARITY = {"issues": [223], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
g = cmds.group(a, b, n="grp")
cmds.hide(g)
out_vis = [cmds.getAttr(n + ".visibility") for n in (a, b, g)]
out_visible = sorted(cmds.ls(["boxA", "boxB", "grp"], visible=True))
