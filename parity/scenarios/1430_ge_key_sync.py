"""Graph Editor > Curves > Key Sync Filter (filterCurve -filter keySync): translateX / Y keyed at different frames."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Key Sync Filter']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (10, 5)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
for t, v in ((5, 1), (15, 3)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.filterCurve(c + ".translateX", c + ".translateY", filter="keySync")
out_tx = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_ty = cmds.keyframe(c, attribute="translateY", q=True, timeChange=True)
