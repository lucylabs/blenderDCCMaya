"""Edit Mesh > Duplicate (polyChipOff -duplicate 1 then polySeparate, the menu's default chain) on a cube's top face."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Duplicate']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyChipOff(c + ".f[1]", ch=True, kft=False, dup=True, off=0)
out_sep = cmds.polySeparate(c, rs=True)
