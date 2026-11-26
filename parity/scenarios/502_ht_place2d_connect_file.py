"""Hypershade: file texture + place2dTexture wired like Create > File (coverage, translateFrame, ..., uv / uvFilterSize);
listConnections results, repeatUV edit."""
PARITY = {"issues": [25, 122], "tol": {}}

import maya.cmds as cmds

f = cmds.shadingNode("file", asTexture=True, isColorManaged=True)
p = cmds.shadingNode("place2dTexture", asUtility=True)
for a in ("coverage", "translateFrame", "rotateFrame", "mirrorU", "mirrorV", "stagger", "wrapU", "wrapV",
          "repeatUV", "offset", "rotateUV", "noiseUV", "vertexUvOne", "vertexUvTwo", "vertexUvThree",
          "vertexCameraOne"):
    cmds.connectAttr(p + "." + a, f + "." + a, force=True)
cmds.connectAttr(p + ".outUV", f + ".uv")
cmds.connectAttr(p + ".outUvFilterSize", f + ".uvFilterSize")
cmds.setAttr(p + ".repeatUV", 4, 2, type="double2")
out_src = cmds.listConnections(f + ".uvCoord", source=True, destination=False, plugs=True)
out_dst = sorted(cmds.listConnections(p, source=False, destination=True) or [])
out_repeat = cmds.getAttr(f + ".repeatUV")
out_connected = cmds.isConnected(p + ".outUV", f + ".uvCoord")
