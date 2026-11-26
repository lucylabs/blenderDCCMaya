"""Display > Show > Animation Markers (ShowMarkers): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/Animation Markers']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
cmds.currentTime(1)
cmds.setKeyPath()
cmds.currentTime(10)
cmds.move(4, 2, 0, b)
cmds.select(b)
cmds.setKeyPath()
cmds.currentTime(1)
mel.eval("HideMarkers")
mel.eval("ShowMarkers")
out_v = sorted((t, cmds.getAttr(t + ".visibility")) for t in cmds.ls(transforms=True) if t not in ("persp", "top", "front", "side"))
