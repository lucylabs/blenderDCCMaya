"""Skin > Edit Influences > Remove Unused Influences with one far joint that has no weight."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skin/Edit Influences/Remove Unused Influences']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 0), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
m = cmds.polyCylinder(n="limb", r=0.5, h=4, sx=6, sy=4)[0]
cmds.move(0, 2, 0, m)
sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True, n="skin")[0]
far = cmds.joint(p=(20, 0, 0), n="far")
cmds.select(clear=True)
cmds.skinCluster(sc, edit=True, addInfluence=far, weight=0)
cmds.select(m)
mel.eval("RemoveUnusedInfluences")
out_inf = sorted(cmds.skinCluster(sc, q=True, influence=True))
