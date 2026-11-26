"""Edit > Delete by Type > Channels (delete -channels) on a keyed cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Delete by Type/Channels']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=5)
cmds.setKeyframe(c, attribute="rotateY", t=1, v=0)
cmds.currentTime(5)
cmds.delete(c, channels=True)
out_curves = cmds.keyframe(c, q=True, name=True)
out_tx = cmds.getAttr(c + ".translateX")
