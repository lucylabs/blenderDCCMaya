"""UV Editor > Select > Convert Selection > To Edge Loop (SelectEdgeLoopSp) of one edge of a grid."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Select/Convert Selection/To Edge Loop']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".e[16]")
mel.eval("SelectEdgeLoopSp")
out_sel = cmds.ls(sl=True, flatten=True)
