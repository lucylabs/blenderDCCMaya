"""Mesh Display > Create Empty Set (polyColorSet -create) on a cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Mesh Display/Create Empty Set']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyColorSet(c, create=True, colorSet="colorSet1")
out_sets = cmds.polyColorSet(c, q=True, allColorSets=True)
out_cur = cmds.polyColorSet(c, q=True, currentColorSet=True)
