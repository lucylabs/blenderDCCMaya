"""Mesh Tools > Offset Edge Loop (OffsetEdgeLoopTool = polyDuplicateEdge, defaults) on a cylinder ring."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Tools/Offset Edge Loop']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCylinder(n="tube", sx=8, sy=2)[0]
cmds.select(c + ".e[8:15]")
mel.eval("OffsetEdgeLoopTool")
out_counts = cmds.polyEvaluate(c, v=True, e=True, f=True)
