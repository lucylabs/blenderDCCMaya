"""Mesh Display > Apply Color (polyColorPerVertex 0.5 grey, alpha 1) on a cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Mesh Display/Apply Color']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyColorPerVertex(c, r=0.5, g=0.5, b=0.5, a=1, colorDisplayOption=True)
out_rgb = cmds.polyColorPerVertex(c + ".vtx[3]", q=True, rgb=True)
out_sets = cmds.polyColorSet(c, q=True, allColorSets=True)
