"""Edit Mesh > Merge to Center on three vertices of a 2x2x2 cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit Mesh/Merge to Center']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box", sx=2, sy=2, sz=2)[0]
cmds.select(c + ".vtx[0:2]")
mel.eval("MergeToCenter")
out_v = cmds.polyEvaluate(c, v=True)
