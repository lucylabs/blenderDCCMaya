"""UV Editor > Edit > Unpin Selection (polyPinUV -operation 1) on two of four pinned UVs."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Edit/Unpin Selection']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyPinUV(c + ".map[0:3]", value=1)
cmds.polyPinUV(c + ".map[0:1]", operation=1)
out_pin = cmds.polyPinUV(c + ".map[0:5]", q=True, value=True)
