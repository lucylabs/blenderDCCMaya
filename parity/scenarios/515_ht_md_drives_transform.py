"""Node graph drives transforms: cube1.translateX -> multiplyDivide (x 2) -> cube2.translateY; reverse drives cube3
scale; evaluated channels."""
PARITY = {"issues": [122], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="src")[0]
b = cmds.polyCube(n="dst")[0]
c = cmds.polyCube(n="dst2")[0]
md = cmds.shadingNode("multiplyDivide", asUtility=True)
rv = cmds.shadingNode("reverse", asUtility=True)
cmds.setAttr(md + ".input2X", 2)
cmds.connectAttr(a + ".translateX", md + ".input1X")
cmds.connectAttr(md + ".outputX", b + ".translateY")
cmds.connectAttr(a + ".scaleX", rv + ".inputX")
cmds.connectAttr(rv + ".outputX", c + ".scaleZ")
cmds.setAttr(a + ".translateX", 1.5)
cmds.setAttr(a + ".scaleX", 0.25)
out_ty = cmds.getAttr(b + ".translateY")
out_sz = cmds.getAttr(c + ".scaleZ")
out_conns = cmds.listConnections(md, connections=True, plugs=True)
