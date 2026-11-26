"""Hypershade > Create > Switch Utilities > Triple Switch (shadingNode tripleShadingSwitch -asUtility)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Switch Utilities/Triple Switch']}

import maya.cmds as cmds

n = cmds.shadingNode("tripleShadingSwitch", asUtility=True)
out_n = n
out_type = cmds.nodeType(n)
out_ls = cmds.ls(type="tripleShadingSwitch")
