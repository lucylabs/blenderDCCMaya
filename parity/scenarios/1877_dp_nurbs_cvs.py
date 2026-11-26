"""Display > NURBS > CVs (ToggleCVs) on a selected NURBS sphere, twice."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/NURBS/CVs']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.sphere(n="ball")[0]
shp = cmds.listRelatives(s, shapes=True)[0]
cmds.select(s)
mel.eval("ToggleCVs")
out_on = [cmds.getAttr(shp + "." + a) for a in ['dispCV']]
mel.eval("ToggleCVs")
out_off = [cmds.getAttr(shp + "." + a) for a in ['dispCV']]
