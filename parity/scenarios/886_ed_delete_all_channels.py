"""Edit > Delete All by Type > Channels (delete -all -channels) with two keyed objects."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Delete All by Type/Channels']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.spaceLocator(n="locB")[0]
for o in (a, b):
    cmds.setKeyframe(o, attribute="translateX", t=1, v=0)
    cmds.setKeyframe(o, attribute="translateX", t=10, v=4)
cmds.currentTime(5)
cmds.delete(all=True, channels=True)
out_curves = cmds.ls(type="animCurve")
