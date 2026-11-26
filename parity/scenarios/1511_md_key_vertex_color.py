"""Mesh Display > Set Keyframe for Vertex Color (SetKeyframeForVertexColor) on a coloured vertex."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Set Keyframe for Vertex Color']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.polyColorPerVertex(c + ".vtx[0]", rgb=(1, 0, 0), colorDisplayOption=True)
cmds.currentTime(5)
cmds.select(c + ".vtx[0]")
mel.eval("SetKeyframeForVertexColor")
out_curves = sorted(cmds.ls(type="animCurve"))
