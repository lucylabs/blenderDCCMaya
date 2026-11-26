"""Select > Deselect All (select -clear) after selecting two cubes."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Deselect All']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.select(a, b)
cmds.select(clear=True)
out_sel = cmds.ls(sl=True)
