"""Toon > Set Camera Background Color > front (the camera's backgroundColor)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Toon/Set Camera Background Color/front']}

import maya.cmds as cmds

cmds.setAttr("frontShape.backgroundColor", 0.2, 0.4, 0.6, type="double3")
out_bg = cmds.getAttr("frontShape.backgroundColor")
