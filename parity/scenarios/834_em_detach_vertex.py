"""Edit Mesh > Detach on one vertex of a 2x2x2 cube (polySplitVert): 4 new vertices."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit Mesh/Detach']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box", sx=2, sy=2, sz=2)[0]
cmds.select(c + ".vtx[4]")
mel.eval("DetachComponent")
out_v = cmds.polyEvaluate(c, v=True)
