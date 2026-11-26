"""Maya ASCII: translate Z keys with explicit tangent angles and weights (keyTangent -ia -oa, weighted curve) (scene of 310_io_anim_tangent_angles)"""
PARITY = {'skip': ['uvs'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, z in ((1, 0), (12, 6), (24, 0)):
    cmds.setKeyframe(cube, at="translateZ", t=t, v=z)
cmds.keyTangent(cube, at="translateZ", weightedTangents=True)
cmds.keyTangent(cube, at="translateZ", t=(1, 1), outAngle=60, outWeight=4)
cmds.keyTangent(cube, at="translateZ", t=(12, 12), inAngle=20, outAngle=-20)
cmds.currentTime(1)
cmds.select(clear=True)
