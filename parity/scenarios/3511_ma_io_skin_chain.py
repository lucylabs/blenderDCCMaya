"""Maya ASCII: a cylinder skinned to a 3-joint chain (max 2 influences), the middle joint keyed 0 -> 45 deg (scene of 311_io_skin_chain)"""
PARITY = {'skip': ['uvs'], 'dump': ['skin', 'joint_anim'], 'tol': {'weight': 0.002}, 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cyl = cmds.polyCylinder(r=0.5, h=4, sx=6, sy=4)[0]
cmds.move(0, 2, 0, cyl)
cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0))
j2 = cmds.joint(p=(0, 2, 0))
j3 = cmds.joint(p=(0, 4, 0))
cmds.skinCluster([j1, j2, j3], cyl, toSelectedBones=True, maximumInfluences=2)
cmds.setKeyframe(j2, at="rotateZ", t=1, v=0)
cmds.setKeyframe(j2, at="rotateZ", t=20, v=45)
cmds.currentTime(1)
cmds.select(clear=True)
