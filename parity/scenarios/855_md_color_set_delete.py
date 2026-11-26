"""Mesh Display > Delete Current Set (polyColorSet -delete) with two colour sets."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Mesh Display/Delete Current Set']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyColorSet(c, create=True, colorSet="colorA")
cmds.polyColorSet(c, create=True, colorSet="colorB")
cmds.polyColorSet(c, currentColorSet=True, colorSet="colorB")
cmds.polyColorSet(c, delete=True)
out_sets = cmds.polyColorSet(c, q=True, allColorSets=True)
