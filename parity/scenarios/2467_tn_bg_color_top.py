"""Toon > Set Camera Background Color > top (the camera's backgroundColor)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Toon/Set Camera Background Color/top']}

import maya.cmds as cmds

cmds.setAttr("topShape.backgroundColor", 0.2, 0.4, 0.6, type="double3")
out_bg = cmds.getAttr("topShape.backgroundColor")
