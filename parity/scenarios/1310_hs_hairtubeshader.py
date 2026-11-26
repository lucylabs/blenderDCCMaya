"""Hypershade > Create > Materials > Hair Tube Shader (shadingNode -asShader hairTubeShader): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Materials/Hair Tube Shader']}

import maya.cmds as cmds

n = cmds.shadingNode("hairTubeShader", asShader=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['specularPower']}
