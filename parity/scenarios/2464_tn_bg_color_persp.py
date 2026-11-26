"""Toon > Set Camera Background Color > persp (the camera's backgroundColor)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Toon/Set Camera Background Color/persp']}

import maya.cmds as cmds

cmds.setAttr("perspShape.backgroundColor", 0.2, 0.4, 0.6, type="double3")
out_bg = cmds.getAttr("perspShape.backgroundColor")
