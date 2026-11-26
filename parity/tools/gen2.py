import os
D = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
UVNOTE = '  # UVs: see 01_poly_cube (cmds.polyCube UV layout)'
S = {}

def sc(name, desc, parity, body):
    S[name] = '"""%s"""\nPARITY = %s\n\nimport maya.cmds as cmds\n\n%s\n' % (desc, parity, body.strip())

CUBE = '{"issues": [], "tol": {}, "skip": ["uvs"]}' + UVNOTE

# ---------------- transforms / modify ----------------
sc("78_freeze_translate_only", "Freeze Transformations translate only (makeIdentity -a 1 -t 1) on a moved, rotated, scaled cube.",
   CUBE,
   '''cube = cmds.polyCube()[0]
cmds.move(1, 2, 3, cube)
cmds.rotate(0, 30, 0, cube)
cmds.scale(1, 2, 1, cube)
cmds.makeIdentity(cube, apply=True, t=1, r=0, s=0, n=0)
out_t = cmds.getAttr(cube + ".translate")[0]
out_r = cmds.getAttr(cube + ".rotate")[0]
out_rp = cmds.xform(cube, q=True, ws=True, rp=True)''')
sc("79_freeze_rotate_only", "Freeze Transformations rotate only (makeIdentity -a 1 -r 1) on a moved, rotated, scaled cube.",
   CUBE,
   '''cube = cmds.polyCube()[0]
cmds.move(1, 2, 3, cube)
cmds.rotate(10, 30, 0, cube)
cmds.scale(1, 2, 1, cube)
cmds.makeIdentity(cube, apply=True, t=0, r=1, s=0, n=0)
out_t = cmds.getAttr(cube + ".translate")[0]
out_r = cmds.getAttr(cube + ".rotate")[0]
out_s = cmds.getAttr(cube + ".scale")[0]''')
sc("80_xform_pivot", "xform -piv (1 0 0) on a cube, then rotate 90 Y around it: translate, pivots, world points.",
   CUBE,
   '''cube = cmds.polyCube()[0]
cmds.xform(cube, piv=(1, 0, 0))
cmds.rotate(0, 90, 0, cube)
out_t = cmds.getAttr(cube + ".translate")[0]
out_rp_ws = cmds.xform(cube, q=True, ws=True, rp=True)
out_sp_ws = cmds.xform(cube, q=True, ws=True, sp=True)
out_piv_os = cmds.xform(cube, q=True, os=True, piv=True)''')
sc("81_move_relative_os_ws", "move -r -os and move -r -ws on a rotated cube: translate after each.",
   CUBE,
   '''cube = cmds.polyCube()[0]
cmds.rotate(0, 45, 0, cube)
cmds.move(1, 0, 0, cube, r=True, os=True)
out_t_os = cmds.getAttr(cube + ".translate")[0]
cmds.move(1, 0, 0, cube, r=True, ws=True)
out_t_ws = cmds.getAttr(cube + ".translate")[0]
cmds.move(0, 0, 2, cube, r=True, objectSpace=True, worldSpaceDistance=True)
out_t_wsd = cmds.getAttr(cube + ".translate")[0]''')
sc("82_rotate_relative_pivot", "rotate -r 0 90 0 -p 1 0 0 on a cube at the origin, then rotate -r -os on a child.",
   CUBE,
   '''cube = cmds.polyCube()[0]
cmds.rotate(0, 90, 0, cube, r=True, p=(1, 0, 0))
out_t = cmds.getAttr(cube + ".translate")[0]
out_r = cmds.getAttr(cube + ".rotate")[0]
ball = cmds.polyCube(n="child")[0]
cmds.parent(ball, cube)
cmds.rotate(0, 0, 30, ball, r=True, os=True)
out_child_r = cmds.getAttr(ball + ".rotate")[0]
out_child_ro_ws = cmds.xform(ball, q=True, ws=True, ro=True)''')
sc("83_scale_pivot", "scale -r 2 2 2 -p 1 0 0 on a cube, then scale -a 1 3 1.",
   CUBE,
   '''cube = cmds.polyCube()[0]
cmds.scale(2, 2, 2, cube, r=True, p=(1, 0, 0))
out_t = cmds.getAttr(cube + ".translate")[0]
out_s = cmds.getAttr(cube + ".scale")[0]
cmds.scale(1, 3, 1, cube, a=True)
out_s2 = cmds.getAttr(cube + ".scale")[0]
out_bbox = cmds.exactWorldBoundingBox(cube)''')
sc("84_align_objects", "Modify > Snap Align Objects > Align Objects (align -x min -atl): left sides of two cubes to the last one.",
   CUBE,
   '''a = cmds.polyCube()[0]
b = cmds.polyCube(w=2)[0]
cmds.move(3, 1, 0, a)
cmds.move(-2, 0, 1, b)
cmds.align(a, b, x="min", alignToLead=True)
out_a = cmds.getAttr(a + ".translate")[0]
out_b = cmds.getAttr(b + ".translate")[0]''')
sc("85_match_transform", "Modify > Match Transformations > Match All (matchTransform) of a cube onto a moved, rotated, scaled locator.",
   '{"issues": [338], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
loc = cmds.spaceLocator()[0]
cmds.move(1, 2, 3, loc)
cmds.rotate(10, 20, 30, loc)
cmds.scale(2, 2, 2, loc)
cmds.matchTransform(cube, loc, position=True, rotation=True, scale=True)
out_t = cmds.getAttr(cube + ".translate")[0]
out_r = cmds.getAttr(cube + ".rotate")[0]
out_s = cmds.getAttr(cube + ".scale")[0]''')
sc("86_match_translate_pivot", "matchTransform -pos only, with a moved pivot on the source (pivots flag).",
   CUBE,
   '''a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(4, 1, -2, b)
cmds.rotate(0, 45, 0, b)
cmds.matchTransform(a, b, position=True)
out_pos_only = cmds.getAttr(a + ".translate")[0]
out_rot_unchanged = cmds.getAttr(a + ".rotate")[0]''')
sc("87_parent_relative", "parent -r keeps the local values (the child jumps), parent -a (default) keeps the world position.",
   CUBE,
   '''grp = cmds.group(empty=True, n="grp")
cmds.move(5, 0, 0, grp)
cmds.rotate(0, 90, 0, grp)
a = cmds.polyCube(n="relCube")[0]
cmds.move(1, 0, 0, a)
cmds.parent(a, grp, relative=True)
out_rel_t = cmds.getAttr(a + ".translate")[0]
out_rel_ws = cmds.xform(a, q=True, ws=True, t=True)
b = cmds.polyCube(n="absCube")[0]
cmds.move(1, 0, 0, b)
cmds.parent(b, grp, absolute=True)
out_abs_t = cmds.getAttr(b + ".translate")[0]
out_abs_r = cmds.getAttr(b + ".rotate")[0]''')
sc("88_parent_scaled", "parent under a uniformly scaled, rotated group and back to the world: translate / rotate / scale.",
   CUBE,
   '''grp = cmds.group(empty=True, n="grp")
cmds.move(1, 2, 0, grp)
cmds.rotate(0, 0, 45, grp)
cmds.scale(2, 2, 2, grp)
a = cmds.polyCube()[0]
cmds.move(3, 0, 0, a)
cmds.parent(a, grp)
out_t = cmds.getAttr(a + ".translate")[0]
out_r = cmds.getAttr(a + ".rotate")[0]
out_s = cmds.getAttr(a + ".scale")[0]
cmds.parent(a, world=True)
out_t2 = cmds.getAttr(a + ".translate")[0]
out_s2 = cmds.getAttr(a + ".scale")[0]''')
sc("89_ungroup", "Edit > Ungroup a moved, rotated group of two cubes (preserve position): children's values and parents.",
   CUBE,
   '''a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(2, 0, 0, b)
grp = cmds.group(a, b, n="grp")
cmds.move(0, 3, 0, grp)
cmds.rotate(0, 90, 0, grp)
cmds.ungroup(grp)
out_a_t = cmds.getAttr(a + ".translate")[0]
out_a_r = cmds.getAttr(a + ".rotate")[0]
out_b_t = cmds.getAttr(b + ".translate")[0]
out_exists = cmds.objExists("grp")''')
sc("90_ungroup_nested", "Ungroup an inner group: its children move up to the outer group.",
   CUBE,
   '''a = cmds.polyCube()[0]
inner = cmds.group(a, n="inner")
outer = cmds.group(inner, n="outer")
cmds.move(1, 0, 0, inner)
cmds.move(0, 1, 0, outer)
cmds.ungroup(inner)
out_parent = cmds.listRelatives(a, parent=True)
out_t = cmds.getAttr(a + ".translate")[0]''')
sc("91_instance", "Edit > Duplicate Special instance (cmds.instance), move it, then move a vertex of the original: the instance follows.",
   CUBE,
   '''cube = cmds.polyCube()[0]
inst = cmds.instance(cube)[0]
out_inst = inst
cmds.move(3, 0, 0, inst)
cmds.move(0, 1, 0, cube + ".vtx[3]", r=True)
out_inst_vtx = cmds.pointPosition(inst + ".vtx[3]", world=True)
out_shapes = cmds.listRelatives(inst, shapes=True)''')
sc("92_duplicate_rr", "duplicate -rr of a group with a child, then duplicate -rr of a moved cube three times (Duplicate with Transform style).",
   CUBE,
   '''a = cmds.polyCube()[0]
grp = cmds.group(a, n="grp")
out_dup = cmds.duplicate(grp, rr=True)
out_dup_children = cmds.listRelatives(out_dup[0], children=True)
c = cmds.polyCube(n="step")[0]
cmds.move(1, 0, 0, c)
out_names = []
for _ in range(3):
    c = cmds.duplicate(c, rr=True)[0]
    cmds.move(1, 0, 0, c, r=True)
    out_names.append(c)''')
sc("93_mirror_scale_freeze", "Mirror by scale -1 X, then Freeze Transformations: normals and vertex order of the frozen mesh.",
   '{"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}' + UVNOTE,
   '''cube = cmds.polyCube(w=2)[0]
cmds.move(2, 0, 0, cube)
cmds.scale(-1, 1, 1, cube, p=(0, 0, 0))
out_t = cmds.getAttr(cube + ".translate")[0]
cmds.makeIdentity(cube, apply=True, t=1, r=1, s=1, n=0)
out_s = cmds.getAttr(cube + ".scale")[0]''')

# ---------------- UV ----------------
sc("94_uv_cylindrical", "UV > Cylindrical (polyCylindricalProjection) on every face of a default cylinder.",
   '{"issues": [442], "tol": {}}',
   '''cyl = cmds.polyCylinder()[0]
out_node = cmds.polyCylindricalProjection(cyl + ".f[*]", ch=1)''')
sc("95_uv_spherical", "UV > Spherical (polySphericalProjection) on every face of a 8x6 sphere.",
   '{"issues": [442], "tol": {}, "skip": ["edge_ids"]}',
   '''ball = cmds.polySphere(sx=8, sy=6)[0]
out_node = cmds.polySphericalProjection(ball + ".f[*]", ch=1)''')
sc("96_uv_cut", "UV > Cut (polyMapCut) on the cube's front top edge: UV count and per-corner UVs.",
   '{"issues": [], "tol": {}}',
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyMapCut(cube + ".e[1]", ch=1)
out_uvs = cmds.polyEvaluate(cube, uvcoord=True)''')
sc("97_uv_sew", "UV > Move and Sew (polyMapSewMove) on a cube edge that is a UV border (e[10], back bottom left).",
   '{"issues": [483, 484], "tol": {}}',
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyMapSewMove(cube + ".e[10]", ch=1)
out_uvs = cmds.polyEvaluate(cube, uvcoord=True)''')
sc("98_uv_cut_sew_planar", "Planar map a 2x2 plane, Cut its middle edges, Move and Sew them back.",
   '{"issues": [483, 484, 485], "tol": {}}',
   '''plane = cmds.polyPlane(sx=2, sy=2)[0]
cmds.polyMapCut(plane + ".e[3]", plane + ".e[8]", ch=1)
out_cut = cmds.polyEvaluate(plane, uvcoord=True)
cmds.polyMapSewMove(plane + ".e[3]", plane + ".e[8]", ch=1)
out_sewn = cmds.polyEvaluate(plane, uvcoord=True)''')
sc("99_uv_layout_legacy", "polyLayoutUV with default flags on a cube (legacy Layout).",
   '{"issues": [486], "tol": {}}',
   '''cube = cmds.polyCube()[0]
out_node = cmds.polyLayoutUV(cube, ch=1)''')
sc("100_uv_layout_u3d", "UV > Layout (u3dLayout, menu defaults) on a cube after an automatic projection.",
   '{"issues": [486, 150], "tol": {"uv": 1e-3}}',
   '''cube = cmds.polyCube()[0]
cmds.polyAutoProjection(cube + ".f[*]", ch=1)
out_node = cmds.u3dLayout(cube, res=256, scl=1, spc=0.0078125, mar=0.0078125, box=(0, 1, 0, 1))''')
sc("101_uv_normalize", "UV > Normalize (polyNormalizeUV, each face separately off, keep aspect) on a planar-mapped 2x1 plane.",
   '{"issues": [], "tol": {}}',
   '''plane = cmds.polyPlane(w=4, h=2, sx=2, sy=1)[0]
cmds.polyPlanarProjection(plane + ".f[*]", md="y", ch=1)
out_node = cmds.polyNormalizeUV(plane, normalizeType=1, preserveAspectRatio=True, ch=1)''')
sc("102_uv_unfold", "UV > Unfold (u3dUnfold, menu defaults) on a 2x2 plane whose center UV was pulled off (polyEditUV).",
   '{"issues": [485, 504], "tol": {"uv": 1e-3}}',
   '''plane = cmds.polyPlane(sx=2, sy=2)[0]
cmds.polyEditUV(plane + ".map[4]", u=0.2, v=0.1, relative=True)
cmds.u3dUnfold(plane, ite=1, p=0, bi=1, tf=1, ms=1024, rs=0)''')
sc("103_uv_optimize", "UV > Optimize (u3dOptimize, menu defaults) on a 2x2 plane whose center UV was pulled off.",
   '{"issues": [498, 510, 521], "tol": {"uv": 1e-3}}',
   '''plane = cmds.polyPlane(sx=2, sy=2)[0]
cmds.polyEditUV(plane + ".map[4]", u=0.2, v=0.1, relative=True)
cmds.u3dOptimize(plane, ite=1, pow=1, sa=1, bi=0, tf=1, ms=1024, rs=0)''')

# ---------------- animation / rigging ----------------
sc("104_tangent_linear", "setKeyframe rotateY with linear in/out tangents at 1, 10, 20: in-between values.",
   '{"issues": [471], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
for t, v in ((1, 0), (10, 90), (20, 0)):
    cmds.setKeyframe(cube, attribute="rotateY", t=t, v=v, inTangentType="linear", outTangentType="linear")
out_itt = cmds.keyTangent(cube, attribute="rotateY", q=True, inTangentType=True)''')
sc("105_tangent_flat_step", "setKeyframe translateY: flat tangents at 1/10/20, then a stepped out tangent on frame 10.",
   '{"issues": [210], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
for t, v in ((1, 0), (10, 5), (20, 2)):
    cmds.setKeyframe(cube, attribute="translateY", t=t, v=v, inTangentType="flat", outTangentType="flat")
cmds.keyTangent(cube, attribute="translateY", t=(10, 10), outTangentType="step")
out_ott = cmds.keyTangent(cube, attribute="translateY", q=True, outTangentType=True)''')
sc("106_tangent_spline_clamped", "translateX keyed with spline tangents, translateZ with clamped, same keys 1/8/16/24 (an overshoot case).",
   '{"issues": [210, 151], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(cube, attribute="translateX", t=t, v=v, inTangentType="spline", outTangentType="spline")
    cmds.setKeyframe(cube, attribute="translateZ", t=t, v=v, inTangentType="clamped", outTangentType="clamped")''')
