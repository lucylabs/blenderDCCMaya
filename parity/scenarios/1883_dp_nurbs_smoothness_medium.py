"""Display > NURBS > Medium (NURBSSmoothnessMedium: displaySmoothness, menu defaults) on a NURBS sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/NURBS/Medium']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.sphere(n="ball")[0]
shp = cmds.listRelatives(s, shapes=True)[0]
cmds.select(s)
mel.eval("NURBSSmoothnessFine")
mel.eval("NURBSSmoothnessMedium")
out_d = {a: cmds.getAttr(shp + "." + a) for a in ['simplifyMode', 'simplifyU', 'simplifyV', 'divisionsU', 'divisionsV', 'curvePrecision', 'curvePrecisionShaded']}
