"""Key > Insert Key on Scale (setKeyframe -insert -attribute scale) at 5 between keys at 1 and 10."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Key/Insert Key on Scale']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for ch in ("X", "Y", "Z"):
    cmds.setKeyframe(c, attribute="scale" + ch, t=1, v=1)
    cmds.setKeyframe(c, attribute="scale" + ch, t=10, v=4)
cmds.currentTime(5)
cmds.select(c)
cmds.setKeyframe(attribute="scale", insert=True)
out_times = cmds.keyframe(c, attribute="scaleX", q=True, timeChange=True)
out_v = cmds.getAttr(c + ".scaleX", time=5)
