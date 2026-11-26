"""Display > NURBS > Surface Origins (ToggleSurfaceOrigin) on a selected NURBS sphere, twice."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/NURBS/Surface Origins']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.sphere(n="ball")[0]
shp = cmds.listRelatives(s, shapes=True)[0]
cmds.select(s)
mel.eval("ToggleSurfaceOrigin")
out_on = [cmds.getAttr(shp + "." + a) for a in ['dispOrigin']]
mel.eval("ToggleSurfaceOrigin")
out_off = [cmds.getAttr(shp + "." + a) for a in ['dispOrigin']]
