"""findKeyframe -which next from the last key wraps to the first; -which previous from the first wraps to the last."""
PARITY = {"issues": [467], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 3), (20, 0)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)

out_next_last = cmds.findKeyframe(c, which="next", time=(20, 20))
out_prev_first = cmds.findKeyframe(c, which="previous", time=(1, 1))
out_next_attr = cmds.findKeyframe(c, attribute="translateX", which="next", time=(5, 5))
