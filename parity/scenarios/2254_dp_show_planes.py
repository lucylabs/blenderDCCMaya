"""Display > Show > Construction Planes (ShowPlanes): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/Construction Planes']}

import maya.cmds as cmds
import maya.mel as mel

n = cmds.plane(n="cpl")
tr = [n]
mel.eval("HidePlanes")
mel.eval("ShowPlanes")
out_v = [cmds.getAttr(t + ".visibility") for t in tr]
