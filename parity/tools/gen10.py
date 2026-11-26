"""Generate batch-10 parity scenarios (1400+) into parity/scenarios/."""
import os
import sys

OUT = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
GE, DS, UV, SH, HS, TX = "Graph Editor", "Dope Sheet", "UV Editor", "Shape Editor", "Hypershade", "Trax Editor"

KEY4 = '''c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
'''
QT = '''out_itt = cmds.keyTangent(c, attribute="translateY", q=True, inTangentType=True)
out_ott = cmds.keyTangent(c, attribute="translateY", q=True, outTangentType=True)
out_samples = [cmds.getAttr(c + ".translateY", time=t) for t in (3, 6, 10, 12, 15, 20)]
'''
CUBE_AUTO = '''c = cmds.polyCube(n="box")[0]
cmds.polyAutoProjection(c + ".f[*]")
'''
QUV = '''out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
'''
RESTORE_TAN = 'cmds.keyTangent(g=True, inTangentType="auto", outTangentType="auto")   # Maya keeps the default in its prefs: restore it\n'

OVL = '''a = cmds.polyPlane(n="p1", sx=1, sy=1)[0]
b = cmds.polyPlane(n="p2", sx=1, sy=1)[0]
cmds.move(2, 0, 0, b)
c = cmds.polyUnite(a, b, n="box", ch=False)[0]
cmds.select(c + ".f[*]")
'''
SPECS = []   # (slug, desc, menu, body, extra)


def add(slug, desc, menu, body, mel=False, **extra):
    SPECS.append((slug, desc, menu, body, mel, extra))


# --- Graph Editor > Tangents: In / Out / Default In / Default Out (keyTangent) ----------------------------------------
TAN = {"auto": "Auto/Auto Span", "autoease": "Auto/Auto Ease", "automix": "Auto/Auto Mix",
       "autocustom": "Auto/Auto Custom", "spline": "Spline", "linear": "Linear", "clamped": "Clamped",
       "step": "Stepped", "stepnext": "Stepped Next", "flat": "Flat", "fixed": "Fixed", "plateau": "Plateau"}
for t in ("auto", "autoease", "automix", "autocustom", "clamped", "step", "stepnext", "fixed"):
    add("ge_in_tangent_" + t, "Graph Editor > Tangents > In Tangent > %s on the key at frame 8." % TAN[t].replace("/", " > "),
        [GE + "/Tangents/In Tangent/" + TAN[t]],
        KEY4 + 'cmds.keyTangent(c, attribute="translateY", t=(8, 8), inTangentType="%s")\n' % t + QT)
for t in ("auto", "autoease", "automix", "autocustom", "spline", "stepnext", "fixed", "plateau"):
    add("ge_out_tangent_" + t, "Graph Editor > Tangents > Out Tangent > %s on the key at frame 8." % TAN[t].replace("/", " > "),
        [GE + "/Tangents/Out Tangent/" + TAN[t]],
        KEY4 + 'cmds.keyTangent(c, attribute="translateY", t=(8, 8), outTangentType="%s")\n' % t + QT)
for t in ("autoease", "automix", "autocustom", "spline", "flat", "plateau"):
    lab = TAN[t].split("/")[-1]
    add("ge_default_in_" + t, "Graph Editor > Tangents > Default In Tangent > %s, then keys set." % lab,
        [GE + "/Tangents/Default In Tangent/" + lab],
        'cmds.keyTangent(g=True, inTangentType="%s")\n' % t + KEY4 + QT + RESTORE_TAN)
for t in ("autoease", "automix", "autocustom", "spline", "linear", "clamped", "plateau"):
    lab = TAN[t].split("/")[-1]
    add("ge_default_out_" + t, "Graph Editor > Tangents > Default Out Tangent > %s, then keys set." % lab,
        [GE + "/Tangents/Default Out Tangent/" + lab],
        'cmds.keyTangent(g=True, outTangentType="%s")\n' % t + KEY4 + QT + RESTORE_TAN)

# --- Graph Editor: curves, buffer, weights, select ---------------------------------------------------------------------
add("ge_euler_filter", "Graph Editor > Curves > Euler Filter (filterCurve -filter euler) on rotate curves with a 340-degree flip.",
    [GE + "/Curves/Euler Filter"], '''c = cmds.polyCube(n="box")[0]
for t, (x, y, z) in ((1, (0, 0, 0)), (5, (170, 10, 0)), (9, (-170, 20, 0)), (13, (-150, 30, 0))):
    cmds.setKeyframe(c, attribute="rotateX", t=t, v=x)
    cmds.setKeyframe(c, attribute="rotateY", t=t, v=y)
    cmds.setKeyframe(c, attribute="rotateZ", t=t, v=z)
cmds.filterCurve(c + ".rotateX", c + ".rotateY", c + ".rotateZ", filter="euler")
out_rx = cmds.keyframe(c, attribute="rotateX", q=True, valueChange=True)
out_ry = cmds.keyframe(c, attribute="rotateY", q=True, valueChange=True)
''')
add("ge_key_sync", "Graph Editor > Curves > Key Sync Filter (filterCurve -filter keySync): translateX / Y keyed at different frames.",
    [GE + "/Curves/Key Sync Filter"], '''c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (10, 5)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
for t, v in ((5, 1), (15, 3)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
cmds.filterCurve(c + ".translateX", c + ".translateY", filter="keySync")
out_tx = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_ty = cmds.keyframe(c, attribute="translateY", q=True, timeChange=True)
''')
add("ge_rot_interp_quaternion_cubic", "Graph Editor > Curves > Change Rotation Interp > Quaternion Cubic (rotationInterpolation -c quaternionSquad).",
    [GE + "/Curves/Change Rotation Interp/Quaternion Cubic"], '''c = cmds.polyCube(n="box")[0]
for t, (x, y) in ((1, (0, 0)), (12, (90, 45)), (24, (30, 120))):
    cmds.setKeyframe(c, attribute="rotateX", t=t, v=x)
    cmds.setKeyframe(c, attribute="rotateY", t=t, v=y)
    cmds.setKeyframe(c, attribute="rotateZ", t=t, v=0)
cmds.rotationInterpolation(c + ".rotateX", c + ".rotateY", c + ".rotateZ", convert="quaternionSquad")
out_r6 = cmds.getAttr(c + ".rotate", time=6)
out_r18 = cmds.getAttr(c + ".rotate", time=18)
''')
add("ge_buffer_snapshot_swap", "Graph Editor > Curves > Buffer Curve > Snapshot, a key edited, then Swap Buffer Curve (bufferCurve).",
    [GE + "/Curves/Buffer Curve/Snapshot", GE + "/Curves/Swap Buffer Curve"], KEY4 + '''cmds.selectKey(c, attribute="translateY")
cmds.bufferCurve(animation="keys", overwrite=True)
cmds.keyframe(c, attribute="translateY", t=(8, 8), absolute=True, valueChange=20)
cmds.bufferCurve(animation="keys", swap=True)
out_vals = cmds.keyframe(c, attribute="translateY", q=True, valueChange=True)
''')
add("ge_select_unsnapped", "Graph Editor > Edit > Select Unsnapped (selectKey -unsnappedKeys) with keys at 1, 4.5, 8, 10.25.",
    [GE + "/Edit/Select Unsnapped", DS + "/Edit/Select Unsnapped"], '''c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (4.5, 2), (8, 4), (10.25, 1)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.selectKey(c, attribute="translateX", unsnappedKeys=True)
out_sel = cmds.keyframe(c, attribute="translateX", q=True, selected=True, timeChange=True)
''')
add("ge_default_weighted", "Graph Editor > Curves > Default Tangent Weight > Weighted Tangents (keyTangent -g -wt 1), then keys set.",
    [GE + "/Curves/Default Tangent Weight/Weighted Tangents"],
    'cmds.keyTangent(g=True, weightedTangents=True)\n' + KEY4 +
    'out_wt = cmds.keyTangent(c, attribute="translateY", q=True, weightedTangents=True)\n' +
    QT + 'cmds.keyTangent(g=True, weightedTangents=False)   # Maya keeps the default in its prefs: restore it\n')
