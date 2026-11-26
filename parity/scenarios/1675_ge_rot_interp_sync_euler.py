"""Graph Editor > Curves > Change Rotation Interp > Synchronized Euler (rotationInterpolation -c euler) after quaternion slerp."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Change Rotation Interp/Synchronized Euler']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, (x, y) in ((1, (0, 0)), (12, (90, 45)), (24, (30, 120))):
    cmds.setKeyframe(c, attribute="rotateX", t=t, v=x)
    cmds.setKeyframe(c, attribute="rotateY", t=t, v=y)
    cmds.setKeyframe(c, attribute="rotateZ", t=t, v=0)
cmds.rotationInterpolation(c + ".rotateX", c + ".rotateY", c + ".rotateZ", convert="quaternionSlerp")
cmds.rotationInterpolation(c + ".rotateX", c + ".rotateY", c + ".rotateZ", convert="euler")
out_r6 = cmds.getAttr(c + ".rotate", time=6)
out_r18 = cmds.getAttr(c + ".rotate", time=18)
