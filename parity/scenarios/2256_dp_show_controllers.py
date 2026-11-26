"""Display > Show > Show Controllers (ShowControllers): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/Show Controllers']}

import maya.cmds as cmds
import maya.mel as mel

c1 = cmds.circle(n="ctl")[0]
cmds.controller(c1)
tr = [c1]
mel.eval("HideControllers")
mel.eval("ShowControllers")
out_v = [cmds.getAttr(t + ".visibility") for t in tr]
