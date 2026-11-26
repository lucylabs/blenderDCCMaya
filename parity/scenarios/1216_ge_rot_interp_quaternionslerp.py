"""Graph Editor > Curves > Change Rotation Interp > Quaternion Slerp (rotationInterpolation -c quaternionSlerp) on keyed rotations."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Change Rotation Interp/Quaternion Slerp']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, r in ((1, (0, 0, 0)), (10, (90, 45, 0)), (20, (0, 120, 30))):
    cmds.setKeyframe(c, attribute="rotateX", t=t, v=r[0])
    cmds.setKeyframe(c, attribute="rotateY", t=t, v=r[1])
    cmds.setKeyframe(c, attribute="rotateZ", t=t, v=r[2])
crvs = cmds.listConnections(c + ".rotateX", c + ".rotateY", c + ".rotateZ", type="animCurve")
cmds.rotationInterpolation(crvs, c="quaternionSlerp")
out_samples = [list(cmds.getAttr(c + ".rotate", time=t)[0]) for t in (4, 7, 13, 16)]
