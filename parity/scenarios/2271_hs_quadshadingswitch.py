"""Hypershade > Create > Switch Utilities > Quad Switch (shadingNode quadShadingSwitch -asUtility)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Switch Utilities/Quad Switch']}

import maya.cmds as cmds

n = cmds.shadingNode("quadShadingSwitch", asUtility=True)
out_n = n
out_type = cmds.nodeType(n)
out_ls = cmds.ls(type="quadShadingSwitch")
