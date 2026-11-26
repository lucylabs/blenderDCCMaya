"""Key > Insert Key on Translate (setKeyframe -insert -attribute translate) at 5 between keys at 1 and 10."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Key/Insert Key on Translate']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for ch in ("X", "Y", "Z"):
    cmds.setKeyframe(c, attribute="translate" + ch, t=1, v=1)
    cmds.setKeyframe(c, attribute="translate" + ch, t=10, v=4)
cmds.currentTime(5)
cmds.select(c)
cmds.setKeyframe(attribute="translate", insert=True)
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_v = cmds.getAttr(c + ".translateX", time=5)
