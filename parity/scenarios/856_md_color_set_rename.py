"""Mesh Display > Rename Current Set (polyColorSet -rename) colorSet1 -> paint."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Mesh Display/Rename Current Set...']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyColorSet(c, create=True, colorSet="colorSet1")
cmds.polyColorSet(c, rename=True, colorSet="colorSet1", newColorSet="paint")
out_sets = cmds.polyColorSet(c, q=True, allColorSets=True)
