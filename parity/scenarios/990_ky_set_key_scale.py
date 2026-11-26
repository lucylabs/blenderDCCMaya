"""Key > Set Key on Scale (setKeyframe -attribute scale) on a moved cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Key/Set Key on Scale']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.move(1, 2, 3, c)
cmds.rotate(10, 20, 30, c)
cmds.scale(1, 2, 1, c)
cmds.currentTime(5)
cmds.select(c)
cmds.setKeyframe(attribute="scale")
out_curves = sorted(cmds.keyframe(c, q=True, name=True))
