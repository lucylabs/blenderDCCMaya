import os
D = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
S = {}
def add(name, doc, body, issues="[]", tol="{}", skip='["uvs"]', dump=None):
    p = '{"issues": %s, "tol": %s, "skip": %s%s}' % (issues, tol, skip, (', "dump": %s' % dump) if dump else "")
    S[name] = '"""%s"""\nPARITY = %s\n\nimport maya.cmds as cmds\n\n' % (doc, p) + body
FV = "out_faces = cmds.polyInfo(m, faceToVertex=True)\n"
PL = "m = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n='pl')[0]\n"
CUBE = "m = cmds.polyCube(n='box')[0]\n"
add("680_xm_spin_edge", "Edit Mesh > Spin Edge Forward (polySpinEdge -of 1) of the inner edge e[3] of a 2 x 2 plane.",
    PL + "out_node = cmds.polySpinEdge(m + '.e[3]', of=1, ch=True)\n" + FV, issues="[321]")
add("681_xm_spin_edge_back", "Edit Mesh > Spin Edge Backward (polySpinEdge -of -1) of e[3] on a 2 x 2 plane.",
    PL + "cmds.polySpinEdge(m + '.e[3]', of=-1)\n" + FV, issues="[321]")
add("682_xm_move_vertex_t", "polyMoveVertex -t 0 1 0 (world translate) on cube vertex 2 (Transform Component node).",
    CUBE + "cmds.rotate(0, 45, 0, m)\nout_node = cmds.polyMoveVertex(m + '.vtx[2]', t=(0, 1, 0))\nout_p = cmds.pointPosition(m + '.vtx[2]')\n", issues="[321]")
add("683_xm_move_vertex_local", "polyMoveVertex -ltz 0.5 (local translate along the vertex normal) on cube vertices 2 and 3.",
    CUBE + "cmds.polyMoveVertex(m + '.vtx[2:3]', ltz=0.5)\nout_p = cmds.pointPosition(m + '.vtx[2]')\n", issues="[321]")
add("684_xm_move_edge_local", "polyMoveEdge -ltz 0.5 (Transform Component, local Z = along the edge normal) on cube edge e[1].",
    CUBE + "cmds.polyMoveEdge(m + '.e[1]', ltz=0.5)\nout_p = cmds.pointPosition(m + '.vtx[2]')\n", issues="[321]")
add("685_xm_move_facet_local", "polyMoveFacet -ltz 1 (Transform Component along the face normal) on the top face of a rotated cube.",
    CUBE + "cmds.rotate(30, 0, 0, m)\ncmds.polyMoveFacet(m + '.f[1]', ltz=1)\nout_p = cmds.pointPosition(m + '.vtx[2]')\n", issues="[321]")
add("686_xm_move_facet_scale", "polyMoveFacet -ls 0.5 0.5 1 (local scale) plus -ltz 0.5 on the top face of a cube.",
    CUBE + "cmds.polyMoveFacet(m + '.f[1]', ls=(0.5, 0.5, 1), ltz=0.5)\n", issues="[321]")
add("687_xm_move_facet_world_scale", "polyMoveFacet -s 2 1 2 -pvt 0 0.5 0 (world scale about the face centre) on the top face.",
    CUBE + "cmds.polyMoveFacet(m + '.f[1]', s=(2, 1, 2), pvt=(0, 0.5, 0))\n", issues="[321]")
add("688_xm_slide_edge", "Edge slide (polySlideEdge -ed 0.25) of the middle edge loop of a 1 x 3 subdivided cube.",
    "m = cmds.polyCube(sy=2, n='box')[0]\ncmds.polySlideEdge(m + '.e[2:3]', m + '.e[14:15]', ed=0.25)\nout_p = cmds.pointPosition(m + '.vtx[2]')\n", issues="[262, 391]")
add("689_xm_slide_edge_abs", "polySlideEdge -a (absolute) -ed 0.2 of the middle loop of a 2-high cube.",
    "m = cmds.polyCube(sy=2, n='box')[0]\ncmds.polySlideEdge(m + '.e[2:3]', m + '.e[14:15]', a=True, ed=0.2)\n", issues="[262, 391]")
