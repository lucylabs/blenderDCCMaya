"""UV Editor > Edit > Pin Selection (polyPinUV -value 1) on four UVs."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Edit/Pin Selection']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyPinUV(c + ".map[0:3]", value=1)
out_pin = cmds.polyPinUV(c + ".map[0:5]", q=True, value=True)
