"""Display > Show > All Surface CVs (ShowSurfaceCVs) after Hide Unselected CVs."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/All Surface CVs']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.sphere(n="ns")[0]
cmds.select(s + ".cv[0][0]")
mel.eval("HideUnselectedCVs")
cmds.select(s)
mel.eval("ShowSurfaceCVs")
out_cvd = [cmds.getAttr(s + ".dispCV") for s in cmds.ls(type="nurbsSurface")]
out_sel = cmds.ls(sl=True, flatten=True)[:6]
