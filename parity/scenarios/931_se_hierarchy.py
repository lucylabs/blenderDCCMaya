"""Select > Hierarchy (select -hierarchy) on a group of two cubes, one nested."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Hierarchy']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
inner = cmds.group(b, n="inner")
top = cmds.group(a, inner, n="outer")
cmds.select(top, hierarchy=True)
out_sel = sorted(cmds.ls(sl=True))
