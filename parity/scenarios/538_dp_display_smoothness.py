"""Display > Polygons smooth preview (displaySmoothness -polygonObject 3 / 1) and the shape's displaySmoothMesh /
smoothLevel values."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shp = cmds.listRelatives(a, shapes=True)[0]
out_default = [cmds.getAttr(shp + ".displaySmoothMesh"), cmds.getAttr(shp + ".smoothLevel")]
cmds.displaySmoothness(a, polygonObject=3)
out_on = [cmds.getAttr(shp + ".displaySmoothMesh"), cmds.getAttr(shp + ".smoothLevel")]
cmds.displaySmoothness(a, polygonObject=1)
out_off = cmds.getAttr(shp + ".displaySmoothMesh")
