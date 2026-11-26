"""Edit > Delete All by Type > Static Channels (delete -all -staticChannels)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Delete All by Type/Static Channels']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.spaceLocator(n="locB")[0]
cmds.setKeyframe(a, attribute="translateX", t=1, v=0)
cmds.setKeyframe(a, attribute="translateX", t=10, v=4)
cmds.setKeyframe(b, attribute="translateY", t=1, v=1)
cmds.setKeyframe(b, attribute="translateY", t=10, v=1)
cmds.delete(all=True, staticChannels=True)
out_curves = sorted(cmds.ls(type="animCurve"))
