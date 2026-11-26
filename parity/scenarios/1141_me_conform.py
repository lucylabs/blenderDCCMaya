"""Mesh > Conform (ConformPolygon, defaults): a subdivided plane above a sphere conformed onto it."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Conform']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball", r=2)[0]
p = cmds.polyPlane(n="sheet", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 3, 0, p)
cmds.select(p, s)
mel.eval("ConformPolygon")
