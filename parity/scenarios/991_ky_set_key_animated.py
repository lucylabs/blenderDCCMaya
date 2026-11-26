"""Key > Set Key on Animated (setKeyframe -animated) keys only the channels that have curves."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Key/Set Key on Animated']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.currentTime(10)
cmds.setAttr(c + ".translateX", 4)
cmds.setAttr(c + ".translateY", 2)
cmds.select(c)
cmds.setKeyframe(animated=True)
out_curves = sorted(cmds.keyframe(c, q=True, name=True))
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
