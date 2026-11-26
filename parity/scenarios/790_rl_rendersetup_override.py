"""Render Setup (Python API): layer 'beauty', collection 'balls' (pattern ball*), visibility override 0 on it, switch to the layer: members and visibility."""
PARITY = {"issues": [101, 123], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]

import maya.app.renderSetup.model.renderSetup as renderSetup

rs = renderSetup.instance()
lay = rs.createRenderLayer("beauty")
col = lay.createCollection("balls")
col.getSelector().setPattern("ball*")
ov = col.createAbsoluteOverride(b + "Shape", "visibility")
ov.setAttrValue(0)
rs.switchToLayer(lay)
out_members = sorted(col.getSelector().names())
out_vis = [cmds.getAttr(b + "Shape.visibility"), cmds.getAttr(a + "Shape.visibility")]
rs.switchToLayer(rs.getDefaultRenderLayer())
out_vis_default = cmds.getAttr(b + "Shape.visibility")
