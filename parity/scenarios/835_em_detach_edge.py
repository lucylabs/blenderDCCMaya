"""Edit Mesh > Detach on one edge of a 2x2x2 cube (polySplitEdge)."""
PARITY = {'limit': "Maya gives coincident UVs separate ids; Blender's per-corner UVs can't (only the UV count differs)", 'tol': {}, 'skip': [], 'menu': ['Edit Mesh/Detach']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box", sx=2, sy=2, sz=2)[0]
cmds.select(c + ".e[4]")
mel.eval("DetachComponent")
out_v = cmds.polyEvaluate(c, v=True, e=True)
