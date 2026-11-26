"""Hypershade > Create > General Utilities > Set Range (shadingNode -asUtility setRange): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/General Utilities/Set Range']}

import maya.cmds as cmds

n = cmds.shadingNode("setRange", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['min', 'max', 'oldMin', 'oldMax']}
