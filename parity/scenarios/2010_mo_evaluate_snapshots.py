"""Modify > Evaluate Nodes > Snapshots off (DisableSnapshots), then on again (EnableSnapshots): node state."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/Snapshots']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.setKeyframe(b, at="tx", t=1, v=0)
cmds.setKeyframe(b, at="tx", t=5, v=4)
n = cmds.snapshot(b, startTime=1, endTime=5, increment=2, n="snap")[1]
mel.eval("DisableSnapshots")
out_off = cmds.getAttr(n + ".nodeState")
mel.eval("EnableSnapshots")
out_on = cmds.getAttr(n + ".nodeState")
