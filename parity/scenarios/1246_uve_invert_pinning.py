"""UV Editor > Edit > Invert Pinning (polyPinUV -operation 2) on UVs 0-5 with 0-3 pinned."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Edit/Invert Pinning']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyPinUV(c + ".map[0:3]", value=1)
cmds.polyPinUV(c + ".map[0:5]", operation=2)
out_pin = cmds.polyPinUV(c + ".map[0:5]", q=True, value=True)
