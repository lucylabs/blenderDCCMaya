"""Hypershade > Create > Switch Utilities > Single Switch (shadingNode singleShadingSwitch -asUtility)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Switch Utilities/Single Switch']}

import maya.cmds as cmds

n = cmds.shadingNode("singleShadingSwitch", asUtility=True)
out_n = n
out_type = cmds.nodeType(n)
out_ls = cmds.ls(type="singleShadingSwitch")