add("ge_default_nonweighted", "Graph Editor > Curves > Default Tangent Weight > Non-weighted Tangents (keyTangent -g -wt 0), then keys set.",
    [GE + "/Curves/Default Tangent Weight/Non-weighted Tangents"],
    'cmds.keyTangent(g=True, weightedTangents=False)\n' + KEY4 +
    'out_wt = cmds.keyTangent(c, attribute="translateY", q=True, weightedTangents=True)\n' + QT)

# --- UV Editor ---------------------------------------------------------------------------------------------------------
add("uve_stack_shells", "UV Editor > Modify > Stack Shells (texStackShells) on a cube's six automatic-projection shells.",
    [UV + "/Modify/Stack Shells"], CUBE_AUTO + 'cmds.select(c + ".f[*]")\nmel.eval("texStackShells {}")\n' + QUV, mel=True,
    tol={"uv": 1e-3})
add("uve_unstack_shells", "UV Editor > Modify > Unstack Shells (UVUnstackShells) on two combined planes whose UV shells overlap.",
    [UV + "/Modify/Unstack Shells"], OVL + 'mel.eval("UVUnstackShells")\n' + QUV,
    mel=True)
add("uve_orient_shells", "UV Editor > Modify > Orient Shells (texOrientShells) on a cube's shells rotated 30 degrees.",
    [UV + "/Modify/Orient Shells"], CUBE_AUTO + 'cmds.polyEditUV(c + ".map[*]", pivotU=0.5, pivotV=0.5, angle=30)\ncmds.select(c + ".f[*]")\nmel.eval("texOrientShells")\n' + QUV,
    mel=True, tol={"uv": 1e-3})
add("uve_orient_to_edges", "UV Editor > Modify > Orient Shells to Edges (texOrientEdge) on one edge of a rotated plane.",
    [UV + "/Modify/Orient Shells to Edges"], '''c = cmds.polyPlane(n="box", sx=1, sy=1)[0]
cmds.polyEditUV(c + ".map[*]", pivotU=0.5, pivotV=0.5, angle=20)
cmds.select(c + ".e[0]")
mel.eval("texOrientEdge")
''' + QUV, mel=True, tol={"uv": 1e-3})
add("uve_gather_shells", "UV Editor > Modify > Gather Shells (texGatherShells): one shell moved outside 0-1.",
    [UV + "/Modify/Gather Shells"], CUBE_AUTO + 'cmds.polyEditUV(c + ".map[0:3]", u=2.5, v=1.5)\ncmds.select(c + ".f[*]")\nmel.eval("texGatherShells")\n' + QUV,
    mel=True)
add("uve_distribute_shells", "UV Editor > Modify > Distribute Shells (DistributeShells, default options) on two combined planes whose UV shells overlap.",
    [UV + "/Modify/Distribute Shells"], OVL + 'mel.eval("DistributeShells")\n' + QUV, mel=True)
add("uve_stack_similar", "UV Editor > Modify > Stack Similar Shells (UVStackSimilarShells) on a cube's shells.",
    [UV + "/Modify/Stack Similar Shells"], CUBE_AUTO + 'cmds.select(c + ".f[*]")\nmel.eval("UVStackSimilarShells")\n' + QUV, mel=True)
add("uve_snap_stack", "UV Editor > Modify > Snap and Stack (texSnapStackShells) on a cube's shells.",
    [UV + "/Modify/Snap and Stack"], CUBE_AUTO + 'cmds.select(c + ".f[*]")\nmel.eval("texSnapStackShells")\n' + QUV, mel=True)
add("uve_linear_align", "UV Editor > Modify > Linear Align (texLinearAlignUVs) on a jittered row of plane UVs.",
    [UV + "/Modify/Linear Align"], '''c = cmds.polyPlane(n="box", sx=4, sy=1)[0]
cmds.polyEditUV(c + ".map[1]", v=0.05)
cmds.polyEditUV(c + ".map[3]", v=-0.04)
cmds.select(c + ".map[0:4]")
mel.eval("texLinearAlignUVs")
''' + QUV, mel=True)
add("uve_align", "UV Editor > Modify > Align (AlignUV, default options: U min) on a plane's top row.",
    [UV + "/Modify/Align"], '''c = cmds.polyPlane(n="box", sx=4, sy=1)[0]
cmds.polyEditUV(c + ".map[6]", v=0.05)
cmds.polyEditUV(c + ".map[8]", u=-0.04)
cmds.select(c + ".map[5:9]")
mel.eval("AlignUV")
''' + QUV, mel=True)
add("uve_match_uvs", "UV Editor > Modify > Match UVs (MatchUVs, default tolerance) on two near UVs of a cut plane.",
    [UV + "/Modify/Match UVs"], '''c = cmds.polyPlane(n="box", sx=2, sy=1)[0]
cmds.polyMapCut(c + ".e[2]")
cmds.polyEditUV(c + ".map[*]", u=0.0)
n = cmds.polyEvaluate(c, uvcoord=True)
cmds.polyEditUV(c + ".map[%d]" % (n - 1), u=0.003)
cmds.select(c + ".map[*]")
mel.eval("MatchUVs")
''' + QUV, mel=True)
add("uve_map_border", "UV Editor > Modify > Map Border (MapUVBorder, default options) on a cylinder's side shell.",
    [UV + "/Modify/Map Border"], '''c = cmds.polyPlane(n="box", sx=3, sy=3)[0]
cmds.select(c + ".f[*]")
mel.eval("MapUVBorder")
''' + QUV, mel=True, tol={"uv": 1e-3})
add("uve_straighten_shell", "UV Editor > Modify > Straighten Shell (texStraightenShell) on a sheared plane.",
    [UV + "/Modify/Straighten Shell"], '''c = cmds.polyPlane(n="box", sx=3, sy=3)[0]
cmds.polyEditUV(c + ".map[4:7]", u=0.05)
cmds.select(c + ".map[*]")
mel.eval("texStraightenShell")
''' + QUV, mel=True, tol={"uv": 1e-3})
add("uve_straighten_uvs", "UV Editor > Modify > Straighten UVs (UVStraighten, default options) on a jittered plane.",
    [UV + "/Modify/Straighten UVs"], '''c = cmds.polyPlane(n="box", sx=3, sy=3)[0]
cmds.polyEditUV(c + ".map[5]", u=0.02, v=0.03)
cmds.polyEditUV(c + ".map[10]", u=-0.02, v=0.01)
cmds.select(c + ".map[*]")
mel.eval("UVStraighten")
''' + QUV, mel=True, tol={"uv": 1e-3})
add("uve_layout_along", "UV Editor > Modify > Layout Along (LayoutUVAlong, default options) on a cube's shells.",
    [UV + "/Modify/Layout Along"], CUBE_AUTO + 'cmds.select(c + ".f[*]")\nmel.eval("LayoutUVAlong")\n' + QUV, mel=True)
