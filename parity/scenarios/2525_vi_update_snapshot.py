"""Visualize > Update Snapshot (UpdateSnapshot) of an animation snapshot after a key changes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Visualize/Update Snapshot']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.setKeyframe(b, at="tx", t=1, v=0)
cmds.setKeyframe(b, at="tx", t=10, v=9)
sn = cmds.snapshot(b, startTime=1, endTime=10, increment=3)
cmds.setKeyframe(b, at="tx", t=10, v=4)
cmds.select(sn[0])
mel.eval("UpdateSnapshot")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
