"""Hypershade > Create > Color Utilities > Float Logic (shadingNode -asUtility floatLogic): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Color Utilities/Float Logic']}

import maya.cmds as cmds

cmds.loadPlugin("lookdevKit", quiet=True)
n = cmds.shadingNode("floatLogic", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['floatA', 'floatB', 'operation']}
