"""Hypershade > Create > Math Utilities > Operation > Sum (shadingNode -asUtility sum): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Math Utilities/Operation/Sum']}

import maya.cmds as cmds

n = cmds.shadingNode("sum", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
