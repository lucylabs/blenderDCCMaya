"""Mesh > Fill Hole (polyCloseBorder) of a cylinder without its caps."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Fill Hole']}

import maya.cmds as cmds

c = cmds.polyCylinder(sx=8, n="cyl")[0]
cmds.delete(c + ".f[8:9]")
cmds.polyCloseBorder(c)
out_f = cmds.polyEvaluate(c, f=True)
