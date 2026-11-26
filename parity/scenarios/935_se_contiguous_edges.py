"""Select > Contiguous Edges on one edge of a 4x4 plane."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Contiguous Edges']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".e[16]")
mel.eval("SelectContiguousEdges")
out_sel = cmds.ls(sl=True, flatten=True)
