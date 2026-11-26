"""Display > Animation > Joint Size (jointDisplayScale 2)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Animation/Joint Size...']}

import maya.cmds as cmds

cmds.select(clear=True)
j = cmds.joint(n="j")
cmds.select(clear=True)
cmds.jointDisplayScale(2.0)
out_scale = cmds.jointDisplayScale(q=True)
