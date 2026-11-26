"""Bridge taper sweep (for fitting the taper model, #337): polyBridgeEdge -curveType 1 -divisions 4 -taper 0.25 on an 8-sided cylinder with its middle ring of faces deleted; vertex positions."""
PARITY = {"issues": [337], "tol": {}, "skip": ["uvs"], "menu": ["Edit Mesh/Bridge"]}

import maya.cmds as cmds

m = cmds.polyCylinder(sx=8, sy=3, h=6, n='cyl')[0]
cmds.delete(m + '.f[8:15]')
cmds.polyBridgeEdge(m + '.e[8:15]', m + '.e[16:23]', curveType=1, divisions=4, taper=0.25)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
out_radii = [round(((lambda p: (p[0] ** 2 + p[2] ** 2) ** 0.5)(cmds.pointPosition(m + '.vtx[%d]' % i, world=True))), 6)
             for i in range(cmds.polyEvaluate(m, v=True))]
