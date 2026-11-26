"""Hypershade: Create > 2D Textures > Checker; color1 / color2 / contrast defaults, edit, connected to a lambert color."""
PARITY = {"issues": [25, 122], "tol": {}}

import maya.cmds as cmds

c = cmds.shadingNode("checker", asTexture=True)
m = cmds.shadingNode("lambert", asShader=True)
out_defaults = [cmds.getAttr(c + ".color1"), cmds.getAttr(c + ".color2"), cmds.getAttr(c + ".contrast")]
cmds.setAttr(c + ".color1", 1, 0, 0, type="double3")
cmds.connectAttr(c + ".outColor", m + ".color")
out_names = [c, m]
out_color1 = cmds.getAttr(c + ".color1")
out_conn = cmds.listConnections(m + ".color", plugs=True)
