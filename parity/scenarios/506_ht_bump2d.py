"""Hypershade: bump2d utility (file.outAlpha -> bump2d.bumpValue -> blinn.normalCamera); defaults and connections."""
PARITY = {"issues": [25, 122], "tol": {}}

import maya.cmds as cmds

f = cmds.shadingNode("file", asTexture=True, isColorManaged=True)
b = cmds.shadingNode("bump2d", asUtility=True)
m = cmds.shadingNode("blinn", asShader=True)
cmds.connectAttr(f + ".outAlpha", b + ".bumpValue")
cmds.connectAttr(b + ".outNormal", m + ".normalCamera")
out_names = [f, b, m]
out_defaults = [cmds.getAttr(b + ".bumpDepth"), cmds.getAttr(b + ".bumpInterp"), cmds.getAttr(b + ".bumpFilter")]
out_in = cmds.listConnections(b + ".bumpValue", plugs=True)
out_out = cmds.listConnections(m + ".normalCamera", plugs=True)
