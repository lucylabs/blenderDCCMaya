"""Display > Hide > Construction Planes (HidePlanes): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Hide/Construction Planes']}

import maya.cmds as cmds
import maya.mel as mel

n = cmds.plane(n="cpl")
tr = [n]
mel.eval("HidePlanes")
out_v = [cmds.getAttr(t + ".visibility") for t in tr]