add("uve_distribute_uvs", "UV Editor > Modify > Distribute UVs (DistributeUVs, default options) on a plane row.",
    [UV + "/Modify/Distribute UVs"], '''c = cmds.polyPlane(n="box", sx=4, sy=1)[0]
cmds.polyEditUV(c + ".map[1]", u=0.08)
cmds.polyEditUV(c + ".map[2]", u=0.05)
cmds.select(c + ".map[0:4]")
mel.eval("DistributeUVs")
''' + QUV, mel=True)
add("uve_cycle", "UV Editor > Modify > Cycle (polyRotateUVsByVertex) on one cube face.",
    [UV + "/Modify/Cycle"], '''c = cmds.polyCube(n="box")[0]
cmds.select(c + ".f[1]")
mel.eval("polyRotateUVsByVertex")
''' + QUV, mel=True)
add("uve_split", "UV Editor > Cut/Sew > Split (SplitUV) on the shared UV of a plane's middle.",
    [UV + "/Cut/Sew/Split"], '''c = cmds.polyPlane(n="box", sx=2, sy=2)[0]
cmds.select(c + ".map[4]")
mel.eval("SplitUV")
''' + QUV, mel=True)
add("uve_stitch_together", "UV Editor > Cut/Sew > Stitch Together (StitchTogether) on a cut plane edge.",
    [UV + "/Cut/Sew/Stitch Together"], '''c = cmds.polyPlane(n="box", sx=2, sy=1)[0]
cmds.polyMapCut(c + ".e[2]")
cmds.polyEditUV(c + ".f[1]", u=0.3)
cmds.select(c + ".e[2]")
mel.eval("StitchTogether")
''' + QUV, mel=True)
add("uve_grid_shell", "UV Editor > Cut/Sew > Create Shell (Grid) (GridUV, default options) on a cube's faces.",
    [UV + "/Cut/Sew/Create Shell (Grid)"], CUBE_AUTO + 'cmds.select(c + ".f[0:1]")\nmel.eval("GridUV")\n' + QUV, mel=True)
add("uve_normal_based", "UV Editor > Create > Normal-based (UVNormalBasedProjection) on two adjacent cube faces.",
    [UV + "/Create/Normal-based", "UV/Normal-Based"], '''c = cmds.polyCube(n="box")[0]
cmds.select(c + ".f[0:1]")
mel.eval("UVNormalBasedProjection")
''' + QUV, mel=True)
add("uve_delete_uvs", "UV Editor > Edit > Delete (DeleteUVs = polyMapDel) on two cube faces.",
    [UV + "/Edit/Delete"], '''c = cmds.polyCube(n="box")[0]
cmds.select(c + ".f[0:1]")
mel.eval("DeleteUVs")
''' + QUV, mel=True)
add("uve_copy_paste", "UV Editor > Edit > Copy / Paste (CopyUVs / PasteUVs = polyClipboard -uv) from one face to another.",
    [UV + "/Edit/Copy", UV + "/Edit/Paste"], '''c = cmds.polyCube(n="box")[0]
cmds.polyEditUV(c + ".map[0:3]", pivotU=0.5, pivotV=0.125, angle=90)
cmds.select(c + ".f[0]")
mel.eval("CopyUVs")
cmds.select(c + ".f[1]")
mel.eval("PasteUVs")
''' + QUV, mel=True)
add("uve_select_overlapping", "UV Editor > Select > Overlapping (SelectUVOverlappingComponents) after stacking two shells.",
    [UV + "/Select/Overlapping"], CUBE_AUTO + '''cmds.polyEditUV(c + ".map[0:3]", u=0.0)
cmds.select(c + ".f[0:1]")
mel.eval("texStackShells {}")
cmds.select(c + ".f[*]")
mel.eval("SelectUVOverlappingComponents")
out_sel = cmds.ls(sl=True, flatten=True)
''', mel=True)
add("uve_select_nonoverlapping", "UV Editor > Select > Non-Overlapping (SelectUVNonOverlappingComponents) after stacking two shells.",
    [UV + "/Select/Non-Overlapping"], CUBE_AUTO + '''cmds.select(c + ".f[0:1]")
mel.eval("texStackShells {}")
cmds.select(c + ".f[*]")
mel.eval("SelectUVNonOverlappingComponents")
out_sel = cmds.ls(sl=True, flatten=True)
''', mel=True)
add("uve_select_unmapped", "UV Editor > Select > Unmapped Faces (SelectUnmappedFaces) after deleting two faces' UVs.",
    [UV + "/Select/Unmapped Faces"], '''c = cmds.polyCube(n="box")[0]
cmds.polyMapDel(c + ".f[2:3]")
cmds.select(c)
mel.eval("SelectUnmappedFaces")
out_sel = cmds.ls(sl=True, flatten=True)
''', mel=True)
add("uve_select_texture_borders", "UV Editor > Select > Texture Borders (SelectUVBorderComponents) on a cube with one face selected.",
    [UV + "/Select/Texture Borders"], '''c = cmds.polyCube(n="box")[0]
cmds.select(c + ".f[1]")
mel.eval("SelectUVBorderComponents")
out_sel = cmds.ls(sl=True, flatten=True)
''', mel=True)
add("uve_contained_faces", "UV Editor > Select > Filter Selection > Contained Faces (ConvertSelectionToContainedFaces) from a vertex set.",
    [UV + "/Select/Filter Selection/Contained Faces"], '''c = cmds.polyPlane(n="box", sx=3, sy=3)[0]
cmds.select(c + ".vtx[0:2]", c + ".vtx[4:6]", c + ".vtx[8:10]")
mel.eval("ConvertSelectionToContainedFaces")
out_sel = cmds.ls(sl=True, flatten=True)
''', mel=True)
add("uve_uvset_copy_map1", "UV Editor > UV Sets > Copy UVs to UV Set > map1 (polyCopyUV into map1) from a planar second set.",
    [UV + "/UV Sets/Copy UVs to UV Set/map1"], '''c = cmds.polyCube(n="box")[0]
cmds.polyUVSet(c, create=True, uvSet="uvSet1")
cmds.polyUVSet(c, currentUVSet=True, uvSet="uvSet1")
cmds.polyPlanarProjection(c + ".f[*]", md="y")
cmds.polyCopyUV(c + ".f[*]", uvSetNameInput="uvSet1", uvSetName="map1")
cmds.polyUVSet(c, currentUVSet=True, uvSet="map1")
out_sets = cmds.polyUVSet(c, q=True, allUVSets=True)
''' + QUV, dump=["uv_sets"])
add("uve_uvset_current_map1", "UV Editor > UV Sets > map1 (polyUVSet -currentUVSet map1) after making uvSet1 current.",
    [UV + "/UV Sets/map1"], '''c = cmds.polyCube(n="box")[0]
cmds.polyUVSet(c, create=True, uvSet="uvSet1")
cmds.polyUVSet(c, currentUVSet=True, uvSet="uvSet1")
cmds.polyUVSet(c, currentUVSet=True, uvSet="map1")
out_cur = cmds.polyUVSet(c, q=True, currentUVSet=True)
''', dump=["uv_sets"])

