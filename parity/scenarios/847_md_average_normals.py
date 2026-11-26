"""Mesh Display > Average (polyAverageNormal, distance 0.1, prenormalize) on a cube: averaged vertex normals."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['normals'], 'menu': ['Mesh Display/Average']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyAverageNormal(c, prenormalize=True, allowZeroNormal=False, postnormalize=False, distance=0.1,
                       replaceNormalXYZ=(1, 0, 0))
out_n = cmds.polyNormalPerVertex(c + ".vtx[0]", q=True, xyz=True)
