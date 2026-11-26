"""Mesh Display > Unlock Normals (polyNormalPerVertex -unFreezeNormal) after a set normal."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['normals'], 'menu': ['Mesh Display/Unlock Normals']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyNormalPerVertex(c + ".vtx[1]", xyz=(0, 1, 0))
cmds.polyNormalPerVertex(c, unFreezeNormal=True)
out_locked = cmds.polyNormalPerVertex(c + ".vtx[1]", q=True, freezeNormal=True)
