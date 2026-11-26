"""Toon > Set Camera Background Color > side (the camera's backgroundColor)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Toon/Set Camera Background Color/side']}

import maya.cmds as cmds

cmds.setAttr("sideShape.backgroundColor", 0.2, 0.4, 0.6, type="double3")
out_bg = cmds.getAttr("sideShape.backgroundColor")
