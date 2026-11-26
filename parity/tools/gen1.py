import os
D = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
UVNOTE = '  # UVs: see 01_poly_cube (cmds.polyCube UV layout)'
S = {}

def sc(name, desc, parity, body):
    S[name] = '"""%s"""\nPARITY = %s\n\nimport maya.cmds as cmds\n\n%s\n' % (desc, parity, body.strip())

CUBE = '{"issues": [], "tol": {}, "skip": ["uvs"]}' + UVNOTE

# ---------------- modeling ----------------
sc("30_extrude_edge", "Edit Mesh > Extrude on one border edge of a 1x1 plane (polyExtrudeEdge, translateY 1).",
   '{"issues": [321], "tol": {}}',
   '''plane = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
out_node = cmds.polyExtrudeEdge(plane + ".e[0]", constructionHistory=True, keepFacesTogether=True, divisions=1,
                                twist=0, taper=1, offset=0, thickness=0, smoothingAngle=30, translateY=1)''')
sc("31_extrude_edge_local", "polyExtrudeEdge on two border edges of a plane, localTranslateZ 1 (along the face normal side), 2 divisions.",
   '{"issues": [321], "tol": {}}',
   '''plane = cmds.polyPlane(sx=2, sy=1, w=2, h=1)[0]
out_node = cmds.polyExtrudeEdge(plane + ".e[0]", plane + ".e[2]", keepFacesTogether=True, divisions=2, localTranslateZ=1)''')
sc("32_extrude_face_options", "polyExtrudeFacet on two cube faces with keepFacesTogether off, offset 0.1, localTranslateZ 0.5.",
   '{"issues": [378, 418], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyExtrudeFacet(cube + ".f[1]", cube + ".f[4]", keepFacesTogether=False, offset=0.1, localTranslateZ=0.5)''')
sc("33_extrude_vertex", "Edit Mesh > Extrude on one cube vertex (polyExtrudeVertex, length 1, width 0.5).",
   CUBE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyExtrudeVertex(cube + ".vtx[3]", length=1, width=0.5, divisions=1)''')
sc("34_bridge_edge", "Two 1x1 planes combined, Edit Mesh > Bridge between facing border edges (default options: 0 divisions).",
   '{"issues": [337], "tol": {}}',
   '''a = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
b = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
cmds.move(0, 0, -3, b)
merged = cmds.polyUnite(a, b, ch=1)[0]
# e[3] = a's edge at z=-1, e[4] = b's edge at z=-2
out_node = cmds.polyBridgeEdge(merged + ".e[3]", merged + ".e[4]", ch=1, divisions=0, twist=0, taper=1, curveType=0,
                               smoothingAngle=30, direction=0, sourceDirection=0, targetDirection=0)''')
sc("35_bridge_divisions", "Bridge with 3 divisions between the facing border edges of two combined planes.",
   '{"issues": [337], "tol": {}}',
   '''a = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
b = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
cmds.move(0, 0, -3, b)
merged = cmds.polyUnite(a, b, ch=1)[0]
out_node = cmds.polyBridgeEdge(merged + ".e[3]", merged + ".e[4]", divisions=3)''')
sc("36_append_polygon", "Mesh Tools > Append to Polygon: polyAppend a face between two border edges of two combined planes.",
   '{"issues": [], "tol": {}}',
   '''a = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
b = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
cmds.move(0, 0, -3, b)
merged = cmds.polyUnite(a, b, ch=1)[0]
out_node = cmds.polyAppend(merged, edge=[3, 4], ch=1)''')
sc("37_split_polysplit", "Multi-Cut basics: polySplit across the front face of a cube, from the middle of e[0] to the middle of e[1].",
   '{"issues": [27], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polySplit(cube, insertpoint=[(0, 0.5), (1, 0.5)], ch=1)''')
sc("38_connect", "Edit Mesh > Connect (polyConnectComponents) on two opposite edges of the front face.",
   '{"issues": [322, 421], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyConnectComponents(cube + ".e[0]", cube + ".e[1]", ch=1, insertWithEdgeFlow=False, adjustEdgeFlow=1)''')
