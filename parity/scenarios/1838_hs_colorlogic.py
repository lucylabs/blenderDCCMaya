"""Hypershade > Create > Scalar Utilities > Color Logic (shadingNode -asUtility colorLogic): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Scalar Utilities/Color Logic']}

import maya.cmds as cmds

cmds.loadPlugin("lookdevKit", quiet=True)
n = cmds.shadingNode("colorLogic", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['colorA', 'colorB', 'operation']}
