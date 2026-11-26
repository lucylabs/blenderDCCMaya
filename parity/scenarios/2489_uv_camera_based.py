"""UV Editor > Create > Camera-based (UVCameraBasedProjection) of a selected cube from the persp camera."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Create/Camera-based']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.setAttr("persp.translate", 5, 4, 6)
cmds.setAttr("persp.rotate", -30, 40, 0)
cmds.select(b + ".f[*]")
mel.eval("UVCameraBasedProjection")
out_h = [cmds.nodeType(n) for n in cmds.listHistory(b)]