sc("39_insert_edge_loop", "Insert Edge Loop (polySplitRing, weight 0.5) on the 4-edge ring around the cube's X axis.",
   '{"issues": [321], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polySplitRing(cube + ".e[0:3]", ch=1, splitType=1, weight=0.5, smoothingAngle=30, fixQuads=1,
                              insertWithEdgeFlow=0)''')
sc("40_merge_vertex", "Edit Mesh > Merge (polyMergeVertex, threshold 1.5) on the two front top vertices of a cube.",
   '{"issues": [530], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyMergeVertex(cube + ".vtx[2]", cube + ".vtx[3]", distance=1.5, alwaysMergeTwoVertices=False, ch=1)''')
sc("41_merge_to_center", "Merge the 4 top vertices of a cube to their center (polyMergeVertex with a large threshold).",
   '{"issues": [530], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyMergeVertex(cube + ".vtx[2:5]", distance=1000, ch=1)''')
sc("42_collapse_edge", "Edit Mesh > Collapse on one top edge of a cube (polyCollapseEdge).",
   CUBE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyCollapseEdge(cube + ".e[1]", ch=1)''')
sc("43_collapse_facet", "Collapse on the top face of a cube (polyCollapseFacet): the face becomes one vertex.",
   CUBE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyCollapseFacet(cube + ".f[1]", ch=1)''')
sc("44_delete_edge", "Delete Edge/Vertex on the middle edge of a 2x1 plane (polyDelEdge -cv 1): one quad left.",
   '{"issues": [], "tol": {}}',
   '''plane = cmds.polyPlane(sx=2, sy=1)[0]
out_node = cmds.polyDelEdge(plane + ".e[3]", cleanVertices=True, ch=1)''')
sc("45_delete_vertex", "Delete Edge/Vertex on the center vertex of a 2x2 plane (polyDelVertex).",
   '{"issues": [], "tol": {}}',
   '''plane = cmds.polyPlane(sx=2, sy=2)[0]
out_node = cmds.polyDelVertex(plane + ".vtx[4]", ch=1)''')
sc("46_add_divisions", "Edit Mesh > Add Divisions on the top face (polySubdivideFacet default: exponential, 1 level, quads).",
   CUBE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polySubdivideFacet(cube + ".f[1]", divisions=1, mode=0, subdMethod=0, ch=1)''')
sc("47_add_divisions_linear", "Add Divisions linear: polySubdivideFacet -sbm 1 -duv 2 -dvv 3 on the top face.",
   CUBE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polySubdivideFacet(cube + ".f[1]", subdMethod=1, divisionsU=2, divisionsV=3, mode=0, ch=1)''')
sc("48_poke", "Edit Mesh > Poke Face on the top face (polyPoke, default).",
   CUBE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyPoke(cube + ".f[1]", ch=1)''')
sc("49_wedge", "Edit Mesh > Wedge: the top face around its back edge e[2], 90 degrees, 4 divisions.",
   CUBE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyWedgeFace(cube + ".f[1]", edge=2, wedgeAngle=90, divisions=4, ch=1)''')
