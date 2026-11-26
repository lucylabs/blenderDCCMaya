"""polyOptions -sizeNormal 2.5 and -displayBorder; query (-q -sizeNormal / -displayBorder) and shape attributes."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shp = cmds.listRelatives(a, shapes=True)[0]
cmds.select(a)
cmds.polyOptions(sizeNormal=2.5)
cmds.polyOptions(displayBorder=True)
out_q = [cmds.polyOptions(q=True, sizeNormal=True), cmds.polyOptions(q=True, displayBorder=True)]
out_attr = [cmds.getAttr(shp + ".normalSize"), cmds.getAttr(shp + ".displayBorders")]
