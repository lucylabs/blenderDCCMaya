"""Select > Shrink Along Loop on three edges of a loop of a 4x4 plane."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Shrink Along Loop']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".e[7]", g + ".e[16]", g + ".e[25]")
mel.eval("ShrinkLoopPolygonSelectionRegion")
out_sel = cmds.ls(sl=True, flatten=True)