sc("50_chip_off", "Edit Mesh > Chip Off on the top face (polyChipOff -dup 0) moved up 0.5.",
   CUBE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyChipOff(cube + ".f[1]", duplicate=False, keepFacesTogether=True, translateY=0.5, ch=1)''')
sc("51_duplicate_face", "Edit Mesh > Duplicate (Duplicate Face) on the top face: polyChipOff -dup 1 then polySeparate, as the menu does.",
   CUBE,
   '''cube = cmds.polyCube()[0]
out_chip = cmds.polyChipOff(cube + ".f[1]", duplicate=True, keepFacesTogether=True, ch=1)
out_parts = cmds.polySeparate(cube, ch=1)
out_children = cmds.listRelatives(cube, children=True)''')
sc("52_extract", "Edit Mesh > Extract: polyChipOff -dup 0 on two faces, then polySeparate; names of the parts.",
   CUBE,
   '''cube = cmds.polyCube()[0]
cmds.polyChipOff(cube + ".f[1]", cube + ".f[4]", duplicate=False, keepFacesTogether=True, ch=1)
out_parts = cmds.polySeparate(cube, ch=1)
out_children = cmds.listRelatives(cube, children=True)''')
sc("53_mirror_half", "Mesh > Mirror on a half model: cube with its -X face deleted, moved +0.5 X, mirrored across world X (merge border).",
   CUBE,
   '''cube = cmds.polyCube()[0]
cmds.delete(cube + ".f[5]")
cmds.move(0.5, 0, 0, cube)
out_node = cmds.polyMirrorFace(cube, ws=True, cutMesh=1, axis=0, axisDirection=1, mergeMode=1, mergeThresholdType=0,
                               mergeThreshold=0.001, mirrorAxis=2, mirrorPosition=0, smoothingAngle=30, flipUVs=0, ch=1)''')
sc("54_circularize", "Mesh Tools > Circularize on the 4 middle faces of a 4x4 plane (polyCircularize defaults).",
   '{"issues": [465, 321], "tol": {}}',
   '''plane = cmds.polyPlane(sx=4, sy=4, w=4, h=4)[0]
out_node = cmds.polyCircularize(plane + ".f[5:6]", plane + ".f[9:10]", ch=1)''')
sc("55_triangulate", "Mesh > Triangulate a cube (polyTriangulate).",
   CUBE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyTriangulate(cube, ch=1)''')
sc("56_quadrangulate", "Mesh > Quadrangulate a triangulated 2x2 plane (polyQuad, angle 30).",
   '{"issues": [], "tol": {}}',
   '''plane = cmds.polyPlane(sx=2, sy=2)[0]
cmds.polyTriangulate(plane, ch=1)
out_node = cmds.polyQuad(plane, angle=30, keepGroupBorder=True, keepTextureBorders=True, keepHardEdges=True, ch=1)''')
sc("57_reduce", "Mesh > Reduce a 20x20 sphere to 50 percent (polyReduce defaults): counts and bounding box only.",
   '{"issues": [], "tol": {}, "skip": ["uvs", "points"]}',
   '''ball = cmds.polySphere()[0]
out_node = cmds.polyReduce(ball, ver=1, percentage=50, ch=1)
out_counts = cmds.polyEvaluate(ball, vertex=True, face=True)''')
for n, op, word in (("58_boolean_union", 1, "union"), ("59_boolean_difference", 2, "difference"), ("60_boolean_intersection", 3, "intersection")):
    sc(n, "Mesh > Booleans > %s of two overlapping cubes (polyCBoolOp -op %d): result name, counts, bounding box." % (word.capitalize(), op),
       '{"issues": [], "tol": {}, "skip": ["uvs", "points"]}',
       '''a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(0.5, 0.5, 0.5, b)
out_result = cmds.polyCBoolOp(a, b, op=%d, ch=1)
out_counts = cmds.polyEvaluate(out_result[0], vertex=True, face=True)''' % op)
sc("61_separate", "Mesh > Combine two cubes, then Mesh > Separate: names, parents and counts of the parts.",
   CUBE,
   '''a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(2, 0, 0, b)
merged = cmds.polyUnite(a, b, ch=1)[0]
out_parts = cmds.polySeparate(merged, ch=1)
out_children = cmds.listRelatives(merged, children=True)''')
sc("62_flip_edge", "Edit Mesh > Flip (polyFlipEdge) on the diagonal of a triangulated 1x1 plane.",
   '{"issues": [], "tol": {}}',
   '''plane = cmds.polyPlane(sx=1, sy=1)[0]
cmds.polyTriangulate(plane, ch=1)
out_node = cmds.polyFlipEdge(plane + ".e[4]", ch=1)''')
sc("63_soften_edge", "Mesh Display > Soften Edge on a cube (polySoftEdge -a 180): per face-corner vertex normals.",
   '{"issues": [342], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polySoftEdge(cube, angle=180, ch=1)''')
