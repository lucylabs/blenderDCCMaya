"""Display > NURBS > Custom Smoothness (CustomNURBSSmoothness, defaults) on a selected NURBS sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/NURBS/Custom Smoothness']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.sphere(n="ns")[0]
ns = cmds.listRelatives(s, shapes=True)[0]
cmds.select(s)
mel.eval("CustomNURBSSmoothness")
out_s = [cmds.displaySmoothness(s, q=True, **{k: True}) for k in ("divisionsU", "divisionsV", "pointsWire", "pointsShaded")]
