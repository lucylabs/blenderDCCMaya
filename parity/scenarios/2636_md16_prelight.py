"""Mesh Display > Prelight (Maya) (PreflightPolygon, default options) of a lit cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Prelight (Maya)']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.directionalLight(n="sun")
cmds.select(b)
mel.eval("PreflightPolygon")
out_cs = cmds.polyColorSet(b, q=True, allColorSets=True)
out_ci = cmds.polyColorSet(b, q=True, currentColorSet=True)
