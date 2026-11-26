"""Hypershade > Create > Scalar Utilities > Blend Two Attr (shadingNode -asUtility blendTwoAttr): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Scalar Utilities/Blend Two Attr']}

import maya.cmds as cmds

n = cmds.shadingNode("blendTwoAttr", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['attributesBlender']}