add("690_xm_extrude_kft_off_div", "polyExtrudeFacet -kft 0 -divisions 2 -ltz 1 on two adjacent cube faces (top and right).",
    CUBE + "out_node = cmds.polyExtrudeFacet(m + '.f[1]', m + '.f[4]', kft=False, divisions=2, ltz=1)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[184, 418]")
add("691_xm_extrude_kft_on_div", "polyExtrudeFacet -kft 1 -divisions 3 -ltz 1.5 on two adjacent cube faces.",
    CUBE + "cmds.polyExtrudeFacet(m + '.f[1]', m + '.f[4]', kft=True, divisions=3, ltz=1.5)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[184, 418]")
add("692_xm_bevel_mitering_uniform", "polyBevel3 -mitering 1 (uniform) -segments 2 -fraction 0.3 on all edges of a cube.",
    CUBE + "cmds.polyBevel3(m + '.e[*]', fraction=0.3, segments=2, mitering=1)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[149, 213]")
add("693_xm_bevel_mitering_patch", "polyBevel3 -mitering 2 (patch) -segments 2 on the three edges at one cube corner.",
    CUBE + "cmds.polyBevel3(m + '.e[0]', m + '.e[4]', m + '.e[10]', fraction=0.3, segments=2, mitering=2)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[149, 213]")
add("694_xm_bevel_chamfer_off", "polyBevel3 -chamfer 0 -segments 2 -fraction 0.4 on cube edge e[4].",
    CUBE + "cmds.polyBevel3(m + '.e[4]', fraction=0.4, segments=2, chamfer=False)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[368]")
add("695_xm_bevel_chamfer_off_3seg", "polyBevel3 -chamfer 0 -segments 3 -depth 1 on the four top edges of a cube.",
    CUBE + "cmds.polyBevel3(m + '.e[1]', m + '.e[2]', m + '.e[6]', m + '.e[7]', fraction=0.3, segments=3, chamfer=False)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[368]")
add("696_xm_cut", "Mesh Tools > Cut Faces (polyCut -pc 0 0.2 0 -ro 0 0 20) through a cube: faces split, nothing deleted.",
    CUBE + "out_node = cmds.polyCut(m, pc=(0, 0.2, 0), ro=(0, 0, 20), ch=True)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n")
add("697_xm_cut_delete", "polyCut -df 1 (delete cut faces) through a cube at y 0.1 rotated 90 about X (cut plane faces Y).",
    CUBE + "cmds.polyCut(m, pc=(0, 0.1, 0), ro=(90, 0, 0), df=True)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n")
add("698_xm_project_curve", "Mesh Tools > Project Curve on Mesh (polyProjectCurve -d 0 -1 0) of a line over a plane: curve count.",
    "m = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n='pl')[0]\nc = cmds.curve(d=1, p=[(-1.5, 2, -1.5), (1.5, 2, 1.5)], n='line')\n"
    "out_nodes = cmds.polyProjectCurve(m, c, d=(0, -1, 0))\n", dump='["nurbs"]')
add("699_xm_duplicate_edge", "Mesh Tools > Offset Edge Loop (polyDuplicateEdge -of 0.5) of the middle loop of a 2-high cylinder.",
    "m = cmds.polyCylinder(sx=8, sy=2, n='cyl')[0]\nout_node = cmds.polyDuplicateEdge(m + '.e[8:15]', of=0.5)\nout_counts = cmds.polyEvaluate(m, v=True, f=True, e=True)\n", issues="[321]")
add("700_xm_duplicate_edge_quarter", "polyDuplicateEdge -of 0.25 of one vertical edge of a 2 x 2 plane (a single edge offset).",
    PL + "cmds.polyDuplicateEdge(m + '.e[3]', of=0.25)\nout_counts = cmds.polyEvaluate(m, v=True, f=True, e=True)\n", issues="[321]")