# --- Shape Editor --------------------------------------------------------------------------------------------------
BS = '''base = cmds.polyCube(n="base")[0]
tgt = cmds.duplicate(base, n="tgt")[0]
cmds.move(0.5, 0.25, 0, tgt + ".vtx[3]", tgt + ".vtx[5]", r=True)
cmds.move(3, 0, 0, tgt)
'''
add("sh_create_blend_shape", "Shape Editor > Create > Blend Shape Deformer (CreateBlendShape): target then base selected, weight 1.",
    [SH + "/Create/Blend Shape Deformer"], BS + '''cmds.select(tgt, base)
mel.eval("CreateBlendShape")
bs = cmds.ls(type="blendShape")[0]
cmds.setAttr(bs + ".weight[0]", 1)
out_bs = cmds.ls(type="blendShape")
out_alias = cmds.aliasAttr(bs, q=True)
''', mel=True, dump=["blendshape"])
add("sh_add_selection_target", "Shape Editor > Create > Add Selection as Target (AddSelectionAsTargetShape) to an empty blendShape.",
    [SH + "/Create/Add Selection as Target"], BS + '''bs = cmds.blendShape(base, n="bs1")[0]
cmds.select(tgt, base)
mel.eval("AddSelectionAsTargetShape")
cmds.setAttr(bs + ".weight[0]", 0.5)
out_alias = cmds.aliasAttr(bs, q=True)
''', mel=True, dump=["blendshape"])
add("sh_add_target", "Shape Editor > Create > Add Target (AddTargetShape): a new empty target on the selected base.",
    [SH + "/Create/Add Target"], BS + '''bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.select(base)
mel.eval("AddTargetShape")
out_alias = cmds.aliasAttr(bs, q=True)
''', mel=True, dump=["blendshape"])
add("sh_add_inbetween", "Shape Editor > Create > Add Selection as In-Between Target (blendShape -ib) at weight 0.5.",
    [SH + "/Create/Add Selection as In-Between Target"], BS + '''mid = cmds.duplicate(base, n="mid")[0]
cmds.move(0, 0.6, 0, mid + ".vtx[3]", r=True)
bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.blendShape(bs, e=True, inBetween=True, target=(base, 0, mid, 0.5))
cmds.setAttr(bs + ".weight[0]", 0.5)
out_alias = cmds.aliasAttr(bs, q=True)
''', dump=["blendshape"])
add("sh_flip_target", "Shape Editor > Shapes > Flip Target (blendShape -flipTarget, X, object space), weight 1.",
    [SH + "/Shapes/Flip Target"], BS + '''bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.blendShape(bs, e=True, flipTarget=[(0, 0)], symmetryAxis="x", symmetrySpace=1)
cmds.setAttr(bs + ".weight[0]", 1)
''', dump=["blendshape"])
add("sh_mirror_target", "Shape Editor > Shapes > Mirror Target (blendShape -mirrorTarget, +X to -X, object space), weight 1.",
    [SH + "/Shapes/Mirror Target"], BS + '''bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.blendShape(bs, e=True, mirrorTarget=[(0, 0)], mirrorDirection=0, symmetryAxis="x", symmetrySpace=1)
cmds.setAttr(bs + ".weight[0]", 1)
''', dump=["blendshape"])
add("sh_rebuild_target", "Shape Editor > Shapes > Rebuild Target (sculptTarget -regenerate) after deleting the target mesh.",
    [SH + "/Shapes/Rebuild Target"], BS + '''bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.delete(tgt)
out_new = cmds.sculptTarget(bs, e=True, regenerate=True, target=0)
out_exists = cmds.objExists("tgt")
''', dump=["blendshape"])
add("sh_key", "Shape Editor > Shapes > Key: the target weight keyed at frames 1 (0) and 10 (1).",
    [SH + "/Shapes/Key"], BS + '''bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.setKeyframe(bs, attribute="tgt", t=1, v=0)
cmds.setKeyframe(bs, attribute="tgt", t=10, v=1)
out_w5 = cmds.getAttr(bs + ".tgt", time=5)
out_times = cmds.keyframe(bs, attribute="tgt", q=True, timeChange=True)
''', dump=["blendshape"])
add("ky_blend_shape_target_keys", "Key > Set Blend Shape Target Weight Keys (KeyBlendShapeTargetsWeight) with the base selected at frame 5.",
    ["Key/Set Blend Shape Target Weight Keys"], BS + '''bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.setAttr(bs + ".weight[0]", 0.4)
cmds.currentTime(5)
cmds.select(base)
mel.eval("KeyBlendShapeTargetsWeight")
out_times = cmds.keyframe(bs, q=True, timeChange=True)
''', mel=True, dump=["blendshape"])

# --- Hypershade remaining Create items (shadingNode; one scenario per sub-menu) -------------------------------------
def hs_group(slug, sub, pairs, plugin=None, flag="asUtility"):
    body = ""
    if plugin:
        body += 'cmds.loadPlugin("%s", quiet=True)\n' % plugin
    body += 'out_nodes = {}\nfor t in %r:\n    try:\n        n = cmds.shadingNode(t, %s=True)\n        out_nodes[t] = [n, cmds.nodeType(n)]\n    except Exception:\n        out_nodes[t] = "error"\n' % (
        [t for t, _ in pairs], flag)
    add(slug, "Hypershade > Create > %s: %s (shadingNode -%s), node names and types." % (sub.replace("/", " > "), ", ".join(t for t, _ in pairs), flag),
        [HS + "/Create/" + sub + "/" + lab for _, lab in pairs], body)


hs_group("hs_math_comparison", "Math Utilities/Comparison", [("equal", "Equal"), ("greaterThan", "Greater Than"),
         ("lessThan", "Less Than"), ("max", "Max"), ("min", "Min")])
hs_group("hs_math_operation", "Math Utilities/Operation", [("average", "Average"), ("inverseLerp", "Inverse Lerp"),
         ("log", "Log"), ("modulo", "Modulo"), ("power", "Power"), ("subtract", "Subtract")])
hs_group("hs_math_rounding", "Math Utilities/Rounding", [("ceil", "Ceil"), ("clampRange", "Clamp Range"), ("floor", "Floor"),
         ("round", "Round"), ("smoothStep", "Smooth Step"), ("truncate", "Truncate")])
hs_group("hs_math_transformation", "Math Utilities/Transformation", [("crossProduct", "Cross Product"),
         ("distanceBetween", "Distance Between"), ("dotProduct", "Dot Product"), ("length", "Length"),
         ("normalize", "Normalize"), ("rotateVector", "Rotate Vector"), ("vectorProduct", "Vector Product")])
hs_group("hs_math_trig", "Math Utilities/Trigonometry", [("acos", "Acos"), ("asin", "Asin"), ("atan", "Atan"),
         ("atan2", "Atan 2"), ("cos", "Cos"), ("pi", "Pi"), ("sin", "Sin"), ("tan", "Tan")])
hs_group("hs_mathdl_comparison", "Math Linear Utilities/Comparison", [("equalDL", "Equal Double Linear"),
         ("greaterThanDL", "Greater Than Double Linear"), ("lessThanDL", "Less Than Double Linear"),
         ("maxDL", "Max Double Linear"), ("minDL", "Min Double Linear")])
hs_group("hs_mathdl_operation", "Math Linear Utilities/Operation", [("absoluteDL", "Absolute Double Linear"),
         ("addDL", "Add Double Linear"), ("averageDL", "Average Double Linear"), ("divideDL", "Divide Double Linear"),
         ("inverseLerpDL", "Inverse Lerp Double Linear"), ("lerpDL", "Lerp Double Linear"), ("logDL", "Log Double Linear"),
         ("moduloDL", "Modulo Double Linear"), ("multDL", "Mult Double Linear"), ("multiplyDL", "Multiply Double Linear"),
         ("powerDL", "Power Double Linear"), ("subtractDL", "Subtract Double Linear"), ("sumDL", "Sum Double Linear")])
hs_group("hs_mathdl_rounding", "Math Linear Utilities/Rounding", [("ceilDL", "Ceil Double Linear"),
         ("clampRangeDL", "Clamp Range Double Linear"), ("floorDL", "Floor Double Linear"), ("roundDL", "Round Double Linear"),
         ("smoothStepDL", "Smooth Step Double Linear"), ("truncateDL", "Truncate Double Linear")])
hs_group("hs_mathdl_transformation", "Math Linear Utilities/Transformation", [("crossProductDL", "Cross Product Double Linear"),
         ("dotProductDL", "Dot Product Double Linear"), ("lengthDL", "Length Double Linear"),
         ("normalizeDL", "Normalize Double Linear"), ("rotateVectorDL", "Rotate Vector Double Linear")])
hs_group("hs_mathdl_trig", "Math Linear Utilities/Trigonometry", [("acosDL", "Acos Double Linear"), ("asinDL", "Asin Double Linear"),
         ("atan2DL", "Atan 2 Double Linear"), ("atanDL", "Atan Double Linear"), ("cosDL", "Cos Double Linear"),
         ("sinDL", "Sin Double Linear"), ("tanDL", "Tan Double Linear")])
hs_group("hs_scalar_utilities", "Scalar Utilities", [("floatComposite", "Float Composite"), ("floatConstant", "Float Constant"),
         ("floatCorrect", "Float Correct"), ("floatMath", "Float Math"), ("unitConversion", "Unit Conversion")], plugin="lookdevKit")
hs_group("hs_color_utilities", "Color Utilities", [("channels", "Channels"), ("colorComposite", "Color Composite"),
         ("colorConstant", "Color Constant"), ("colorCorrect", "Color Correct"), ("colorMath", "Color Math")], plugin="lookdevKit")
