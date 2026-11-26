"""Edit Mesh > Smart Extrude (SmartExtrude) on the top face."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Smart Extrude']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.select(c + ".f[1]")
mel.eval("SmartExtrude")
out_counts = cmds.polyEvaluate(c, v=True, f=True)
