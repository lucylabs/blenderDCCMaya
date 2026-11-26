"""Hypershade > Create > General Utilities > Blend Device (shadingNode -asUtility blendDevice): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/General Utilities/Blend Device']}

import maya.cmds as cmds

n = cmds.shadingNode("blendDevice", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['blender', 'time']}