sc("64_harden_edge", "Mesh Display > Harden Edge on a sphere (polySoftEdge -a 0): per face-corner vertex normals.",
   '{"issues": [342], "tol": {}, "skip": ["uvs", "edge_ids"], "dump": ["normals"]}  # sphere edge ids: see 02',
   '''ball = cmds.polySphere(sx=8, sy=6)[0]
out_node = cmds.polySoftEdge(ball, angle=0, ch=1)''')
sc("65_default_normals", "Default normals of a cylinder (hard caps, soft sides) and of a soft-edged cube: per face-corner normals.",
   '{"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}',
   '''cyl = cmds.polyCylinder(sx=8)[0]
cube = cmds.polyCube()[0]
cmds.move(3, 0, 0, cube)
cmds.polySoftEdge(cube, angle=30, ch=1)''')
sc("66_reverse_normals", "Mesh Display > Reverse (polyNormal -nm 0) on a cube's top face and on a whole plane.",
   '{"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyNormal(cube + ".f[1]", normalMode=0, userNormalMode=0, ch=1)
plane = cmds.polyPlane(sx=1, sy=1)[0]
cmds.move(3, 0, 0, plane)
cmds.polyNormal(plane, normalMode=0, userNormalMode=0, ch=1)''')
sc("67_fill_hole", "Mesh > Fill Hole (polyCloseBorder) on a cube with its top face deleted.",
   CUBE,
   '''cube = cmds.polyCube()[0]
cmds.delete(cube + ".f[1]")
out_node = cmds.polyCloseBorder(cube, ch=1)''')
sc("68_crease", "Edit Mesh > Crease: polyCrease value 2 on the 4 top edges of a cube, query, then smooth (polySmooth dv 1).",
   '{"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["creases"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyCrease(cube + ".e[1]", cube + ".e[2]", cube + ".e[6]", cube + ".e[7]", value=2)
out_query = cmds.polyCrease(cube + ".e[1]", query=True, value=True)''')
sc("69_crease_smooth", "Crease 2 on the 4 top edges of a cube, then Mesh > Smooth (dv 1): the smoothed shape keeps the hard top.",
   '{"issues": [], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
cmds.polyCrease(cube + ".e[1]", cube + ".e[2]", cube + ".e[6]", cube + ".e[7]", value=2)
out_node = cmds.polySmooth(cube, divisions=1, ch=1)''')
sc("70_poly_cube_options", "polyCube -w 2 -h 3 -d 4 -sx 2 -sy 3 -sz 4: counts, positions, UVs.",
   '{"issues": [], "tol": {}}',
   '''out_node = cmds.polyCube(w=2, h=3, d=4, sx=2, sy=3, sz=4)''')
sc("71_poly_sphere_options", "polySphere -r 2 -sx 8 -sy 6.",
   '{"issues": [], "tol": {}}',
   '''out_node = cmds.polySphere(r=2, sx=8, sy=6)''')
sc("72_poly_cylinder_options", "polyCylinder -r 1 -h 3 -sx 12 -sy 2 -sc 1 (cap subdivisions).",
   '{"issues": [12, 259], "tol": {}}',
   '''out_node = cmds.polyCylinder(r=1, h=3, sx=12, sy=2, sc=1)''')
sc("73_poly_prism", "Default polyPrism.", '{"issues": [], "tol": {}}', '''out_node = cmds.polyPrism()''')
sc("74_poly_pyramid", "Default polyPyramid.", '{"issues": [], "tol": {}}', '''out_node = cmds.polyPyramid()''')
sc("75_poly_pipe", "Default polyPipe.", '{"issues": [], "tol": {}}', '''out_node = cmds.polyPipe()''')
sc("76_poly_helix", "Default polyHelix.", '{"issues": [], "tol": {}}', '''out_node = cmds.polyHelix()''')
sc("77_poly_platonic", "Default polyPlatonic (Platonic Solids, modelingToolkit).", '{"issues": [], "tol": {}}', '''out_node = cmds.polyPlatonic()''')

for k, v in S.items():
    with open(os.path.join(D, k + ".py"), "w") as fh:
        fh.write(v)
print(len(S))
