"""Deform > Delta Mush (deltaMush -smoothingIterations 20 -smoothingStep 0.8) on a bent cylinder."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Deform/Delta Mush']}

import maya.cmds as cmds

m = cmds.polyCylinder(r=0.5, h=6, sx=6, sy=6, n="arm")[0]
cmds.move(0, 3, 0, m)
cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 3, 0), n="j2")
j3 = cmds.joint(p=(0, 6, 0), n="j3")
sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True)[0]
cmds.deltaMush(m, smoothingIterations=20, smoothingStep=0.8)
cmds.rotate(0, 0, 45, j2)
