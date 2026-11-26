"""Maya ASCII: translate X / rotate Y keys with linear tangents on a cube (frames 1, 12, 24) (scene of 308_io_anim_linear)"""
PARITY = {'skip': ['uvs'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
for t, x, ry in ((1, 0, 0), (12, 5, 90), (24, -2, 180)):
    cmds.setKeyframe(cube, at="translateX", t=t, v=x, itt="linear", ott="linear")
    cmds.setKeyframe(cube, at="rotateY", t=t, v=ry, itt="linear", ott="linear")
cmds.currentTime(1)
cmds.select(clear=True)
