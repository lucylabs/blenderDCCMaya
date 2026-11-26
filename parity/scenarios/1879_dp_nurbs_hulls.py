"""Display > NURBS > Hulls (ToggleHulls) on a selected NURBS sphere, twice."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/NURBS/Hulls']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.sphere(n="ball")[0]
shp = cmds.listRelatives(s, shapes=True)[0]
cmds.select(s)
mel.eval("ToggleHulls")
out_on = [cmds.getAttr(shp + "." + a) for a in ['dispHull']]
mel.eval("ToggleHulls")
out_off = [cmds.getAttr(shp + "." + a) for a in ['dispHull']]
