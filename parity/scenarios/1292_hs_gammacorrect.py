"""Hypershade > Create > Color Utilities > Gamma Correct (shadingNode -asUtility gammaCorrect): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Color Utilities/Gamma Correct']}

import maya.cmds as cmds

n = cmds.shadingNode("gammaCorrect", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['gamma']}
