"""Edit Mesh > Chamfer Vertices (width 0.25, delete face off) on a cube corner."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Chamfer Vertices']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.select(c + ".vtx[0]")
mel.eval("ChamferVertex")
out_counts = cmds.polyEvaluate(c, v=True, f=True)
