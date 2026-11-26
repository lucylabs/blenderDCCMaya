"""Maya ASCII: Component set: sets -n faceSet of cube faces 0-2, then add face 5 and vertex 0 to a second set (scene of 358_sets_components)"""
PARITY = {'dump': ['layers'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
f = cmds.sets(cube + ".f[0:2]", name="faceSet")
cmds.sets(cube + ".f[5]", add=f)
v = cmds.sets(cube + ".vtx[0]", name="vtxSet")
out_f = cmds.sets(f, q=True)
out_v = cmds.sets(v, q=True)
