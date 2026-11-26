"""Display > Polygons > Reset Display (PolyDisplayReset) after turning on borders, normals and face centres."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Polygons/Reset Display']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
s = cmds.listRelatives(c, shapes=True)[0]
cmds.polyOptions(c, displayBorder=True, displayCenter=True, displayTriangle=True)
cmds.select(c)
mel.eval("PolyDisplayReset")
out_d = [cmds.getAttr(s + "." + a) for a in ("displayBorders", "displayCenter", "displayTriangles", "displayNormal")]
