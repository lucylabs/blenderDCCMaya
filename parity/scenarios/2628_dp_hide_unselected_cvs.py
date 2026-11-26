"""Display > Hide > Hide Unselected CVs (HideUnselectedCVs) with two CVs of a NURBS sphere selected."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Hide/Hide Unselected CVs']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.sphere(n="ns")[0]
cmds.select(s + ".cv[0][0]", s + ".cv[1][1]")
mel.eval("HideUnselectedCVs")
out_cvd = [cmds.getAttr(s + ".dispCV") for s in cmds.ls(type="nurbsSurface")]
out_sel = cmds.ls(sl=True, flatten=True)[:6]
