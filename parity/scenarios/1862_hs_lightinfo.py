"""Hypershade > Create > General Utilities > Light Info (shadingNode -asUtility lightInfo): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/General Utilities/Light Info']}

import maya.cmds as cmds

n = cmds.shadingNode("lightInfo", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['lightDirectionOnly']}
