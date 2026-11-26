"""Graph Editor > Curves > Euler Filter (filterCurve -filter euler) on rotate curves with a 340-degree flip."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Euler Filter']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, (x, y, z) in ((1, (0, 0, 0)), (5, (170, 10, 0)), (9, (-170, 20, 0)), (13, (-150, 30, 0))):
    cmds.setKeyframe(c, attribute="rotateX", t=t, v=x)
    cmds.setKeyframe(c, attribute="rotateY", t=t, v=y)
    cmds.setKeyframe(c, attribute="rotateZ", t=t, v=z)
cmds.filterCurve(c + ".rotateX", c + ".rotateY", c + ".rotateZ", filter="euler")
out_rx = cmds.keyframe(c, attribute="rotateX", q=True, valueChange=True)
out_ry = cmds.keyframe(c, attribute="rotateY", q=True, valueChange=True)
