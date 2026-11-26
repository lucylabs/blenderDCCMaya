"""Modify > Convert > Smooth Mesh Preview to Polygons on a cube with smooth preview on (3 key, level 2 default)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="c")[0]
cmds.displaySmoothness(c, polygonObject=3)
cmds.select(c)
mel.eval("performSmoothMeshPreviewToPolygon")
out_counts = cmds.polyEvaluate(c, vertex=True, face=True)
