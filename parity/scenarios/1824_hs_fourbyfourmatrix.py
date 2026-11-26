"""Hypershade > Create > Math Utilities > Transformation > Four By Four Matrix (shadingNode -asUtility fourByFourMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Four By Four Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("fourByFourMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['in00', 'in11', 'in30']}
