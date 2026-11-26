"""Edit > Delete by Type > Static Channels (delete -staticChannels): flat curves removed, animated kept."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Delete by Type/Static Channels']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=5)
cmds.setKeyframe(c, attribute="translateY", t=1, v=2)
cmds.setKeyframe(c, attribute="translateY", t=10, v=2)
cmds.delete(c, staticChannels=True)
out_curves = sorted(cmds.keyframe(c, q=True, name=True) or [])
out_ty = cmds.getAttr(c + ".translateY")