hs_group("hs_env_textures", "Environment Textures", [("envCube", "Env Cube"), ("envSphere", "Env Sphere")], flag="asTexture")
hs_group("hs_simplex_noise", "2D Textures", [("simplexNoise", "Simplex Noise")], plugin="lookdevKit", flag="asTexture")
hs_group("hs_uv_chooser", "General Utilities", [("uvChooser", "Uv Chooser")])
hs_group("hs_env_fog", "Volumetric Materials", [("envFog", "Env Fog")], flag="asShader")
hs_group("hs_particle_sampler", "Particle Utilities", [("particleSamplerInfo", "Particle Sampler")])
add("hs_select_materials_from_objects", "Hypershade > Edit > Select Materials from Objects (hyperShade -smn) with two cubes of different blinns selected.",
    [HS + "/Edit/Select Materials from Objects"], '''out_mats = []
for i in range(3):
    b = cmds.polyCube(n="box%d" % i)[0]
    cmds.move(i * 2, 0, 0, b)
for i, name in ((0, "red"), (1, "blue")):
    m = cmds.shadingNode("blinn", asShader=True, n=name)
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n=name + "SG")
    cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
    cmds.sets("box%d" % i, e=True, forceElement=sg)
cmds.select("box0", "box1")
cmds.hyperShade(smn=True)
out_sel = sorted(cmds.ls(sl=True))
''')
add("hs_create_camera", "Hypershade > Create > Camera (Create > Cameras > Camera): a default camera.",
    [HS + "/Create/Camera"], '''out_cam = cmds.camera()
out_fl = cmds.getAttr(out_cam[1] + ".focalLength")
''')

# --- Trax Editor ---------------------------------------------------------------------------------------------------
TRAX = '''c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
ch = cmds.character(c + ".translateX", n="char1")
'''
add("tx_create_character", "Trax Editor > Create > Character Set (character) on a cube's translateX.",
    [TX + "/Create/Character Set"], '''c = cmds.polyCube(n="box")[0]
ch = cmds.character(c + ".translateX", c + ".translateY", n="char1")
out_ch = ch
out_members = sorted(cmds.character(ch, q=True))
''')
add("tx_create_clip", "Trax Editor > Create > Animation Clip (clip -sc 0, frames 1-24) from a keyed character.",
    [TX + "/Create/Animation Clip"], TRAX + '''out_clip = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
out_all = cmds.clip(q=True, allClips=True)
out_x12 = cmds.getAttr(c + ".translateX", time=12)
''')
add("tx_split_clip", "Trax Editor > Edit > Split (clip -split 12) on a scheduled clip.",
    [TX + "/Edit/Split"], TRAX + '''clip = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
cmds.clip(clip[0] if isinstance(clip, list) else clip, e=True, split=12)
out_all = sorted(cmds.clip(q=True, allClips=True) or [])
''')
add("ed_delete_all_clips", "Edit > Delete All by Type > Clips (DeleteAllClips) after making a clip.",
    ["Edit/Delete All by Type/Clips"], TRAX + '''cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
mel.eval("DeleteAllClips")
out_all = cmds.clip(q=True, allClips=True)
''', mel=True)

