"""Key > Insert Key on Rotate (setKeyframe -insert -attribute rotate) at 5 between keys at 1 and 10."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Key/Insert Key on Rotate']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for ch in ("X", "Y", "Z"):
    cmds.setKeyframe(c, attribute="rotate" + ch, t=1, v=1)
    cmds.setKeyframe(c, attribute="rotate" + ch, t=10, v=4)
cmds.currentTime(5)
cmds.select(c)
cmds.setKeyframe(attribute="rotate", insert=True)
out_times = cmds.keyframe(c, attribute="rotateX", q=True, timeChange=True)
out_v = cmds.getAttr(c + ".rotateX", time=5)
