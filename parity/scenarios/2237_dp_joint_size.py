"""Display > Animation > IK/FK Joint Size (jointDisplayScale 2.5)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Animation/IK/FK Joint Size...']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 3, 0), n="j2")
j3 = cmds.joint(p=(0, 6, 0), n="j3")
cmds.jointDisplayScale(2.5)
out_v = cmds.jointDisplayScale(q=True)
cmds.jointDisplayScale(1)
