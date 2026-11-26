"""Skin > Move Skinned Joints (skinCluster -moveJointsMode): a joint moved while on leaves the mesh, then off."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Skin/Move Skinned Joints'], 'dump': ['skin']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(n="j1", p=(0, 0, 0))
j2 = cmds.joint(n="j2", p=(0, 2, 0))
j3 = cmds.joint(n="j3", p=(0, 4, 0))
j4 = cmds.joint(n="j4", p=(0, 6, 0))
m = cmds.polyCylinder(n="arm", h=6, sy=6, sx=6)[0]
cmds.move(0, 3, 0, m)
sk = cmds.skinCluster(j1, j2, j3, j4, m, n="sk", maximumInfluences=4, dropoffRate=4, toSelectedBones=True)[0]
cmds.skinCluster(sk, e=True, moveJointsMode=True)
cmds.move(1, 0, 0, j3, r=True, ws=True)
cmds.skinCluster(sk, e=True, moveJointsMode=False)
cmds.rotate(0, 0, 20, j2)
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (m, i), world=True) for i in (6, 24, 36)]
