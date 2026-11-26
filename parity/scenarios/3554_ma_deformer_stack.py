"""Maya ASCII: a mesh with a blendShape and a skinCluster (Maya's deformer stack Orig -> blendShape -> skinCluster), a joint turned"""
PARITY = {'dump': ['skin', 'blendshape'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

b = cmds.polyCube(n="body", sx=2, sy=2, sz=2)[0]
t = cmds.duplicate(b, n="tgt")[0]
cmds.move(0, 0.5, 0, t + ".vtx[0:5]", r=True)
cmds.select(clear=True)
j1 = cmds.joint(n="j1", p=(0, -1, 0))
j2 = cmds.joint(n="j2", p=(0, 1, 0))
cmds.select(clear=True)
bs = cmds.blendShape(t, b, n="bs")[0]
cmds.setAttr(bs + ".tgt", 0.5)
cmds.skinCluster(j1, j2, b, n="sk")
cmds.delete(t)
cmds.rotate(0, 0, 30, j2)
cmds.select(clear=True)
