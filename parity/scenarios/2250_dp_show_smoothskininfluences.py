"""Display > Show > Show Deformers/Smooth Skin Influences (ShowSmoothSkinInfluences): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/Show Deformers/Smooth Skin Influences']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 3, 0), n="j2")
j3 = cmds.joint(p=(0, 6, 0), n="j3")
m = cmds.polyCylinder(n="arm", h=6, sy=6)[0]
cmds.move(0, 3, 0, m)
cmds.skinCluster(j1, j2, m)
tr = [j1, j2]
mel.eval("HideSmoothSkinInfluences")
mel.eval("ShowSmoothSkinInfluences")
out_v = [cmds.getAttr(t + ".visibility") for t in tr]
