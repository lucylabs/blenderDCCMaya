"""UV Editor > Edit > Unpin All (polyPinUV -unpinned) after pinning four UVs."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Edit/Unpin All']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyPinUV(c + ".map[0:3]", value=1)
cmds.polyPinUV(c, unpinned=True)
out_pin = cmds.polyPinUV(c + ".map[0:5]", q=True, value=True)
