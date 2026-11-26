"""Skin > Edit Influences > Set Max Influences (performMaxInfluences, option-box defaults) on a 4-joint cylinder."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skin/Edit Influences/Set Max Influences...'], 'dump': ['skin']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(n="j1", p=(0, 0, 0))
j2 = cmds.joint(n="j2", p=(0, 2, 0))
j3 = cmds.joint(n="j3", p=(0, 4, 0))
j4 = cmds.joint(n="j4", p=(0, 6, 0))
m = cmds.polyCylinder(n="arm", h=6, sy=6, sx=6)[0]
cmds.move(0, 3, 0, m)
sk = cmds.skinCluster(j1, j2, j3, j4, m, n="sk", maximumInfluences=4, dropoffRate=4, toSelectedBones=True)[0]
cmds.select(m)
mel.eval("performMaxInfluences 0")
out_mi = cmds.skinCluster(sk, q=True, maximumInfluences=True)
out_omi = cmds.skinCluster(sk, q=True, obeyMaxInfluences=True)
out_n = [len([w for w in cmds.skinPercent(sk, "%s.vtx[%d]" % (m, i), q=True, value=True) if w > 1e-6]) for i in (6, 18, 30)]
