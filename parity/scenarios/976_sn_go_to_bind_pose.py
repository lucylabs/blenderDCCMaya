"""Skin > Go to Bind Pose (dagPose -restore -global -bindPose) after bending j2."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skin/Go to Bind Pose']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 0), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
m = cmds.polyCylinder(n="limb", r=0.5, h=4, sx=6, sy=4)[0]
cmds.move(0, 2, 0, m)
sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True, n="skin")[0]
cmds.rotate(0, 0, 30, j2)
cmds.dagPose(j1, restore=True, g=True, bindPose=True)
out_r = cmds.getAttr(j2 + ".rotate")[0]
