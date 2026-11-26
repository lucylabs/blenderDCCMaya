"""Workflow: model a table. Cube 3x3 top, scale, extrude the 4 bottom corner faces into legs, bevel, smooth preview off,
move up, freeze, center pivot, rename, group."""
PARITY = {"limit": 'polyBevel3 -fraction width base on subdivided / extruded meshes is not fully identified (probes/p58, p62): Maya uses half the shortest edge on a plane or a plain cube (as the kit), shortest edge x (sqrt 2 - 1) on a subdivided cube (3x1x3: 0.1381 x fraction) and 0.7 x half an edge once corner faces are extruded into legs (0.1167, whatever the leg length or object scale); the kit gives 1/6, so every point is 0.02 off', "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

top = cmds.polyCube(w=1, h=1, d=1, sx=3, sy=1, sz=3)[0]
cmds.scale(4, 0.3, 2, top)
# bottom faces of a 3x1x3 cube are f[15:23]; corners 15, 17, 21, 23
legs = [top + ".f[%d]" % i for i in (15, 17, 21, 23)]
cmds.polyExtrudeFacet(legs, keepFacesTogether=False, localTranslateZ=2.5, ch=1)
cmds.polyBevel3(top, fraction=0.1, offsetAsFraction=True, segments=1, ch=1)
cmds.displaySmoothness(top, divisionsU=0, divisionsV=0, pointsWire=4, pointsShaded=1, polygonObject=1)
cmds.move(0, 3, 0, top)
cmds.makeIdentity(top, apply=True, t=1, r=1, s=1, n=0)
cmds.xform(top, centerPivots=True)
table = cmds.rename(top, "table_geo")
grp = cmds.group(table, n="table_grp")
out_counts = cmds.polyEvaluate(table, vertex=True, face=True, edge=True)
out_bbox = cmds.exactWorldBoundingBox(table)
out_rp = cmds.xform(table, q=True, ws=True, rp=True)
