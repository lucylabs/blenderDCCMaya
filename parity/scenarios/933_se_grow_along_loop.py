"""Select > Grow Along Loop on one edge of a 4x4 plane."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Grow Along Loop']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".e[16]")
mel.eval("GrowLoopPolygonSelectionRegion")
out_sel = cmds.ls(sl=True, flatten=True)