add("701_xm_merge_edge", "polyMergeEdge (Merge Edge Tool) of the touching border edges of two combined 1 x 1 planes.",
    "a = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n='pa')[0]\nb = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n='pb')[0]\ncmds.move(1, 0, 0, b)\n"
    "m = cmds.polyUnite(a, b, ch=False, n='merged')[0]\ncmds.polyMergeEdge(m, fe=2, se=5, mm=1)\nout_counts = cmds.polyEvaluate(m, v=True, f=True, e=True)\n")
add("702_xm_merge_edge_first", "polyMergeEdge -mm 0 (to the first edge) of two border edges 0.5 apart.",
    "a = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n='pa')[0]\nb = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n='pb')[0]\ncmds.move(1.5, 0, 0, b)\n"
    "m = cmds.polyUnite(a, b, ch=False, n='merged')[0]\ncmds.polyMergeEdge(m, fe=2, se=5, mm=0)\nout_counts = cmds.polyEvaluate(m, v=True, f=True, e=True)\n")
BR = "m = cmds.polyCylinder(sx=8, sy=3, h=6, n='cyl')[0]\ncmds.delete(m + '.f[8:15]')\n"
add("703_xm_bridge_blend_taper", "Edit Mesh > Bridge (polyBridgeEdge -curveType 1 blend -divisions 3 -taper 0.5) across a cylinder's removed middle row.",
    BR + "out_node = cmds.polyBridgeEdge(m + '.e[8:15]', m + '.e[16:23]', curveType=1, divisions=3, taper=0.5)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[337]")
add("704_xm_bridge_linear_div", "polyBridgeEdge -curveType 0 (linear) -divisions 2 -twist 0 across a cylinder's removed middle row.",
    BR + "cmds.polyBridgeEdge(m + '.e[8:15]', m + '.e[16:23]', curveType=0, divisions=2)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[337]")
add("705_xm_bridge_smooth_path", "polyBridgeEdge -curveType 2 (smooth path + curve, no curve given) -divisions 4 -taper 1.5.",
    BR + "cmds.polyBridgeEdge(m + '.e[8:15]', m + '.e[16:23]', curveType=2, divisions=4, taper=1.5)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[337]")
add("706_xm_fill_hole_both_caps", "Mesh > Fill Hole (polyCloseBorder) on a cylinder with both caps deleted: two 8-sided faces.",
    "m = cmds.polyCylinder(sx=8, sy=1, n='cyl')[0]\ncmds.delete(m + '.f[8:9]')\nout_node = cmds.polyCloseBorder(m)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[337, 463]")
add("707_xm_fill_hole_one_edge", "Fill Hole with only one border edge of the bottom hole selected (fills that hole only).",
    "m = cmds.polyCylinder(sx=8, sy=1, n='cyl')[0]\ncmds.delete(m + '.f[8:9]')\ncmds.polyCloseBorder(m + '.e[0]')\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[337, 463]")
add("708_xm_fill_hole_plane_object", "Fill Hole on a whole 3 x 3 plane with its centre face deleted: inner hole and outer border both filled.",
    "m = cmds.polyPlane(w=3, h=3, sx=3, sy=3, n='pl')[0]\ncmds.delete(m + '.f[4]')\ncmds.polyCloseBorder(m)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[337, 463]")
add("709_xm_fill_hole_inner_edges", "Fill Hole with the 4 edges of a plane's inner hole selected: only the hole is filled.",
    "m = cmds.polyPlane(w=3, h=3, sx=3, sy=3, n='pl')[0]\ncmds.delete(m + '.f[4]')\nb = cmds.polyListComponentConversion(m + '.vtx[5]', fv=True, te=True)\n"
    "cmds.select(m + '.e[*]')\ncmds.polySelectConstraint(m=2, t=0x8000, w=1)\ncmds.polySelectConstraint(dis=True)\n"
    "border = cmds.ls(sl=True, fl=True)\ninner = [e for e in border if e in set(cmds.ls(cmds.polyListComponentConversion(m + '.vtx[5]', m + '.vtx[6]', m + '.vtx[9]', m + '.vtx[10]', fv=True, te=True), fl=True))]\n"
    "out_inner = inner\ncmds.polyCloseBorder(inner)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n", issues="[337, 463]")
for n, src in S.items():
    open(os.path.join(D, n + ".py"), "w").write(src)
print(len(S))
