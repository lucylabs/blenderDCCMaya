"""Display > Polygons > Face Normals (polyOptions -displayNormal true -facet) and Backface Culling
(polyOptions -backCulling); shape attributes read back."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shp = cmds.listRelatives(a, shapes=True)[0]
out_default = [cmds.getAttr(shp + ".displayNormal"), cmds.getAttr(shp + ".normalType"),
               cmds.getAttr(shp + ".backfaceCulling"), cmds.getAttr(shp + ".normalSize")]
cmds.select(a)
cmds.polyOptions(displayNormal=True, facet=True)
cmds.polyOptions(backCulling=True)
out_on = [cmds.getAttr(shp + ".displayNormal"), cmds.getAttr(shp + ".normalType"),
          cmds.getAttr(shp + ".backfaceCulling")]
