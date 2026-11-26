"""Edit Mesh > Smart Bevel (PolySmartBevel, default options) on one cube edge."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Smart Bevel']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.select(c + ".e[0]")
mel.eval("PolySmartBevel")
out_counts = cmds.polyEvaluate(c, v=True, f=True)