sc("107_tangent_default_auto", "Default tangents (Maya 2027 default: auto) on translateY keys 1/8/16/24 with an overshoot case.",
   '{"issues": [151], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(cube, attribute="translateY", t=t, v=v)
out_itt = cmds.keyTangent(cube, attribute="translateY", q=True, inTangentType=True)''')
sc("108_copy_paste_keys", "copyKey translateY of one cube, pasteKey onto another (default merge), then cutKey a key.",
   '{"issues": [467], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.setKeyframe(a, attribute="translateY", t=1, v=0)
cmds.setKeyframe(a, attribute="translateY", t=12, v=6)
cmds.setKeyframe(a, attribute="translateY", t=24, v=0)
cmds.copyKey(a, attribute="translateY")
cmds.pasteKey(b, attribute="translateY")
out_b_times = cmds.keyframe(b, attribute="translateY", q=True, timeChange=True)
cmds.cutKey(a, attribute="translateY", time=(12, 12))
out_a_times = cmds.keyframe(a, attribute="translateY", q=True, timeChange=True)''')
sc("109_paste_time_offset", "copyKey a rotateY curve and pasteKey it at time 30 with -option insert on another cube.",
   '{"issues": [467], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.setKeyframe(a, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(a, attribute="rotateY", t=10, v=180)
cmds.setKeyframe(b, attribute="rotateY", t=1, v=5)
cmds.setKeyframe(b, attribute="rotateY", t=20, v=50)
cmds.copyKey(a, attribute="rotateY", time=(1, 10))
cmds.pasteKey(b, attribute="rotateY", time=(30, 30), option="insert")
out_times = cmds.keyframe(b, attribute="rotateY", q=True, timeChange=True)
out_values = cmds.keyframe(b, attribute="rotateY", q=True, valueChange=True)''')
sc("110_keyframe_relative", "keyframe -e -r -tc 5 (shift keys in time) and -vc 2 (shift values) on translateX.",
   '{"issues": [], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''cube = cmds.polyCube()[0]
cmds.setKeyframe(cube, attribute="translateX", t=1, v=0)
cmds.setKeyframe(cube, attribute="translateX", t=10, v=4)
cmds.keyframe(cube, attribute="translateX", edit=True, relative=True, timeChange=5)
cmds.keyframe(cube, attribute="translateX", edit=True, relative=True, valueChange=2, time=(15, 15))
out_times = cmds.keyframe(cube, attribute="translateX", q=True, timeChange=True)
out_values = cmds.keyframe(cube, attribute="translateX", q=True, valueChange=True)''')
sc("111_parent_constraint_mo", "parentConstraint -mo of a cube to a moved, rotated locator, then the locator moves and rotates again.",
   '{"issues": [280, 329], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''loc = cmds.spaceLocator()[0]
cmds.move(2, 0, 0, loc)
cmds.rotate(0, 30, 0, loc)
cube = cmds.polyCube()[0]
cmds.move(0, 1, 3, cube)
out_con = cmds.parentConstraint(loc, cube, maintainOffset=True)
cmds.move(2, 2, 0, loc)
cmds.rotate(0, 90, 0, loc)
out_ws = cmds.xform(cube, q=True, ws=True, t=True)
out_ro = cmds.xform(cube, q=True, ws=True, ro=True)''')
sc("112_parent_constraint_nomo", "parentConstraint without offset of a cube to a moved, rotated locator: the cube snaps to it.",
   '{"issues": [280], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''loc = cmds.spaceLocator()[0]
cmds.move(2, 1, 0, loc)
cmds.rotate(45, 0, 0, loc)
cube = cmds.polyCube()[0]
cmds.move(0, 0, 3, cube)
out_con = cmds.parentConstraint(loc, cube)
out_ws = cmds.xform(cube, q=True, ws=True, t=True)
out_ro = cmds.xform(cube, q=True, ws=True, ro=True)''')
sc("113_point_constraint", "pointConstraint -mo and without, two targets (weights 1 and 1: the average).",
   '{"issues": [280], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''a = cmds.spaceLocator()[0]
b = cmds.spaceLocator()[0]
cmds.move(2, 0, 0, a)
cmds.move(0, 4, 0, b)
cube = cmds.polyCube()[0]
out_con = cmds.pointConstraint(a, b, cube)
out_avg = cmds.xform(cube, q=True, ws=True, t=True)
ball = cmds.polyCube(n="offsetCube")[0]
cmds.move(0, 0, 5, ball)
cmds.pointConstraint(a, ball, maintainOffset=True)
cmds.move(3, 1, 0, a)
out_mo = cmds.xform(ball, q=True, ws=True, t=True)''')
sc("114_orient_constraint", "orientConstraint -mo of a rotated cube to a rotated locator, then the locator rotates further.",
   '{"issues": [280, 168], "tol": {}, "skip": ["uvs"]}' + UVNOTE,
   '''loc = cmds.spaceLocator()[0]
cmds.rotate(0, 45, 0, loc)
cube = cmds.polyCube()[0]
cmds.rotate(20, 0, 0, cube)
out_con = cmds.orientConstraint(loc, cube, maintainOffset=True)
cmds.rotate(0, 90, 30, loc)
out_ro = cmds.xform(cube, q=True, ws=True, ro=True)
out_r = cmds.getAttr(cube + ".rotate")[0]''')
sc("115_skin_bind", "Bind Skin (skinCluster -tsb, defaults) of a 4-span cylinder to a 2-joint chain, rotate joint2 45 Z: weights and deformed points.",
   '{"issues": [94, 97], "tol": {}, "skip": ["uvs"], "dump": ["skin"]}',
   '''cyl = cmds.polyCylinder(r=0.5, h=4, sx=8, sy=4)[0]
cmds.move(0, 2, 0, cyl)
cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0))
j2 = cmds.joint(p=(0, 2, 0))
j3 = cmds.joint(p=(0, 4, 0))
out_sc = cmds.skinCluster(j1, j2, j3, cyl, toSelectedBones=True)
out_w0 = cmds.skinPercent(out_sc[0], cyl + ".vtx[0]", q=True, value=True)
out_w_mid = cmds.skinPercent(out_sc[0], cyl + ".vtx[16]", q=True, value=True)
cmds.rotate(0, 0, 45, j2)''')
sc("116_skin_percent_set", "skinPercent -tv sets a vertex to 100% joint2 on a bound 1x1 plane; query and deformed points.",
   '{"issues": [20, 134], "tol": {}, "dump": ["skin"]}',
   '''plane = cmds.polyPlane(w=2, h=2, sx=1, sy=1)[0]
cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0))
j2 = cmds.joint(p=(0, 0, -1))
sc = cmds.skinCluster(j1, j2, plane, toSelectedBones=True)[0]
cmds.skinPercent(sc, plane + ".vtx[0]", transformValue=[(j2, 1.0)])
out_w = cmds.skinPercent(sc, plane + ".vtx[0]", q=True, value=True)
cmds.move(0, 1, 0, j2, r=True)''')
sc("117_blendshape", "blendShape: a target cube with a moved vertex, weight 0.5: weights and the blended points.",
   '{"issues": [137], "tol": {}, "skip": ["uvs"], "dump": ["blendshape"]}' + UVNOTE,
   '''base = cmds.polyCube(n="base")[0]
target = cmds.polyCube(n="target")[0]
cmds.move(0, 1, 0, target + ".vtx[3]", r=True)
cmds.move(3, 0, 0, target)
out_bs = cmds.blendShape(target, base)
cmds.setAttr(out_bs[0] + ".target", 0.5)
out_w = cmds.blendShape(out_bs[0], q=True, weight=True)''')
sc("118_blendshape_key", "blendShape weight keyed 0 at frame 1 and 1 at frame 10; time 5: weight and blended points.",
   '{"issues": [137], "tol": {}, "skip": ["uvs"], "dump": ["blendshape"]}' + UVNOTE,
   '''base = cmds.polyCube(n="base")[0]
target = cmds.polyCube(n="smile")[0]
cmds.scale(1, 2, 1, target + ".vtx[2:5]", r=True)
bs = cmds.blendShape(target, base, n="faceShapes")[0]
cmds.setKeyframe(bs, attribute="smile", t=1, v=0)
cmds.setKeyframe(bs, attribute="smile", t=10, v=1)
cmds.currentTime(5)
out_w5 = cmds.getAttr(bs + ".smile")''')

for k, v in S.items():
    with open(os.path.join(D, k + ".py"), "w") as fh:
        fh.write(v)
print(len(S))
