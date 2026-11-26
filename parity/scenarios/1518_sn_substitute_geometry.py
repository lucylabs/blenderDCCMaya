"""Skin > Substitute Geometry (SubstituteGeometry, default options): a taller cylinder replaces the skinned one."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skin/Substitute Geometry'], 'dump': ['skin']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 4, 0), n="j2")
m = cmds.polyCylinder(n="tube", sx=6, sy=4, h=8)[0]
cmds.move(0, 4, 0, m)
sc = cmds.skinCluster(j1, j2, m, tsb=True)[0]
n = cmds.polyCylinder(n="tube2", sx=6, sy=4, h=8)[0]
cmds.move(0, 4, 0, n)
cmds.select(n, m)
mel.eval("SubstituteGeometry")
out_sc = cmds.ls(type="skinCluster")
