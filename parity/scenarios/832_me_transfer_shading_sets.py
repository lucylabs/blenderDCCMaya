"""Mesh > Transfer Shading Sets (default options) from a red-shaded cube to a sphere."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['materials'], 'menu': ['Mesh/Transfer Shading Sets']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="src")[0]
b = cmds.polySphere(n="dst")[0]
cmds.move(3, 0, 0, b)
mat = cmds.shadingNode("lambert", asShader=True, n="red")
cmds.setAttr(mat + ".color", 1, 0, 0, type="double3")
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="redSG")
cmds.connectAttr(mat + ".outColor", sg + ".surfaceShader")
cmds.sets(a, edit=True, forceElement=sg)
cmds.select(a, b)
mel.eval("TransferShadingSets")
out_members = sorted(cmds.sets(sg, q=True) or [])
