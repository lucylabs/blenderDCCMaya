"""Hypershade > Create > Switch Utilities > Double Switch (shadingNode doubleShadingSwitch -asUtility)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Switch Utilities/Double Switch']}

import maya.cmds as cmds

n = cmds.shadingNode("doubleShadingSwitch", asUtility=True)
out_n = n
out_type = cmds.nodeType(n)
out_ls = cmds.ls(type="doubleShadingSwitch")
