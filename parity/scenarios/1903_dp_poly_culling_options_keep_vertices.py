"""Display > Polygons > Culling Options > Keep Vertices (ToggleCullingVertices: setPolygonDisplaySettings) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Polygons/Culling Options/Keep Vertices']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
mel.eval("ToggleCullingVertices")
out_d = {a: cmds.getAttr(shp + "." + a) for a in ['displayVertices', 'displayBorders', 'displayEdges', 'displayCenter', 'displayTriangles', 'displayUVs', 'displayMapBorders', 'displayItemNumbers', 'displayNonPlanar', 'backfaceCulling', 'vertexBackfaceCulling', 'displayNormal', 'normalType', 'displayTangent', 'displayInvisibleFaces', 'borderWidth']}