# --- main menus: Edit / Create / Select / Modify / Mesh / Edit Mesh / Mesh Tools / Mesh Display / Deform / Skin / Key --
add("ed_copy_paste", "Edit > Copy / Paste (CopySelected / PasteSelected): a moved cube copied and pasted.",
    ["Edit/Copy", "Edit/Paste"], '''c = cmds.polyCube(n="box")[0]
cmds.move(2, 1, 0, c)
cmds.select(c)
mel.eval("CopySelected")
mel.eval("PasteSelected")
out_sel = cmds.ls(sl=True)
out_all = sorted(cmds.ls(type="transform"))
''', mel=True)
add("ed_cut_paste", "Edit > Cut / Paste (CutSelected / PasteSelected): a cube cut, then pasted.",
    ["Edit/Cut", "Edit/Paste"], '''c = cmds.polyCube(n="box")[0]
cmds.move(2, 1, 0, c)
cmds.select(c)
mel.eval("CutSelected")
out_after_cut = cmds.objExists("box")
mel.eval("PasteSelected")
out_sel = cmds.ls(sl=True)
''', mel=True)
add("ed_lod_generate", "Edit > LOD > Generate LOD Meshes (LODGenerateMeshes, default options) on a sphere.",
    ["Edit/LOD (Level of Detail)/Generate LOD Meshes"], '''s = cmds.polySphere(n="ball")[0]
cmds.select(s)
mel.eval("LODGenerateMeshes")
out_tr = sorted(cmds.ls(type="transform"))
out_lod = cmds.ls(type="lodGroup")
''', mel=True, skip=["points", "uvs"])
add("cr_sweep_mesh", "Create > Sweep Mesh (CreateSweepMesh, default options) on a NURBS circle.",
    ["Create/Sweep Mesh"], '''cmds.loadPlugin("sweep", quiet=True)   # loaded in a default Maya GUI session
crv = cmds.circle(n="path", nr=(0, 1, 0), r=3)[0]
cmds.select(crv)
mel.eval("CreateSweepMesh")
out_meshes = cmds.ls(type="mesh")
''', mel=True)
add("se_all_image_planes", "Select > All by Type > Image Planes (SelectAllImagePlanes) with a free image plane.",
    ["Select/All by Type/Image Planes"], '''ip = cmds.imagePlane()
cmds.polyCube(n="box")
mel.eval("SelectAllImagePlanes")
out_sel = cmds.ls(sl=True)
''', mel=True)
add("se_to_shell_border", "Select > Convert Selection > To Shell Border (ConvertSelectionToShellBorder) from one face of a plane.",
    ["Select/Convert Selection/To Shell Border"], '''c = cmds.polyPlane(n="box", sx=3, sy=3)[0]
cmds.select(c + ".f[4]")
mel.eval("ConvertSelectionToShellBorder")
out_sel = cmds.ls(sl=True, flatten=True)
''', mel=True)
IKCHAIN = '''cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 4, 1), n="j2")
j3 = cmds.joint(p=(0, 8, 0), n="j3")
h = cmds.ikHandle(sj=j1, ee=j3, n="ik1")[0]
'''
add("mo_evaluate_ik_solvers", "Modify > Evaluate Nodes > IK Solvers off (DisableIKSolvers): the handle moved leaves the chain; restored after.",
    ["Modify/Evaluate Nodes/IK Solvers"], IKCHAIN + '''mel.eval("DisableIKSolvers")
cmds.move(2, 6, 1, h)
out_rot = [round(v, 4) for v in cmds.getAttr(j1 + ".rotate")[0]]
mel.eval("EnableIKSolvers")   # Maya keeps the state in the session: restore it
''', mel=True)
add("mo_evaluate_constraints", "Modify > Evaluate Nodes > Constraints off (DisableConstraints): a point-constrained cube stays; restored after.",
    ["Modify/Evaluate Nodes/Constraints"], '''a = cmds.polyCube(n="driver")[0]
b = cmds.polyCube(n="follower")[0]
cmds.pointConstraint(a, b)
mel.eval("DisableConstraints")
cmds.move(3, 2, 1, a)
out_t = cmds.xform(b, q=True, ws=True, t=True)
mel.eval("EnableConstraints")   # Maya keeps the state in the session: restore it
''', mel=True)
add("mo_evaluate_ignore_all", "Modify > Evaluate Nodes > Ignore All then Evaluate All (DisableAll / EnableAll) with a constrained cube.",
    ["Modify/Evaluate Nodes/Ignore All", "Modify/Evaluate Nodes/Evaluate All"], '''a = cmds.polyCube(n="driver")[0]
b = cmds.polyCube(n="follower")[0]
cmds.pointConstraint(a, b)
mel.eval("DisableAll")
cmds.move(3, 2, 1, a)
out_off = cmds.xform(b, q=True, ws=True, t=True)
mel.eval("EnableAll")
out_on = cmds.xform(b, q=True, ws=True, t=True)
''', mel=True)
add("me_clear_clipboard", "Mesh > Clipboard Actions > Clear Clipboard (PolygonClearClipboard) between Copy and Paste Attributes.",
    ["Mesh/Clipboard Actions/Clear Clipboard"], '''a = cmds.polyCube(n="src")[0]
b = cmds.polyCube(n="dst")[0]
cmds.polyEditUV(a + ".map[*]", u=0.2)
cmds.select(a)
mel.eval("PolygonCopy")
mel.eval("PolygonClearClipboard")
cmds.select(b)
try:
    mel.eval("PolygonPaste")
    out_paste = "ok"
except Exception:
    out_paste = "error"
''', mel=True)
add("em_smart_bevel", "Edit Mesh > Smart Bevel (PolySmartBevel, default options) on one cube edge.",
    ["Edit Mesh/Smart Bevel"], '''c = cmds.polyCube(n="box")[0]
cmds.select(c + ".e[0]")
mel.eval("PolySmartBevel")
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', mel=True)
add("em_smart_extrude", "Edit Mesh > Smart Extrude (SmartExtrude) on the top face.",
    ["Edit Mesh/Smart Extrude"], '''c = cmds.polyCube(n="box")[0]
cmds.select(c + ".f[1]")
mel.eval("SmartExtrude")
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', mel=True)
add("mt_offset_edge_loop", "Mesh Tools > Offset Edge Loop (OffsetEdgeLoopTool = polyDuplicateEdge, defaults) on a cylinder ring.",
    ["Mesh Tools/Offset Edge Loop"], '''c = cmds.polyCylinder(n="tube", sx=8, sy=2)[0]
cmds.select(c + ".e[8:15]")
mel.eval("OffsetEdgeLoopTool")
out_counts = cmds.polyEvaluate(c, v=True, e=True, f=True)
''', mel=True)
add("md_key_vertex_color", "Mesh Display > Set Keyframe for Vertex Color (SetKeyframeForVertexColor) on a coloured vertex.",
    ["Mesh Display/Set Keyframe for Vertex Color"], '''c = cmds.polyCube(n="box")[0]
cmds.polyColorPerVertex(c + ".vtx[0]", rgb=(1, 0, 0), colorDisplayOption=True)
cmds.currentTime(5)
cmds.select(c + ".vtx[0]")
mel.eval("SetKeyframeForVertexColor")
out_curves = sorted(cmds.ls(type="animCurve"))
''', mel=True)
add("df_solidify", "Deform > Solidify (Solidify, default options) on a plane.",
    ["Deform/Solidify"], '''c = cmds.polyPlane(n="sheet", sx=2, sy=2)[0]
cmds.select(c)
mel.eval("Solidify")
out_def = cmds.ls(type="solidify")
''', mel=True)
add("df_texture", "Deform > Texture (CreateTextureDeformer, default options) on a plane: a texture deformer with no texture.",
    ["Deform/Texture"], '''c = cmds.polyPlane(n="sheet", sx=2, sy=2)[0]
cmds.select(c)
mel.eval("CreateTextureDeformer")
out_def = cmds.ls(type="textureDeformer")
''', mel=True)
add("df_prune_cluster", "Deform > Prune Membership > Cluster (cluster -e -pr): zero-weight points dropped, handle then moved.",
    ["Deform/Prune Membership/Cluster"], '''c = cmds.polyCube(n="box")[0]
cl, hd = cmds.cluster(c)
cmds.percent(cl, c + ".vtx[0:3]", v=0.0)
cmds.cluster(cl, e=True, pr=True)
cmds.move(0, 1, 0, hd, r=True)
out_n = cmds.polyEvaluate(c, v=True)
''')
add("df_prune_lattice", "Deform > Prune Membership > Lattice (lattice -e -pr) on a cube's lattice, then a lattice point moved.",
    ["Deform/Prune Membership/Lattice"], '''c = cmds.polyCube(n="box")[0]
ffd, lat, base = cmds.lattice(c, divisions=(2, 2, 2))
cmds.lattice(ffd, e=True, pr=True)
cmds.move(0, 0.5, 0, lat + ".pt[1][1][1]", r=True)
out_n = cmds.polyEvaluate(c, v=True)
''')
SKIN = '''cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 4, 0), n="j2")
m = cmds.polyCylinder(n="tube", sx=6, sy=4, h=8)[0]
cmds.move(0, 4, 0, m)
sc = cmds.skinCluster(j1, j2, m, tsb=True)[0]
'''
add("sn_copy_paste_vertex_weights", "Skin > Copy / Paste Vertex Weights (CopyVertexWeights / PasteVertexWeights) from a top vertex to a bottom one.",
    ["Skin/Copy Vertex Weights", "Skin/Paste Vertex Weights"], SKIN + '''cmds.select(m + ".vtx[24]")
mel.eval("CopyVertexWeights")
cmds.select(m + ".vtx[0]")
mel.eval("PasteVertexWeights")
out_w = cmds.skinPercent(sc, m + ".vtx[0]", q=True, value=True)
''', mel=True, dump=["skin"])
add("sn_hammer_weights", "Skin > Hammer Skin Weights (WeightHammer) on one middle vertex with odd weights.",
    ["Skin/Hammer Skin Weights"], SKIN + '''cmds.skinPercent(sc, m + ".vtx[13]", transformValue=[(j1, 0.95), (j2, 0.05)])
cmds.select(m + ".vtx[13]")
mel.eval("WeightHammer")
out_w = [round(v, 4) for v in cmds.skinPercent(sc, m + ".vtx[13]", q=True, value=True)]
''', mel=True, dump=["skin"], tol={"out": 1e-2})
add("sn_substitute_geometry", "Skin > Substitute Geometry (SubstituteGeometry, default options): a taller cylinder replaces the skinned one.",
    ["Skin/Substitute Geometry"], SKIN + '''n = cmds.polyCylinder(n="tube2", sx=6, sy=4, h=8)[0]
cmds.move(0, 4, 0, n)
cmds.select(n, m)
mel.eval("SubstituteGeometry")
out_sc = cmds.ls(type="skinCluster")
''', mel=True, dump=["skin"])
SDK = '''drv = cmds.polyCube(n="drv")[0]
dvn = cmds.polyCube(n="dvn")[0]
for x, y in ((0, 0), (5, 2), (10, 6)):
    cmds.setDrivenKeyframe(dvn + ".translateY", currentDriver=drv + ".translateX", driverValue=x, value=y)
cmds.setAttr(drv + ".translateX", 2)
cmds.select(dvn)
'''
add("ky_next_driven_key", "Key > Set Driven Key > Go to Next (GoToNextDrivenKey) from driver value 2.",
    ["Key/Set Driven Key/Go to Next"], SDK + '''mel.eval("GoToNextDrivenKey")
out_x = cmds.getAttr(drv + ".translateX")
out_y = cmds.getAttr(dvn + ".translateY")
''', mel=True)
add("ky_previous_driven_key", "Key > Set Driven Key > Go to Previous (GoToPreviousDrivenKey) from driver value 7.",
    ["Key/Set Driven Key/Go to Previous"], SDK.replace('translateX", 2)', 'translateX", 7)') + '''mel.eval("GoToPreviousDrivenKey")
out_x = cmds.getAttr(drv + ".translateX")
out_y = cmds.getAttr(dvn + ".translateY")
''', mel=True)
add("ky_move_ik_to_fk", "Key > IK/FK Keys > Move IK to FK (MoveIKtoFK): the handle snapped to the FK chain end.",
    ["Key/IK/FK Keys/Move IK to FK"], IKCHAIN + '''cmds.setAttr(h + ".ikBlend", 0)
cmds.setAttr(j1 + ".rotateZ", 20)
cmds.select(h)
mel.eval("MoveIKtoFK")
out_h = [round(v, 4) for v in cmds.xform(h, q=True, ws=True, t=True)]
''', mel=True)
add("ky_connect_ikfk", "Key > IK/FK Keys > Connect to IK/FK (ConnectNodeToIKFK): a locator connected to the handle's IK/FK switch.",
    ["Key/IK/FK Keys/Connect to IK/FK"], IKCHAIN + '''loc = cmds.spaceLocator(n="ctl")[0]
cmds.select(loc, h)
mel.eval("ConnectNodeToIKFK")
out_conn = cmds.listConnections(h + ".ikBlend", plugs=True)
''', mel=True)
add("ky_merge_character_sets", "Key > Merge Character Sets (MergeCharacterSet): two character sets selected.",
    ["Key/Merge Character Sets"], '''c = cmds.polyCube(n="box")[0]
a = cmds.character(c + ".translateX", n="charA")
b = cmds.character(c + ".translateY", n="charB")
cmds.select(a, b)
mel.eval("MergeCharacterSet")
out_chars = sorted(cmds.ls(type="character"))
out_members = sorted(cmds.character(out_chars[0], q=True) or [])
''', mel=True)

# --- main-menu option variants -----------------------------------------------------------------------------------
add("ov_bevel_absolute_offset", "Edit Mesh > Bevel, Width Type Distance (polyBevel3 -offsetAsFraction 0 -offset 0.25, 2 segments) on one cube edge.",
    ["Edit Mesh/Bevel"], '''c = cmds.polyCube(n="box")[0]
cmds.polyBevel3(c + ".e[0]", offsetAsFraction=False, offset=0.25, segments=2)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', skip=["uvs"])
add("ov_bevel_depth_inward", "Edit Mesh > Bevel, Depth -1 (polyBevel3 -depth -1 -segments 2 -fraction 0.4) on one cube edge.",
    ["Edit Mesh/Bevel"], '''c = cmds.polyCube(n="box")[0]
cmds.polyBevel3(c + ".e[0]", depth=-1, segments=2, fraction=0.4)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', skip=["uvs"])
add("ov_bevel_whole_object", "Edit Mesh > Bevel on the whole object (polyBevel3 -fraction 0.2 -segments 2) on a cube.",
    ["Edit Mesh/Bevel"], '''c = cmds.polyCube(n="box")[0]
cmds.polyBevel3(c, fraction=0.2, segments=2)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', skip=["uvs"])
add("ov_extrude_thickness", "Edit Mesh > Extrude, Thickness 0.4 (polyExtrudeFacet -thickness 0.4) on the top face.",
    ["Edit Mesh/Extrude"], '''c = cmds.polyCube(n="box")[0]
cmds.polyExtrudeFacet(c + ".f[1]", thickness=0.4)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', skip=["uvs"])
add("ov_extrude_offset", "Edit Mesh > Extrude, Offset 0.15 (polyExtrudeFacet -offset 0.15) on the top face (inset).",
    ["Edit Mesh/Extrude"], '''c = cmds.polyCube(n="box")[0]
cmds.polyExtrudeFacet(c + ".f[1]", offset=0.15)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', skip=["uvs"])
add("ov_extrude_local_scale", "Edit Mesh > Extrude, Local Scale 0.5 and Translate Z 0.5 (polyExtrudeFacet) on two top faces kept together.",
    ["Edit Mesh/Extrude"], '''c = cmds.polyCube(n="box", sx=2)[0]
cmds.polyExtrudeFacet(c + ".f[2:3]", localScale=(0.5, 0.5, 1), localTranslateZ=0.5)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', skip=["uvs"])
BRIDGE = '''m = cmds.polyCylinder(sx=8, sy=3, h=6, n="cyl")[0]
cmds.delete(m + ".f[8:15]")
'''
add("ov_bridge_div0", "Edit Mesh > Bridge, Divisions 0 (polyBridgeEdge -divisions 0) across an 8-sided cylinder's gap.",
    ["Edit Mesh/Bridge"], BRIDGE + 'cmds.polyBridgeEdge(m + ".e[8:15]", m + ".e[16:23]", divisions=0)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n', skip=["uvs"])
add("ov_bridge_div2_twist", "Edit Mesh > Bridge, Divisions 2 and Twist 45 (polyBridgeEdge) across an 8-sided cylinder's gap.",
    ["Edit Mesh/Bridge"], BRIDGE + 'cmds.polyBridgeEdge(m + ".e[8:15]", m + ".e[16:23]", divisions=2, twist=45)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n', skip=["uvs"])
add("ov_bridge_offset1", "Edit Mesh > Bridge, Bridge Offset 1 (polyBridgeEdge -bridgeOffset 1 -divisions 1) across an 8-sided cylinder's gap.",
    ["Edit Mesh/Bridge"], BRIDGE + 'cmds.polyBridgeEdge(m + ".e[8:15]", m + ".e[16:23]", divisions=1, bridgeOffset=1)\nout_counts = cmds.polyEvaluate(m, v=True, f=True)\n', skip=["uvs"])
add("ov_smooth_dv3", "Mesh > Smooth, Divisions 3 (polySmooth -dv 3) on a cube.",
    ["Mesh/Smooth"], '''c = cmds.polyCube(n="box")[0]
cmds.polySmooth(c, dv=3)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', skip=["uvs"])
add("ov_smooth_keep_hard", "Mesh > Smooth, Keep Hard Edges (polySmooth -keepHardEdge 1) on a cube with one hard edge.",
    ["Mesh/Smooth"], '''c = cmds.polyCube(n="box")[0]
cmds.polySoftEdge(c, angle=180)
cmds.polySoftEdge(c + ".e[0]", angle=0)
cmds.polySmooth(c, dv=1, keepHardEdge=True)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', skip=["uvs"])
add("ov_smooth_no_uvs", "Mesh > Smooth, Smooth UVs off (polySmooth -smoothUVs 0) on a cube.",
    ["Mesh/Smooth"], '''c = cmds.polyCube(n="box")[0]
cmds.polySmooth(c, dv=1, smoothUVs=False)
out_counts = cmds.polyEvaluate(c, v=True, f=True, uvcoord=True)
''')
add("ov_dupspecial_input_graph", "Edit > Duplicate Special, Duplicate Input Graph (duplicate -rr -un) on a cube with history.",
    ["Edit/Duplicate Special"], '''c = cmds.polyCube(n="box")[0]
cmds.setAttr("polyCube1.width", 2)
d = cmds.duplicate(c, rr=True, un=True)
out_d = d
out_hist = sorted(cmds.ls(type="polyCube"))
cmds.setAttr("polyCube2.height", 3)
''')
add("ov_dupspecial_input_conn", "Edit > Duplicate Special, Duplicate Input Connections (duplicate -rr -ic) on a keyed cube.",
    ["Edit/Duplicate Special"], '''c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (10, 5)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
d = cmds.duplicate(c, rr=True, ic=True)
out_d = d
out_conn = cmds.listConnections(d[0] + ".translateX")
out_x5 = cmds.getAttr(d[0] + ".translateX", time=5)
''')
add("ov_dupspecial_parent_only", "Edit > Duplicate Special, Parent Only (duplicate -po) on a group with two cubes.",
    ["Edit/Duplicate Special"], '''a = cmds.polyCube(n="a")[0]
b = cmds.polyCube(n="b")[0]
g = cmds.group(a, b, n="grp")
cmds.move(1, 2, 3, g)
d = cmds.duplicate(g, po=True)
out_d = d
out_kids = cmds.listRelatives(d[0], children=True)
''')
add("ov_freeze_scale_only", "Modify > Freeze Transformations, Scale only (makeIdentity -apply 1 -s 1) on a moved, rotated, scaled cube.",
    ["Modify/Freeze Transformations"], '''c = cmds.polyCube(n="box")[0]
cmds.xform(c, t=(1, 2, 3), ro=(10, 20, 30), s=(2, 1, 3))
cmds.makeIdentity(c, apply=True, t=False, r=False, s=True)
out_s = cmds.getAttr(c + ".scale")[0]
out_r = cmds.getAttr(c + ".rotate")[0]
''')
add("ov_freeze_child_of_moved", "Modify > Freeze Transformations, all (makeIdentity -apply 1 -t 1 -r 1 -s 1) on a child of a moved group.",
    ["Modify/Freeze Transformations"], '''c = cmds.polyCube(n="box")[0]
g = cmds.group(c, n="grp")
cmds.move(0, 3, 0, g)
cmds.xform(c, t=(1, 0, 0), ro=(0, 45, 0), s=(1, 2, 1))
cmds.makeIdentity(c, apply=True, t=True, r=True, s=True)
out_t = cmds.getAttr(c + ".translate")[0]
out_rp = cmds.xform(c, q=True, ws=True, rp=True)
''')
add("ov_freeze_joint_rotate", "Modify > Freeze Transformations, Rotate (makeIdentity -apply 1 -r 1) on a rotated joint (into joint orient).",
    ["Modify/Freeze Transformations"], '''cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 3, 0), n="j2")
cmds.setAttr(j1 + ".rotateZ", 30)
cmds.makeIdentity(j1, apply=True, r=True)
out_r = cmds.getAttr(j1 + ".rotate")[0]
out_jo = cmds.getAttr(j1 + ".jointOrient")[0]
''')
add("ov_group_world", "Edit > Group, Group Under World (group -world) on a child of a moved group.",
    ["Edit/Group"], '''c = cmds.polyCube(n="box")[0]
p = cmds.group(c, n="outer")
cmds.move(2, 0, 0, p)
g = cmds.group(c, world=True, n="inner")
out_parent = cmds.listRelatives(g, parent=True)
out_ws = cmds.xform(c, q=True, ws=True, t=True)
''')
add("ov_group_under_parent", "Edit > Group, Group Under Parent (group -p) under a rotated null.",
    ["Edit/Group"], '''c = cmds.polyCube(n="box")[0]
cmds.move(1, 1, 0, c)
p = cmds.group(empty=True, n="null1")
cmds.rotate(0, 90, 0, p)
g = cmds.group(c, parent=p, n="inner")
out_parent = cmds.listRelatives(g, parent=True)
out_ws = cmds.xform(c, q=True, ws=True, t=True)
''')
add("ov_parent_multi", "Edit > Parent of three cubes under a scaled one (parent a b c p).",
    ["Edit/Parent"], '''cs = [cmds.polyCube(n="c%d" % i)[0] for i in range(3)]
for i, c in enumerate(cs):
    cmds.move(i * 2, 0, 0, c)
p = cmds.polyCube(n="p")[0]
cmds.xform(p, t=(0, 3, 0), s=(2, 2, 2))
cmds.parent(cs, p)
out_kids = cmds.listRelatives(p, children=True, type="transform")
out_t = [cmds.getAttr(c + ".translate")[0] for c in cs]
''')
add("ov_parent_world_relative", "Edit > Unparent, Preserve Position off (parent -world -relative) of a child of a moved group.",
    ["Edit/Unparent"], '''c = cmds.polyCube(n="box")[0]
g = cmds.group(c, n="grp")
cmds.move(2, 3, 0, g)
cmds.parent(c, world=True, relative=True)
out_ws = cmds.xform(c, q=True, ws=True, t=True)
''')
add("ov_combine_uvsets_none", "Mesh > Combine, Merge UV Sets: Do not merge (polyUnite -mergeUVSets 0) of two cubes.",
    ["Mesh/Combine"], '''a = cmds.polyCube(n="a")[0]
b = cmds.polyCube(n="b")[0]
cmds.move(2, 0, 0, b)
out_u = cmds.polyUnite(a, b, mergeUVSets=0, n="comb")
out_sets = cmds.polyUVSet(out_u[0], q=True, allUVSets=True)
''', dump=["uv_sets"])
add("ov_combine_center_pivot", "Mesh > Combine, Pivot Location Center (polyUnite -centerPivot) of two moved cubes.",
    ["Mesh/Combine"], '''a = cmds.polyCube(n="a")[0]
b = cmds.polyCube(n="b")[0]
cmds.move(4, 0, 0, b)
out_u = cmds.polyUnite(a, b, centerPivot=True, n="comb")
out_rp = cmds.xform(out_u[0], q=True, ws=True, rp=True)
''')
add("ov_combine_object_pivot", "Mesh > Combine, Pivot Location Last Object (polyUnite -objectPivot) of two moved cubes.",
    ["Mesh/Combine"], '''a = cmds.polyCube(n="a")[0]
b = cmds.polyCube(n="b")[0]
cmds.move(4, 0, 0, b)
cmds.move(1, 1, 0, a)
out_u = cmds.polyUnite(a, b, objectPivot=True, n="comb")
out_rp = cmds.xform(out_u[0], q=True, ws=True, rp=True)
''')
add("ov_separate_no_history", "Mesh > Separate without history (polySeparate -ch 0) of three combined cubes.",
    ["Mesh/Separate"], '''cs = [cmds.polyCube(n="c%d" % i)[0] for i in range(3)]
for i, c in enumerate(cs):
    cmds.move(i * 2, 0, 0, c)
u = cmds.polyUnite(cs, n="comb", ch=False)[0]
out_parts = cmds.polySeparate(u, ch=False)
''')
add("ov_separate_three", "Mesh > Separate (polySeparate) of three combined spheres with history: part names and hierarchy.",
    ["Mesh/Separate"], '''cs = [cmds.polySphere(n="s%d" % i, sx=6, sy=4)[0] for i in range(3)]
for i, c in enumerate(cs):
    cmds.move(i * 3, 0, 0, c)
u = cmds.polyUnite(cs, n="comb")[0]
out_parts = cmds.polySeparate(u)
out_parent = cmds.listRelatives(out_parts[0], parent=True)
''')
add("ov_mirror_negative_x", "Mesh > Mirror, Direction negative (polyMirrorFace -axis 0 -axisDirection 0) on a moved cube.",
    ["Mesh/Mirror"], '''c = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, c)
cmds.polyMirrorFace(c, axis=0, axisDirection=0, mirrorAxis=1, mergeMode=1)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', skip=["uvs"])
add("ov_mirror_bridge", "Mesh > Mirror, Border Bridge (polyMirrorFace -mergeMode 2) on a moved half cube.",
    ["Mesh/Mirror"], '''c = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, c)
cmds.polyMirrorFace(c, axis=0, axisDirection=1, mirrorAxis=1, mergeMode=2)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', skip=["uvs"])
add("ov_mirror_world_offset", "Mesh > Mirror, World axis at X = 2 (polyMirrorFace -mirrorAxis 2 -mirrorPosition 2) of a cube.",
    ["Mesh/Mirror"], '''c = cmds.polyCube(n="box")[0]
cmds.polyMirrorFace(c, axis=0, axisDirection=1, mirrorAxis=2, mirrorPosition=2, mergeMode=0)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
''', skip=["uvs"])


# headless mayapy can't record these (getComponentMask fails in batch mode; clip -split needs the Trax selection)
DROP = {"uve_stack_shells", "uve_orient_shells", "uve_snap_stack", "uve_select_overlapping", "uve_select_nonoverlapping",
        "tx_split_clip",
        # cutCopyPaste does nothing in mayapy (nothing cut or pasted); LOD generation needs an active view
        "ed_copy_paste", "ed_cut_paste", "ed_lod_generate"}


def main():
    start = 1400
    only = sys.argv[1:]
    for i, (slug, desc, menu, body, mel, extra) in enumerate(SPECS):
        n = start + i
        if slug in DROP:
            continue
        name = "%d_%s.py" % (n, slug)
        parity = {"tol": extra.get("tol", {}), "skip": extra.get("skip", ["uvs"] if "uv" not in slug else []), "menu": menu}
        if "dump" in extra:
            parity["dump"] = extra["dump"]
        head = '"""%s"""\nPARITY = %r\n\nimport maya.cmds as cmds\n' % (desc, parity)
        if mel:
            head += "import maya.mel as mel\n"
        with open(os.path.join(OUT, name), "w") as f:
            f.write(head + "\n" + body)
    print(len(SPECS), "scenarios", start, "-", start + len(SPECS) - 1)


if __name__ == "__main__":
    main()
