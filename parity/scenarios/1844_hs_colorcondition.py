"""Hypershade > Create > Color Utilities > Color Condition (shadingNode -asUtility colorCondition): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Color Utilities/Color Condition']}

import maya.cmds as cmds

cmds.loadPlugin("lookdevKit", quiet=True)
n = cmds.shadingNode("colorCondition", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['colorA', 'alphaA', 'colorB', 'condition']}
