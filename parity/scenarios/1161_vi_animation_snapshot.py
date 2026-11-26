"""Visualize > Create Animation Snapshot (snapshot, menu defaults 1-10 by 1) of a cube keyed along X."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Visualize/Create Animation Snapshot']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=9)
out_snap = cmds.snapshot(c, startTime=1, endTime=10, increment=1, update="animCurve", constructionHistory=True)
