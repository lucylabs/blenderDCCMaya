"""Generate batch-11 parity scenarios (1600+) into parity/scenarios/.

Untested Maya menu items (master/page/data.json) that a script can exercise: the runtime command (maya.mel) or the
command the menu item runs, with Maya's menu defaults. Runtime command strings were read in mayapy
(runTimeCommand -q -command)."""
import os
import sys

OUT = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
GUI = "hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)"
NOOP = "the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)"
SPECS = []   # (slug, desc, menu, body, mel, extra)


def add(slug, desc, menu, body, mel=False, **extra):
    SPECS.append((slug, desc, menu, body, mel, extra))


# --- Display > Hide / Show by type (hideShow runtime commands) --------------------------------------------------------
SCENE = '''box = cmds.polyCube(n="box")[0]
cmds.move(-3, 0, 0, box)
ball = cmds.polySphere(n="ball")[0]
cmds.move(3, 0, 0, ball)
tube = cmds.polyCylinder(n="tube")[0]
cmds.move(0, 0, -6, tube)
plain = cmds.polyPlane(n="plain")[0]
cmds.move(0, 0, 6, plain)
srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0))[0]
cmds.move(0, 0, 3, srf)
crv = cmds.curve(n="crv", d=3, p=[(0, 0, -3), (1, 1, -3), (2, 0, -3), (3, 1, -3)])
cmds.select(clear=True)
ja = cmds.joint(n="ja", p=(0, 0, 0))
jb = cmds.joint(n="jb", p=(0, 2, 1))
jc = cmds.joint(n="jc", p=(0, 4, 0))
ikh = cmds.ikHandle(n="ikh", sj=ja, ee=jc)[0]
cmds.select(clear=True)
loc = cmds.spaceLocator(n="loc")[0]
cam = cmds.camera()[0]
cmds.move(0, 5, 10, cam)
cmds.select(clear=True)
cl = cmds.cluster(box + ".vtx[0:1]", n="clu")
lt = cmds.lattice(ball, divisions=(2, 2, 2), objectCentered=True, n="lat")
bend = cmds.nonLinear(tube, type="bend", n="bnd")
lamp = cmds.pointLight(n="lamp")
cmds.select(clear=True)
'''
VIS = 'out_vis = {n: cmds.getAttr(n + ".visibility") for n in sorted(cmds.ls(dag=True, transforms=True)) if n not in ("persp", "top", "front", "side")}\n'
HS = (("Geometry", "Hide Geometry/All", "Show Geometry/All", "geometry"),
      ("NURBSSurfaces", "Hide Geometry/NURBS Surfaces", "Show Geometry/NURBS Surfaces", "NURBS surfaces"),
      ("NURBSCurves", "Hide Geometry/NURBS Curves", "Show Geometry/NURBS Curves", "NURBS curves"),
      ("PolygonSurfaces", "Hide Geometry/Polygon Surfaces", "Show Geometry/Polygon Surfaces", "polygon surfaces"),
      ("DeformingGeometry", "Hide Geometry/Deforming Geometry", "Show Geometry/Deforming Geometry", "deforming geometry"),
      ("Kinematics", "Hide Kinematics/All", "Show Kinematics/All", "kinematics"),
      ("Joints", "Hide Kinematics/Joints", "Show Kinematics/Joints", "joints"),
      ("IKHandles", "Hide Kinematics/IK Handles", "Show Kinematics/IK Handles", "IK handles"),
      ("Deformers", "Hide Deformers/All", "Show Deformers/All", "deformers"),
      ("Lattices", "Hide Deformers/Lattices", "Show Deformers/Lattices", "lattices"),
      ("Clusters", "Hide Deformers/Clusters", "Show Deformers/Clusters", "clusters"),
      ("Nonlinears", "Hide Deformers/Nonlinears", "Show Deformers/Nonlinears", "nonlinears"),
      ("Lights", "Lights", None, "lights"),
      ("Cameras", "Cameras", None, "cameras"))
for key, hide, show, label in HS:
    add("dp_hide_" + key.lower(), "Display > Hide > %s (Hide%s: hideShow) hides the %s of a mixed scene." % (hide.replace("/", " > "), key, label),
        ["Display/Hide/" + hide], SCENE + 'mel.eval("Hide%s")\n' % key + VIS, mel=True, unverified=GUI)
for key, hide, show, label in HS:
    if show:
        add("dp_show_" + key.lower(), "Display > Show > %s (Show%s: hideShow) after Display > Hide > All." % (show.replace("/", " > "), key),
            ["Display/Show/" + show], SCENE + 'mel.eval("HideAll")\nmel.eval("Show%s")\n' % key + VIS, mel=True, unverified=GUI)
add("dp_show_last_hidden", "Display > Show > Show Last Hidden (showLastHidden) after hiding the box and then the ball.",
    ["Display/Show/Show Last Hidden"], SCENE + '''cmds.select(box)
mel.eval("HideSelectedObjects")
cmds.select(ball, crv)
mel.eval("HideSelectedObjects")
mel.eval("ShowLastHidden")
''' + VIS, mel=True, unverified=GUI)
add("dp_joint_labels", "Display > Animation > Joint Labels (ToggleJointLabels: displayJointLabels 2) on two selected joints.",
    ["Display/Animation/Joint Labels"], '''cmds.select(clear=True)
ja = cmds.joint(n="ja", p=(0, 0, 0))
jb = cmds.joint(n="jb", p=(0, 2, 0))
jc = cmds.joint(n="jc", p=(0, 4, 0))
cmds.setAttr(jb + ".type", 2)
cmds.select(ja, jb)
mel.eval("ToggleJointLabels")
out_draw = [cmds.getAttr(j + ".drawLabel") for j in (ja, jb, jc)]
''', mel=True)

# --- Deform ------------------------------------------------------------------------------------------------------------
add("df_mirror_deformer_weights", "Deform > Mirror Deformer Weights (MirrorDeformerWeights, defaults YZ, +X to -X) on a sphere's cluster painted on +X.",
    ["Deform/Mirror Deformer Weights"], '''s = cmds.polySphere(n="ball", sx=8, sy=4)[0]
cl = cmds.cluster(s, n="clu")[0]
for i in range(cmds.polyEvaluate(s, v=True)):
    x = cmds.pointPosition("%s.vtx[%d]" % (s, i), world=True)[0]
    cmds.percent(cl, "%s.vtx[%d]" % (s, i), v=(0.25 if x > 0.01 else 1.0))
cmds.select(s)
mel.eval("MirrorDeformerWeights")
out_w = [round(cmds.percent(cl, "%s.vtx[%d]" % (s, i), q=True, v=True)[0], 4) for i in range(cmds.polyEvaluate(s, v=True))]
''', mel=True)
BS = '''base = cmds.polyCube(n="base")[0]
t1 = cmds.duplicate(base, n="t1")[0]
cmds.move(0, 0.5, 0, t1 + ".vtx[2:3]", r=True)
t2 = cmds.duplicate(base, n="t2")[0]
cmds.move(0.5, 0, 0, t2 + ".vtx[1]", t2 + ".vtx[3]", r=True)
cmds.move(3, 0, 0, t1)
cmds.move(6, 0, 0, t2)
bs = cmds.blendShape(t1, base, n="bs")[0]
'''
add("df_blend_shape_add", "Deform > Blend Shape > Add (blendShape -e -t, menu defaults) a second target, weight 1.",
    ["Deform/Blend Shape/Add"], BS + '''cmds.blendShape(bs, e=True, t=(base, 1, t2, 1.0))
cmds.setAttr(bs + ".weight[1]", 1)
out_targets = cmds.blendShape(bs, q=True, t=True)
out_w = cmds.blendShape(bs, q=True, weight=True)
''', dump=["blendshape"])
add("df_blend_shape_remove", "Deform > Blend Shape > Remove (blendShape -e -rm) the second of two targets.",
    ["Deform/Blend Shape/Remove"], BS + '''cmds.blendShape(bs, e=True, t=(base, 1, t2, 1.0))
cmds.setAttr(bs + ".weight[0]", 1)
cmds.blendShape(bs, e=True, rm=True, t=(base, 1, t2, 1.0))
out_targets = cmds.blendShape(bs, q=True, t=True)
''', dump=["blendshape"])
LAT = '''s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
ffd, lat, base = cmds.lattice(s, divisions=(2, 3, 2), objectCentered=True, n="ffd")
cmds.move(0, 0.6, 0, lat + ".pt[0:1][2][0:1]", r=True)
'''
add("df_reset_lattice", "Deform > Lattice > Reset Lattice (lattice -e -latticeReset) after moving the top lattice points.",
    ["Deform/Lattice/Reset Lattice"], LAT + 'cmds.lattice(ffd, e=True, latticeReset=True)\nout_pt = [cmds.pointPosition("%s.vtx[%d]" % (s, i), world=True) for i in (0, 20, 41)]\n')
add("df_remove_lattice_tweaks", "Deform > Lattice > Remove Lattice Tweaks (lattice -e -removeTweaks) after moving the top lattice points.",
    ["Deform/Lattice/Remove Lattice Tweaks"], LAT + 'cmds.lattice(ffd, e=True, removeTweaks=True)\nout_pt = [cmds.pointPosition("%s.vtx[%d]" % (s, i), world=True) for i in (0, 20, 41)]\n')
WIRE = '''p = cmds.polyPlane(w=4, h=4, sx=8, sy=8, n="p")[0]
c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")
c2 = cmds.curve(p=[(-2, 0, 1.5), (-0.7, 0, 1.5), (0.7, 0, 1.5), (2, 0, 1.5)], degree=3, n="c2")
w = cmds.wire(p, wire=c1, dropoffDistance=(0, 1))[0]
'''
WPT = 'out_pt = [cmds.pointPosition("%s.vtx[%d]" % (p, i), world=True) for i in (40, 58, 4)]\n'
add("df_wire_add", "Deform > Wire > Add (AddWire: performWireAdd) a second wire curve to a wire deformer, both moved up.",
    ["Deform/Wire/Add"], WIRE + 'cmds.select(c2, p)\nmel.eval("AddWire")\ncmds.move(0, 1, 0, c1 + ".cv[1:2]", c2 + ".cv[1:2]", r=True)\nout_wires = cmds.wire(w, q=True, wire=True)\n' + WPT, mel=True)
add("df_wire_remove", "Deform > Wire > Remove (RemoveWire: performWireRemove) the second of two wire curves.",
    ["Deform/Wire/Remove"], WIRE + 'cmds.wire(w, e=True, wire=c2)\ncmds.select(c2)\nmel.eval("RemoveWire")\ncmds.move(0, 1, 0, c2 + ".cv[1:2]", r=True)\nout_wires = cmds.wire(w, q=True, wire=True)\n' + WPT, mel=True)
add("df_wire_reset", "Deform > Wire > Reset (ResetWire: performWireReset) after moving the wire curve's CVs.",
    ["Deform/Wire/Reset"], WIRE + 'cmds.move(0, 1, 0, c1 + ".cv[1:2]", r=True)\ncmds.select(c1)\nmel.eval("ResetWire")\n' + WPT, mel=True)
add("df_wire_dropoff_locator", "Deform > Wire > Wire Dropoff Locator (WireDropoffLocator) at the wire curve's middle point, envelope 0.",
    ["Deform/Wire/Wire Dropoff Locator"], WIRE + 'cmds.select(c1 + ".u[0.5]")\nmel.eval("WireDropoffLocator")\nout_locs = cmds.ls(type="dropoffLocator")\nout_kids = cmds.listRelatives(c1, children=True)\n', mel=True)
WRAP = '''drv_geo = cmds.polyPlane(w=2, h=2, sx=4, sy=4, n="driven")[0]
drv = cmds.polyPlane(w=2.2, h=2.2, sx=1, sy=1, n="driver")[0]
drv2 = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n="driver2")[0]
cmds.move(0, 0.1, 0, drv2)
cmds.select(drv_geo, drv)
mel.eval("CreateWrap")
'''
add("df_wrap_add_influence", "Deform > Wrap > Add Influence (AddWrapInfluence) a second wrap driver, then both drivers moved.",
    ["Deform/Wrap/Add Influence"], WRAP + 'cmds.select(drv_geo, drv2)\nmel.eval("AddWrapInfluence")\ncmds.move(0, 1, 0, drv2 + ".vtx[0]", r=True)\nout_pt = [cmds.pointPosition("%s.vtx[%d]" % (drv_geo, i), world=True) for i in (0, 6, 12, 24)]\n', mel=True, tol={"pos": 1e-3})
add("df_wrap_remove_influence", "Deform > Wrap > Remove Influence (RemoveWrapInfluence) of the second wrap driver.",
    ["Deform/Wrap/Remove Influence"], WRAP + 'cmds.select(drv_geo, drv2)\nmel.eval("AddWrapInfluence")\ncmds.select(drv_geo, drv2)\nmel.eval("RemoveWrapInfluence")\ncmds.move(0, 1, 0, drv2 + ".vtx[0]", r=True)\nout_pt = [cmds.pointPosition("%s.vtx[%d]" % (drv_geo, i), world=True) for i in (0, 6, 12, 24)]\n', mel=True, tol={"pos": 1e-3})
add("df_export_import_weights", "Deform > Export Weights / Import Weights (deformerWeights) of a cluster: exported, flooded, imported back.",
    ["Deform/Export Weights...", "Deform/Import Weights..."], '''import os
import tempfile
s = cmds.polyPlane(n="p", sx=2, sy=2)[0]
cl = cmds.cluster(s, n="clu")[0]
for i in range(9):
    cmds.percent(cl, "%s.vtx[%d]" % (s, i), v=i / 8.0)
d = tempfile.gettempdir()
cmds.deformerWeights("cov11_clu.xml", export=True, deformer=cl, path=d)
cmds.percent(cl, s + ".vtx[0:8]", v=1.0)
cmds.deformerWeights("cov11_clu.xml", im=True, deformer=cl, path=d)
os.remove(os.path.join(d, "cov11_clu.xml"))
out_w = [round(cmds.percent(cl, "%s.vtx[%d]" % (s, i), q=True, v=True)[0], 4) for i in range(9)]
''')
add("df_pose_interpolator", "Deform > Pose Space Deformation > Create Pose Interpolator (CreatePoseInterpolator) on a selected joint.",
    ["Deform/Pose Space Deformation/Create Pose Interpolator"], '''cmds.select(clear=True)
ja = cmds.joint(n="ja", p=(0, 0, 0))
jb = cmds.joint(n="jb", p=(0, 2, 0))
cmds.select(jb)
mel.eval("CreatePoseInterpolator")
out_nodes = sorted(cmds.ls(type="poseInterpolator"))
''', mel=True, unverified=NOOP)

# --- Edit / Modify / Key / Control -------------------------------------------------------------------------------------
add("ed_create_lod_group", "Edit > LOD (Level of Detail) > Create LOD Group (LevelOfDetailGroup) of three selected cubes.",
    ["Edit/LOD (Level of Detail)/Create LOD Group"], '''cs = [cmds.polyCube(n="lod%d" % i)[0] for i in range(3)]
cmds.select(cs)
mel.eval("LevelOfDetailGroup")
out_groups = cmds.ls(type="lodGroup")
out_parent = [cmds.listRelatives(c, parent=True) for c in cs]
''', mel=True, unverified=NOOP)
add("ed_ungroup_lod_group", "Edit > LOD (Level of Detail) > Ungroup LOD Group (LevelOfDetailUngroup) after Create LOD Group.",
    ["Edit/LOD (Level of Detail)/Ungroup LOD Group"], '''cs = [cmds.polyCube(n="lod%d" % i)[0] for i in range(3)]
cmds.select(cs)
mel.eval("LevelOfDetailGroup")
cmds.select(cmds.ls(type="lodGroup"))
mel.eval("LevelOfDetailUngroup")
out_groups = cmds.ls(type="lodGroup")
out_parent = [cmds.listRelatives(c, parent=True) for c in cs]
''', mel=True, unverified=NOOP)
add("mo_evaluate_expressions", "Modify > Evaluate Nodes > Expressions off (DisableExpressions): time changes leave the expression's channel; restored after.",
    ["Modify/Evaluate Nodes/Expressions"], '''c = cmds.polyCube(n="box")[0]
cmds.expression(s="box.translateY = frame * 0.5;", n="ex")
cmds.currentTime(2)
mel.eval("DisableExpressions")
cmds.currentTime(10)
out_off = cmds.getAttr(c + ".translateY")
mel.eval("EnableExpressions")   # Maya keeps the state in the session: restore it
cmds.currentTime(12)
out_on = cmds.getAttr(c + ".translateY")
''', mel=True, unverified=NOOP)
add("ct_merge_character_sets", "Control > Merge Character Sets (MergeCharacterSet) of three character sets on one cube.",
    ["Control/Merge Character Sets"], '''c = cmds.polyCube(n="box")[0]
a = cmds.character(c + ".translateX", n="charA")
b = cmds.character(c + ".translateY", n="charB")
d = cmds.character(c + ".rotateY", n="charC")
cmds.select(a, b, d)
mel.eval("MergeCharacterSet")
out_chars = sorted(cmds.ls(type="character"))
out_members = sorted(cmds.character(out_chars[0], q=True) or [])
''', mel=True)

# --- Curves / Create curve tools ---------------------------------------------------------------------------------------
BZ = 'crv = cmds.curve(n="bz", bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 2, 0), (3, 0, 0), (4, -2, 0), (5, -2, 0), (6, 0, 0)])\n'
BZQ = 'out_cvs = [cmds.pointPosition(crv + ".cv[%d]" % i) for i in range(7)]\n'
add("cv_bezier_preset_bezier_corner", "Curves > Bezier Curves > Anchor Presets > Bezier Corner (bezierAnchorPreset -preset 1) on a Bezier anchor.",
    ["Curves/Bezier Curves/Anchor Presets/Bezier Corner"], BZ + 'cmds.select(crv + ".cv[3]")\ncmds.bezierAnchorPreset(preset=1)\n' + BZQ, dump=["nurbs"])
add("cv_bezier_break_tangents", "Curves > Bezier Curves > Tangent Options > Break Anchor Tangents (bezierAnchorState -smooth 0), then one tangent moved.",
    ["Curves/Bezier Curves/Tangent Options/Break Anchor Tangents"], BZ + 'cmds.select(crv + ".cv[3]")\ncmds.bezierAnchorState(smooth=False)\ncmds.move(0, 1, 0, crv + ".cv[4]", r=True)\n' + BZQ, dump=["nurbs"])
add("cv_bezier_uneven_tangents", "Curves > Bezier Curves > Tangent Options > Uneven Anchor Tangents (bezierAnchorState -even 0), then one tangent moved.",
    ["Curves/Bezier Curves/Tangent Options/Uneven Anchor Tangents"], BZ + 'cmds.select(crv + ".cv[3]")\ncmds.bezierAnchorState(even=False)\ncmds.move(1, 0, 0, crv + ".cv[4]", r=True)\n' + BZQ, dump=["nurbs"])
add("cr_three_point_arc", "Create > Curve Tools > Three Point Circular Arc (the tool's makeThreePointCircularArc node) through three points.",
    ["Create/Curve Tools/Three Point Circular Arc"], '''arc = cmds.createNode("makeThreePointCircularArc", n="arc3")
cmds.setAttr(arc + ".pt1", 0, 0, 0)
cmds.setAttr(arc + ".pt2", 2, 2, 0)
cmds.setAttr(arc + ".pt3", 4, 0, 0)
shp = cmds.createNode("nurbsCurve", n="arcShape")
cmds.connectAttr(arc + ".outputCurve", shp + ".create")
out_len = round(cmds.arclen(shp), 4)
out_r = round(cmds.getAttr(arc + ".radius"), 4)
''', dump=["nurbs"])
add("cr_two_point_arc", "Create > Curve Tools > Two Point Circular Arc (the tool's makeTwoPointCircularArc node) between two points, radius 3.",
    ["Create/Curve Tools/Two Point Circular Arc"], '''arc = cmds.createNode("makeTwoPointCircularArc", n="arc2")
cmds.setAttr(arc + ".pt1", 0, 0, 0)
cmds.setAttr(arc + ".pt2", 4, 0, 0)
cmds.setAttr(arc + ".directionVector", 0, 1, 0)
cmds.setAttr(arc + ".radius", 3)
shp = cmds.createNode("nurbsCurve", n="arcShape")
cmds.connectAttr(arc + ".outputCurve", shp + ".create")
out_len = round(cmds.arclen(shp), 4)
''', dump=["nurbs"])

# --- Surfaces (NURBS commands behind the tools) ------------------------------------------------------------------------
PL = 'a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]\n'
add("sf_extend", "Surfaces > Extend (extendSurface, distance 1, both sides of U) of a NURBS plane.",
    ["Surfaces/Extend"], PL + 'out_n = cmds.extendSurface(a, distance=1, extendSide=0, extendDirection=1, ch=True)\n', dump=["nurbs"])
add("sf_offset", "Surfaces > Offset (offsetSurface -distance 1) of a NURBS sphere.",
    ["Surfaces/Offset"], 's = cmds.sphere(n="ball", r=2)[0]\nout_n = cmds.offsetSurface(s, distance=1, ch=True)\n', dump=["nurbs"])
add("sf_bevel", "Surfaces > Bevel (bevel, defaults) of a NURBS circle.",
    ["Surfaces/Bevel"], 'c = cmds.circle(n="ring", nr=(0, 1, 0), r=2)[0]\nout_n = cmds.bevel(c, ch=True)\n', dump=["nurbs"])
add("sf_intersect", "Surfaces > Intersect (intersect) of a NURBS plane and sphere: curves on both surfaces.",
    ["Surfaces/Intersect"], PL + 's = cmds.sphere(n="ball", r=1)[0]\nout_n = cmds.intersect(a, s, fs=True, ch=True)\nout_crv = sorted(cmds.ls(type="nurbsCurve"))\n', dump=["nurbs"])
add("sf_project_curve", "Surfaces > Project Curve on Surface (projectCurve, view direction off: surface normal) of a circle onto a plane.",
    ["Surfaces/Project Curve on Surface"], PL + 'c = cmds.circle(n="ring", nr=(0, 1, 0), r=1)[0]\ncmds.move(0, 2, 0, c)\nout_n = cmds.projectCurve(c, a, direction=(0, -1, 0), un=False, ch=True)\nout_crv = sorted(cmds.ls(type="nurbsCurve"))\n', dump=["nurbs"])
add("sf_untrim", "Surfaces > Untrim (untrim) of a plane trimmed by a projected circle.",
    ["Surfaces/Untrim"], PL + '''c = cmds.circle(n="ring", nr=(0, 1, 0), r=1)[0]
cmds.move(0, 2, 0, c)
p = cmds.projectCurve(c, a, direction=(0, -1, 0), un=False, ch=True)
t = cmds.trim(a, locatorU=0.1, locatorV=0.1, ch=True)
out_n = cmds.untrim(a, ch=True)
''', dump=["nurbs"])
add("sf_circular_fillet", "Surfaces > Surface Fillet > Circular Fillet (circularFillet, radii 0.5) between two perpendicular planes.",
    ["Surfaces/Surface Fillet/Circular Fillet"], PL + 'b = cmds.nurbsPlane(n="srfB", ax=(1, 0, 0), w=4, u=2, v=2)[0]\ncmds.move(0, 2, 0, b)\nout_n = cmds.circularFillet(a, b, primaryRadius=0.5, secondaryRadius=0.5, ch=True)\n', dump=["nurbs"])
add("sf_freeform_fillet", "Surfaces > Surface Fillet > Freeform Fillet (freeFormFillet) between isoparms of two planes.",
    ["Surfaces/Surface Fillet/Freeform Fillet"], PL + 'b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]\ncmds.move(6, 2, 0, b)\nout_n = cmds.freeFormFillet(a + ".u[1]", b + ".u[0]", ch=True)\n', dump=["nurbs"])
add("sf_align", "Surfaces > Align (alignSurface, position continuity) of two planes' facing edges.",
    ["Surfaces/Align"], PL + 'b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]\ncmds.move(5, 1, 0, b)\nout_n = cmds.alignSurface(a + ".u[1]", b + ".u[0]", ch=True)\n', dump=["nurbs"])
add("sf_global_stitch", "Surfaces > Stitch > Global Stitch (globalStitch) of two planes with a small gap.",
    ["Surfaces/Stitch/Global Stitch"], PL + 'b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]\ncmds.move(4.05, 0.05, 0, b)\nout_n = cmds.globalStitch(a, b, ch=True)\n', dump=["nurbs"])
add("sf_stitch_surface_points", "Surfaces > Stitch > Stitch Surface Points (stitchSurfacePoints) of two corner CVs of two planes.",
    ["Surfaces/Stitch/Stitch Surface Points"], PL + 'b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]\ncmds.move(4.5, 0.5, 0, b)\nout_n = cmds.stitchSurfacePoints(a + ".cv[4][0]", b + ".cv[0][0]", ch=True)\n', dump=["nurbs"])
add("cv_offset_on_surface", "Curves > Offset > Offset Curve On Surface (offsetCurveOnSurface -distance 0.3) of a curve on a plane.",
    ["Curves/Offset/Offset Curve On Surface"], PL + 'c = cmds.curveOnSurface(a, uv=[(0.2, 0.2), (0.4, 0.5), (0.6, 0.5), (0.8, 0.2)], d=3)\nout_n = cmds.offsetCurveOnSurface(c, distance=0.3, ch=True)\nout_crv = sorted(cmds.ls(type="nurbsCurve"))\n', dump=["nurbs"])
add("cv_extend_on_surface", "Curves > Extend > Extend Curve On Surface (extendCurve on a curve on surface, distance 0.5).",
    ["Curves/Extend/Extend Curve On Surface"], PL + 'c = cmds.curveOnSurface(a, uv=[(0.2, 0.2), (0.4, 0.5), (0.6, 0.5), (0.8, 0.2)], d=3)\nout_n = cmds.extendCurve(c, cos=1, distance=0.5, ch=True)\nout_crv = sorted(cmds.ls(type="nurbsCurve"))\n', dump=["nurbs"])
add("cv_project_tangent", "Curves > Project Tangent (projectTangent) of a curve's end to a NURBS plane's edge.",
    ["Curves/Project Tangent"], PL + '''c = cmds.curve(n="ca", d=3, p=[(-4, 1, 0), (-3, 1, 0), (-2.5, 0.5, 0), (-2, 0, 0)])
out_n = cmds.projectTangent(c, a, ch=True)
''', dump=["nurbs"])

# --- Edit Mesh ---------------------------------------------------------------------------------------------------------
add("em_project_curve_on_mesh", "Edit Mesh > Project Curve on Mesh (polyProjectCurve, direction -Y) of a circle onto a plane.",
    ["Edit Mesh/Project Curve on Mesh"], '''p = cmds.polyPlane(n="p", w=4, h=4, sx=4, sy=4)[0]
c = cmds.circle(n="ring", nr=(0, 1, 0), r=1)[0]
cmds.move(0, 2, 0, c)
out_n = cmds.polyProjectCurve(p, c, direction=(0, -1, 0), ch=True)
out_crv = sorted(cmds.ls(type="nurbsCurve"))
''')
add("em_split_with_projected_curve", "Edit Mesh > Split Mesh with Projected Curve (polySplitCtx2 / SplitMeshWithProjectedCurve) along a projected circle.",
    ["Edit Mesh/Split Mesh with Projected Curve"], '''p = cmds.polyPlane(n="p", w=4, h=4, sx=4, sy=4)[0]
c = cmds.circle(n="ring", nr=(0, 1, 0), r=1)[0]
cmds.move(0, 2, 0, c)
pc = cmds.polyProjectCurve(p, c, direction=(0, -1, 0), ch=True)
cmds.select(p, cmds.listRelatives(pc[0], children=True)[0] if cmds.listRelatives(pc[0], children=True) else pc[0])
mel.eval("SplitMeshWithProjectedCurve")
out_counts = cmds.polyEvaluate(p, v=True, f=True)
''', mel=True, skip=["uvs", "points"])

# --- Skin / Constrain --------------------------------------------------------------------------------------------------
SKIN = '''cmds.select(clear=True)
j1 = cmds.joint(n="j1", p=(0, 0, 0))
j2 = cmds.joint(n="j2", p=(0, 2, 0))
j3 = cmds.joint(n="j3", p=(0, 4, 0))
j4 = cmds.joint(n="j4", p=(0, 6, 0))
m = cmds.polyCylinder(n="arm", h=6, sy=6, sx=6)[0]
cmds.move(0, 3, 0, m)
sk = cmds.skinCluster(j1, j2, j3, j4, m, n="sk", maximumInfluences=4, dropoffRate=4, toSelectedBones=True)[0]
'''
add("sk_set_max_influences", "Skin > Edit Influences > Set Max Influences (performMaxInfluences, option-box defaults) on a 4-joint cylinder.",
    ["Skin/Edit Influences/Set Max Influences..."], SKIN + '''cmds.select(m)
mel.eval("performMaxInfluences 0")
out_mi = cmds.skinCluster(sk, q=True, maximumInfluences=True)
out_omi = cmds.skinCluster(sk, q=True, obeyMaxInfluences=True)
out_n = [len([w for w in cmds.skinPercent(sk, "%s.vtx[%d]" % (m, i), q=True, value=True) if w > 1e-6]) for i in (6, 18, 30)]
''', mel=True, dump=["skin"])
add("sk_move_skinned_joints", "Skin > Move Skinned Joints (skinCluster -moveJointsMode): a joint moved while on leaves the mesh, then off.",
    ["Skin/Move Skinned Joints"], SKIN + '''cmds.skinCluster(sk, e=True, moveJointsMode=True)
cmds.move(1, 0, 0, j3, r=True, ws=True)
cmds.skinCluster(sk, e=True, moveJointsMode=False)
cmds.rotate(0, 0, 20, j2)
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (m, i), world=True) for i in (6, 24, 36)]
''', dump=["skin"], tol={"pos": 1e-3})
add("cn_flow_path_object", "Constrain > Motion Paths > Flow Path Object (FlowPathObject, defaults: lattice around the object) on a cube on a motion path.",
    ["Constrain/Motion Paths/Flow Path Object"], '''c = cmds.polyCube(n="box", w=2)[0]
crv = cmds.curve(n="path", d=3, p=[(0, 0, 0), (5, 0, 5), (10, 0, 0), (15, 0, 5)])
mp = cmds.pathAnimation(c, crv, fractionMode=True, follow=True, startTimeU=1, endTimeU=24)
cmds.select(c)
mel.eval("FlowPathObject")
out_lat = sorted(cmds.ls(type="lattice"))
cmds.currentTime(12)
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (c, i), world=True) for i in (0, 7)]
''', mel=True, tol={"pos": 1e-3})
add("cn_uv_pin", "Constrain > UV Pin (UVPin) on a selected face of a plane: a uvPin node and a pinned locator.",
    ["Constrain/UV Pin"], '''p = cmds.polyPlane(n="p", w=4, h=4, sx=2, sy=2)[0]
cmds.move(1, 2, 0, p)
cmds.select(p + ".f[3]")
mel.eval("UVPin")
out_pins = cmds.ls(type="uvPin")
out_locs = sorted(cmds.listRelatives(cmds.ls(type="locator"), parent=True) or [])
''', mel=True, unverified=NOOP)

# --- Shape Editor ------------------------------------------------------------------------------------------------------
add("sh_set_combination_target", "Shape Editor > Shapes > Set as Combination Target (combinationShape): target 3 driven by targets 1 and 2.",
    ["Shape Editor/Shapes/Set as Combination Target"], '''base = cmds.polyCube(n="base")[0]
ts = []
for i, (x, y) in enumerate(((0, 0.5), (0.5, 0), (0.3, 0.3))):
    t = cmds.duplicate(base, n="t%d" % i)[0]
    cmds.move(x, y, 0, t + ".vtx[3]", r=True)
    cmds.move(3 * (i + 1), 0, 0, t)
    ts.append(t)
bs = cmds.blendShape(ts, base, n="bs")[0]
out_cs = cmds.combinationShape(blendShape=bs, combinationTargetIndex=2, driverTargetIndex=[0, 1])
cmds.setAttr(bs + ".weight[0]", 1)
cmds.setAttr(bs + ".weight[1]", 0.5)
out_w2 = cmds.getAttr(bs + ".weight[2]")
''', dump=["blendshape"])
add("sh_reset_target", "Shape Editor > Shapes > Reset (blendShape -resetTargetDelta) of a target after editing its delta.",
    ["Shape Editor/Shapes/Reset"], '''base = cmds.polyCube(n="base")[0]
t = cmds.duplicate(base, n="t0")[0]
cmds.move(0, 0.5, 0, t + ".vtx[3]", r=True)
cmds.move(3, 0, 0, t)
bs = cmds.blendShape(t, base, n="bs")[0]
cmds.setAttr(bs + ".weight[0]", 1)
cmds.blendShape(bs, e=True, resetTargetDelta=(0, 0))
out_pt = cmds.pointPosition(base + ".vtx[3]", world=True)
''', dump=["blendshape"])

# --- Trax ---------------------------------------------------------------------------------------------------------------
CLIP = '''c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
ch = cmds.character(c + ".translateX", n="char1")
cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
sched = cmds.character(ch, q=True, scheduler=True)
'''
add("tx_enable_disable", "Trax Editor > Modify > Enable/Disable (clipSchedule -clipIndex 0 -enable 0) of the only clip.",
    ["Trax Editor/Modify/Enable/Disable"], CLIP + 'cmds.clipSchedule(sched, ci=0, enable=False)\nout_en = cmds.clipSchedule(sched, q=True, ci=0, enable=True)\nout_x12 = cmds.getAttr(c + ".translateX", time=12)\n')
add("tx_create_blend", "Trax Editor > Create > Blend (clipSchedule -blend) of two overlapping instances of one clip.",
    ["Trax Editor/Create/Blend"], CLIP + '''cmds.clipSchedule(sched, instance="clip1Source", start=12, track=2)
out_info = cmds.clipSchedule(sched, q=True)
cmds.clipSchedule(sched, blend=(0, 1))
out_blends = cmds.ls(type="animBlendInOut")
out_x15 = cmds.getAttr(c + ".translateX", time=15)
''')
add("tx_remove_empty_tracks", "Trax Editor > Modify > Remove Empty Tracks (clipSchedule -removeEmptyTracks) after a clip on track 3.",
    ["Trax Editor/Modify/Remove Empty Tracks"], CLIP + 'cmds.clipSchedule(sched, e=True, ci=0, track=3)\ncmds.clipSchedule(sched, removeEmptyTracks=True)\nout_track = cmds.clipSchedule(sched, q=True, ci=0, track=True)\n')

# --- Graph Editor --------------------------------------------------------------------------------------------------------
ROT = '''c = cmds.polyCube(n="box")[0]
for t, (x, y) in ((1, (0, 0)), (12, (90, 45)), (24, (30, 120))):
    cmds.setKeyframe(c, attribute="rotateX", t=t, v=x)
    cmds.setKeyframe(c, attribute="rotateY", t=t, v=y)
    cmds.setKeyframe(c, attribute="rotateZ", t=t, v=0)
'''
add("ge_rot_interp_sync_euler", "Graph Editor > Curves > Change Rotation Interp > Synchronized Euler (rotationInterpolation -c euler) after quaternion slerp.",
    ["Graph Editor/Curves/Change Rotation Interp/Synchronized Euler"], ROT + '''cmds.rotationInterpolation(c + ".rotateX", c + ".rotateY", c + ".rotateZ", convert="quaternionSlerp")
cmds.rotationInterpolation(c + ".rotateX", c + ".rotateY", c + ".rotateZ", convert="euler")
out_r6 = cmds.getAttr(c + ".rotate", time=6)
out_r18 = cmds.getAttr(c + ".rotate", time=18)
''')
add("ge_rot_interp_quat_tangent", "Graph Editor > Curves > Change Rotation Interp > Quaternion Tangent Dependent (rotationInterpolation -c quaternion).",
    ["Graph Editor/Curves/Change Rotation Interp/Quaternion Tangent Dependent"], ROT + '''cmds.rotationInterpolation(c + ".rotateX", c + ".rotateY", c + ".rotateZ", convert="quaternion")
out_r6 = cmds.getAttr(c + ".rotate", time=6)
out_r18 = cmds.getAttr(c + ".rotate", time=18)
''')

# --- Lighting ------------------------------------------------------------------------------------------------------------
LL = '''a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]
cmds.move(3, 0, 0, b)
l1 = cmds.pointLight(n="lamp1")
l2 = cmds.spotLight(n="lamp2")
cmds.lightlink(b=True, light=l1, object=b)
'''
add("li_select_illuminated", "Lighting/Shading > Select Objects Illuminated by Light (SelectObjectsIlluminatedByLight) with lamp1 selected, ballB unlinked.",
    ["Lighting/Shading/Select Objects Illuminated by Light"], LL + 'cmds.select(l1)\nmel.eval("SelectObjectsIlluminatedByLight")\nout_sel = sorted(cmds.ls(sl=True))\n', mel=True, unverified=NOOP)
add("li_make_shadow_links", "Lighting/Shading > Make Shadow Links (lightlink -make -shadow) of lamp1 and ballB after breaking them.",
    ["Lighting/Shading/Make Shadow Links"], LL + '''cmds.lightlink(b=True, shadow=True, light=l1, object=b)
cmds.select(l1, b)
mel.eval("MakeShadowLinks")
out_sh = sorted(cmds.lightlink(q=True, shadow=True, light=l1) or [])
''', mel=True)
add("li_select_shadowed", "Lighting/Shading > Select Objects Shadowed by Light (SelectObjectsShadowedByLight) with lamp1 selected, ballB's shadow link broken.",
    ["Lighting/Shading/Select Objects Shadowed by Light"], LL + 'cmds.lightlink(b=True, shadow=True, light=l1, object=b)\ncmds.select(l1)\nmel.eval("SelectObjectsShadowedByLight")\nout_sel = sorted(cmds.ls(sl=True))\n', mel=True, unverified=NOOP)

# --- Hypershade / File / Texturing -------------------------------------------------------------------------------------
add("hs_hair_physical_shader", "Hypershade > Create > Materials > Hair Physical Shader (shadingNode -asShader hairPhysicalShader) assigned to a cube.",
    ["Hypershade/Create/Materials/Hair Physical Shader"], '''c = cmds.polyCube(n="box")[0]
m = cmds.shadingNode("hairPhysicalShader", asShader=True, n="hairMat")
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="hairMatSG")
cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
cmds.sets(c, e=True, forceElement=sg)
out_type = cmds.nodeType(m)
out_sg = cmds.listConnections(cmds.listRelatives(c, shapes=True)[0], type="shadingEngine")
''', dump=["materials"])
add("hs_usd_preview_surface", "Hypershade > Create > Materials > Usd Preview Surface (shadingNode -asShader usdPreviewSurface) assigned to a cube.",
    ["Hypershade/Create/Materials/Usd Preview Surface"], '''c = cmds.polyCube(n="box")[0]
m = cmds.shadingNode("usdPreviewSurface", asShader=True, n="usdMat")
cmds.setAttr(m + ".diffuseColor", 0.2, 0.5, 0.8, type="double3")
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="usdMatSG")
cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
cmds.sets(c, e=True, forceElement=sg)
out_type = cmds.nodeType(m)
out_col = cmds.getAttr(m + ".diffuseColor")[0]
''', dump=["materials"])
add("fi_optimize_scene", "File > Optimize Scene Size (OptimizeScene: cleanUpScene 1, defaults) with empty groups and an unused material.",
    ["File/Optimize Scene Size"], '''c = cmds.polyCube(n="box")[0]
g1 = cmds.group(empty=True, n="emptyGrp")
g2 = cmds.group(empty=True, n="emptyGrp2")
cmds.parent(g2, g1)
m = cmds.shadingNode("lambert", asShader=True, n="unusedMat")
mel.eval("OptimizeScene")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_m = sorted(cmds.ls(materials=True))
''', mel=True)
add("tx_create_texture_reference", "Texturing > Create Texture Reference Object (CreateTextureReferenceObject) of a selected sphere.",
    ["Texturing/Create Texture Reference Object"], '''s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.move(1, 0, 0, s)
cmds.select(s)
mel.eval("CreateTextureReferenceObject")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_ref = cmds.listConnections(cmds.listRelatives(s, shapes=True)[0] + ".referenceObject")
''', mel=True)
add("tx_delete_texture_reference", "Texturing > Delete Texture Reference Object (DeleteTextureReferenceObject) after creating one.",
    ["Texturing/Delete Texture Reference Object"], '''s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.select(s)
mel.eval("CreateTextureReferenceObject")
cmds.select(s)
mel.eval("DeleteTextureReferenceObject")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
''', mel=True)
add("mo_displacement_to_polygons", "Modify > Convert > Displacement to Polygons (DisplacementToPolygon) of a plane with a checker displacement.",
    ["Modify/Convert/Displacement to Polygons"], '''p = cmds.polyPlane(n="p", w=4, h=4, sx=8, sy=8)[0]
m = cmds.shadingNode("lambert", asShader=True, n="dispMat")
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="dispMatSG")
cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
ck = cmds.shadingNode("checker", asTexture=True, n="chk")
ds = cmds.shadingNode("displacementShader", asShader=True, n="disp")
cmds.connectAttr(ck + ".outAlpha", ds + ".displacement")
cmds.connectAttr(ds + ".displacement", sg + ".displacementShader")
cmds.sets(p, e=True, forceElement=sg)
cmds.select(p)
mel.eval("DisplacementToPolygon")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
''', mel=True, skip=["uvs", "points"])

# --- Fields / rigid bodies (Dynamics) ---------------------------------------------------------------------------------
for f, typ in (("Air", "airField"), ("Drag", "dragField"), ("Gravity", "gravityField"), ("Newton", "newtonField"),
               ("Radial", "radialField"), ("Turbulence", "turbulenceField"), ("Uniform", "uniformField"),
               ("Vortex", "vortexField")):
    add("fd_" + f.lower(), "Fields/Solvers > %s (%s runtime command, defaults) with nothing selected: a %s at the origin." % (f, f, typ),
        ["Fields/Solvers/" + f], '''cmds.select(clear=True)
mel.eval("%s")
out_f = cmds.ls(type="%s")
out_mag = round(cmds.getAttr(out_f[0] + ".magnitude"), 4)
out_att = round(cmds.getAttr(out_f[0] + ".attenuation"), 4)
''' % (f, typ), mel=True)
add("fd_air_on_object", "Fields/Solvers > Air (Air) with a cube selected: the field parented to the cube's position.",
    ["Fields/Solvers/Air"], '''c = cmds.polyCube(n="box")[0]
cmds.move(2, 1, 0, c)
cmds.select(c)
mel.eval("Air")
out_f = cmds.ls(type="airField")
out_par = cmds.listRelatives(out_f[0], parent=True)
''', mel=True)
RB = '''a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
'''
add("fd_active_rigid_body", "Fields/Solvers > Create Active Rigid Body (CreateActiveRigidBody) on a selected cube.",
    ["Fields/Solvers/Create Active Rigid Body"], RB + 'cmds.select(b)\nmel.eval("CreateActiveRigidBody")\nout_rb = cmds.ls(type="rigidBody")\nout_act = cmds.getAttr(out_rb[0] + ".active")\nout_solv = cmds.ls(type="rigidSolver")\n', mel=True)
add("fd_passive_rigid_body", "Fields/Solvers > Create Passive Rigid Body (CreatePassiveRigidBody) on a selected cube.",
    ["Fields/Solvers/Create Passive Rigid Body"], RB + 'cmds.select(a)\nmel.eval("CreatePassiveRigidBody")\nout_rb = cmds.ls(type="rigidBody")\nout_act = cmds.getAttr(out_rb[0] + ".active")\n', mel=True)
for k, lab in (("Pin", "pin"), ("Hinge", "hinge"), ("Spring", "spring")):
    add("fd_%s_constraint" % lab, "Fields/Solvers > Create %s Constraint (Create%sConstraint) between two active rigid bodies." % (k, k),
        ["Fields/Solvers/Create %s Constraint" % k], RB + '''cmds.select(a, b)
mel.eval("CreateActiveRigidBody")
cmds.select(a, b)
mel.eval("Create%sConstraint")
out_c = cmds.ls(type="rigidConstraint")
out_type = cmds.getAttr(out_c[0] + ".constraintType")
''' % k, mel=True)
add("fd_set_active_key", "Fields/Solvers > Set Active Key (SetActiveKey) at frame 5 on a passive rigid body.",
    ["Fields/Solvers/Set Active Key"], RB + 'cmds.select(b)\nmel.eval("CreatePassiveRigidBody")\ncmds.currentTime(5)\ncmds.select(b)\nmel.eval("SetActiveKey")\nrb = cmds.ls(type="rigidBody")[0]\nout_keys = cmds.keyframe(rb + ".active", q=True, valueChange=True)\nout_t = cmds.keyframe(rb + ".active", q=True, timeChange=True)\n', mel=True)
add("fd_set_passive_key", "Fields/Solvers > Set Passive Key (SetPassiveKey) at frame 5 on an active rigid body.",
    ["Fields/Solvers/Set Passive Key"], RB + 'cmds.select(b)\nmel.eval("CreateActiveRigidBody")\ncmds.currentTime(5)\ncmds.select(b)\nmel.eval("SetPassiveKey")\nrb = cmds.ls(type="rigidBody")[0]\nout_keys = cmds.keyframe(rb + ".active", q=True, valueChange=True)\nout_t = cmds.keyframe(rb + ".active", q=True, timeChange=True)\n', mel=True)
add("fd_break_rigid_connections", "Fields/Solvers > Break Rigid Body Connections (BreakRigidBodyConnection) on an active rigid body.",
    ["Fields/Solvers/Break Rigid Body Connections"], RB + 'cmds.select(b)\nmel.eval("CreateActiveRigidBody")\ncmds.select(b)\nmel.eval("BreakRigidBodyConnection")\nout_conn = sorted(set(cmds.listConnections(b, type="rigidBody") or []))\n', mel=True)

# --- Playback / Visualize ------------------------------------------------------------------------------------------------
add("pb_range_start_end", "Playback > Set Range to > Start/End (PlaybackRangeStartEnd) after narrowing the playback range.",
    ["Playback/Set Range to/Start/End"], '''cmds.playbackOptions(animationStartTime=1, animationEndTime=48, minTime=10, maxTime=20)
mel.eval("PlaybackRangeStartEnd")
out_r = [cmds.playbackOptions(q=True, minTime=True), cmds.playbackOptions(q=True, maxTime=True)]
cmds.playbackOptions(animationStartTime=1, animationEndTime=120, minTime=1, maxTime=120)
''', mel=True, unverified=NOOP)

# --- Deform (more) -----------------------------------------------------------------------------------------------------
add("df_curve_warp", "Deform > Curve Warp (CurveWarp: createCurveWarp) of a cylinder along a selected curve.",
    ["Deform/Curve Warp"], '''m = cmds.polyCylinder(n="tube", h=6, sy=6, r=0.5)[0]
cmds.rotate(0, 0, 90, m)
crv = cmds.curve(n="path", d=3, p=[(-3, 0, 0), (-1, 1, 0), (1, 1, 0), (3, 0, 0)])
cmds.select(m, crv)
mel.eval("CurveWarp")
out_def = cmds.ls(type="curveWarp")
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (m, i), world=True) for i in (0, 20, 40)]
''', mel=True, tol={"pos": 1e-3}, unverified=NOOP)
add("df_morph", "Deform > Morph (Morph) of a selected base cube toward a selected target cube.",
    ["Deform/Morph"], '''base = cmds.polyCube(n="base")[0]
t = cmds.polyCube(n="tgt")[0]
cmds.move(0, 0.5, 0, t + ".vtx[2:3]", r=True)
cmds.move(3, 0, 0, t)
cmds.select(t, base)
mel.eval("Morph")
out_def = cmds.ls(type="morph")
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (base, i), world=True) for i in range(8)]
''', mel=True)
add("df_prune_wire", "Deform > Prune Membership > Wire (wire -e -prune) on a plane only partly reached by the wire's dropoff.",
    ["Deform/Prune Membership/Wire"], WIRE + '''cmds.wire(w, e=True, prune=True)
out_members = len(cmds.ls(cmds.sets(cmds.listConnections(w, type="objectSet")[0], q=True) or [], flatten=True))
''')
add("sk_bake_deformer", "Skin > Bake Deformation to Skin Weights (bakeDeformer) from a skinned cylinder to a copy bound with one joint.",
    ["Skin/Bake Deformation to Skin Weights..."], SKIN + '''m2 = cmds.duplicate(m, n="arm2")[0]
cmds.move(3, 0, 0, m2)
sk2 = cmds.skinCluster(j1, m2, n="sk2", toSelectedBones=True)[0]
cmds.bakeDeformer(srcSkeletonRootJnt=j1, srcMeshName=m, dstSkeletonRootJnt=j1, dstMeshName=m2, maxInfluences=4)
out_inf = sorted(cmds.skinCluster(m2, q=True, influence=True))
''', dump=["skin"], tol={"weight": 1e-2})
add("dp_polygon_reset_display", "Display > Polygons > Reset Display (PolyDisplayReset) after turning on borders, normals and face centres.",
    ["Display/Polygons/Reset Display"], '''c = cmds.polyCube(n="box")[0]
s = cmds.listRelatives(c, shapes=True)[0]
cmds.polyOptions(c, displayBorder=True, displayCenter=True, displayTriangle=True)
cmds.select(c)
mel.eval("PolyDisplayReset")
out_d = [cmds.getAttr(s + "." + a) for a in ("displayBorders", "displayCenter", "displayTriangles", "displayNormal")]
''', mel=True, unverified=NOOP)

# --- Scene time warp ---------------------------------------------------------------------------------------------------
add("ky_add_time_warp", "Key > Scene Time Warp > Add Scene Time Warp (AddTimeWarp) on a keyed cube.",
    ["Key/Scene Time Warp/Add Scene Time Warp"], '''c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
mel.eval("AddTimeWarp")
out_en = cmds.getAttr("time1.enableTimewarp")
out_curve = cmds.listConnections("time1.timewarpIn_Raw") or cmds.listConnections("time1", type="animCurve")
''', mel=True)
add("ky_delete_time_warp", "Key > Scene Time Warp > Delete Scene Time Warp (DeleteTimeWarp) after adding one.",
    ["Key/Scene Time Warp/Delete Scene Time Warp"], '''c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
mel.eval("AddTimeWarp")
mel.eval("DeleteTimeWarp")
out_en = cmds.getAttr("time1.enableTimewarp")
''', mel=True)

# --- Dynamics objects by type ------------------------------------------------------------------------------------------
PT = '''c = cmds.polyCube(n="box")[0]
pa = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="parts")[0]
'''
NP = '''c = cmds.polyCube(n="box")[0]
npa = cmds.nParticle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="nparts")[0]
'''
NC = '''c = cmds.polyCube(n="box")[0]
pl = cmds.polyPlane(n="cloth", sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("createNCloth 0")
cmds.select(c)
mel.eval("makeCollideNCloth")
'''
RBS = RB + 'cmds.select(a, b)\nmel.eval("CreateActiveRigidBody")\n'
SELQ = 'out_sel = sorted(cmds.ls(sl=True))\n'
DELQ = 'out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))\n'
for slug, menu, setup, rt in (
        ("se_all_particles", "Select/All by Type/Particles", PT, "SelectAllParticles"),
        ("se_all_nparticles", "Select/All by Type/nParticles", NP, "SelectAllNParticles"),
        ("se_all_ncloths", "Select/All by Type/nCloths", NC, "SelectAllNCloths"),
        ("se_all_nrigids", "Select/All by Type/nRigids", NC, "SelectAllNRigids"),
        ("se_all_rigid_bodies", "Select/All by Type/Rigid Bodies", RBS, "SelectAllRigidBodies")):
    add(slug, "%s (%s)." % (menu.replace("/", " > "), rt), [menu], setup + 'cmds.select(clear=True)\nmel.eval("%s")\n' % rt + SELQ, mel=True)
for slug, menu, setup, rt in (
        ("ed_delete_all_particles", "Edit/Delete All by Type/Particles", PT, "DeleteAllParticles"),
        ("ed_delete_all_nparticles", "Edit/Delete All by Type/nParticles", NP, "DeleteAllNParticles"),
        ("ed_delete_all_ncloths", "Edit/Delete All by Type/nCloths", NC, "DeleteAllNCloths"),
        ("ed_delete_all_nrigids", "Edit/Delete All by Type/nRigids", NC, "DeleteAllNRigids"),
        ("ed_delete_all_rigid_bodies", "Edit/Delete All by Type/Rigid Bodies", RBS, "DeleteAllRigidBodies")):
    add(slug, "%s (%s)." % (menu.replace("/", " > "), rt), [menu], setup + 'mel.eval("%s")\n' % rt + DELQ + 'out_n = [len(cmds.ls(type=t)) for t in ("particle", "nParticle", "nCloth", "nRigid", "rigidBody")]\n', mel=True)
add("ed_delete_rigid_bodies", "Edit > Delete by Type > Rigid Bodies (DeleteRigidBodies) on one of two rigid-body cubes.",
    ["Edit/Delete by Type/Rigid Bodies"], RBS + 'cmds.select(b)\nmel.eval("DeleteRigidBodies")\nout_n = len(cmds.ls(type="rigidBody"))\n', mel=True)
add("fd_rigid_interpenetration", "Fields/Solvers > Set Rigid Body Interpenetration (SetRigidBodyInterpenetration) on two rigid bodies.",
    ["Fields/Solvers/Set Rigid Body Interpenetration"], RBS + 'cmds.select(a, b)\nmel.eval("SetRigidBodyInterpenetration")\nout_ign = sorted(cmds.getAttr(r + ".ignore") for r in cmds.ls(type="rigidBody"))\nout_c = cmds.ls(type="rigidConstraint")\n', mel=True, unverified=NOOP)
add("fd_create_rigid_solver", "Fields/Solvers > Create Rigid Body Solver (CreateRigidBodySolver: rigidSolver -create).",
    ["Fields/Solvers/Create Rigid Body Solver"], 'mel.eval("CreateRigidBodySolver")\nout_s = sorted(cmds.ls(type="rigidSolver"))\n', mel=True)
add("np_make_collide", "nParticles > Make Collide (nClothMakeCollide) on a selected cube: an nRigid and a nucleus.",
    ["nParticles/Make Collide"], 'c = cmds.polyCube(n="box")[0]\ncmds.select(c)\nmel.eval("nClothMakeCollide")\nout_r = cmds.ls(type="nRigid")\nout_nu = cmds.ls(type="nucleus")\n', mel=True)
add("np_soft_body", "nParticles > Soft Body (soft -convert, the menu's default: make soft) of a plane.",
    ["nParticles/Soft Body"], 'p = cmds.polyPlane(n="p", sx=2, sy=2)[0]\nout_s = cmds.soft(p, convert=True)\nout_kids = sorted(cmds.listRelatives(p, children=True))\n')
add("np_emit_from_object", "nParticles > Emit from Object (EmitFromObject, defaults) on a selected sphere.",
    ["nParticles/Emit from Object"], 's = cmds.polySphere(n="ball")[0]\ncmds.select(s)\nmel.eval("EmitFromObject")\nout_e = cmds.ls(type="pointEmitter")\nout_par = cmds.listRelatives(out_e[0], parent=True)\n', mel=True)
add("np_instancer", "nParticles > Instancer (particleInstancer) of a cube on three nParticles.",
    ["nParticles/Instancer"], NP + 'out_i = cmds.particleInstancer(npa, addObject=True, object=c)\nout_types = cmds.ls(type="instancer")\n')
add("np_fill_object", "nParticles > Fill Object (ParticleFill, defaults) of a cube.",
    ["nParticles/Fill Object"], 'c = cmds.polyCube(n="box")[0]\ncmds.select(c)\nmel.eval("ParticleFill")\nout_n = [cmds.particle(p, q=True, count=True) for p in cmds.ls(type="nParticle")]\n', mel=True)
add("fx_fire", "Effects > Fire (Fire, defaults) on a selected sphere: emitter, particles and fields.",
    ["Effects/Fire"], 's = cmds.polySphere(n="ball")[0]\ncmds.select(s)\nmel.eval("Fire")\nout_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(dag=True) if cmds.nodeType(n) in ("particle", "nParticle", "pointEmitter", "gravityField", "turbulenceField", "dragField")))\n', mel=True)


# headless mayapy can't record these (filled in after the first recording)
DROP = {"df_mirror_deformer_weights", "df_export_import_weights",   # copyDeformerWeights / deformerWeights reject a cluster
        "hs_hair_physical_shader", "hs_usd_preview_surface",          # node types unknown in mayapy (plug-ins not loaded)
        "df_prune_wire", "sk_bake_deformer",                          # no way to read the result / flags differ in 2027
        "tx_delete_texture_reference",
        "sh_reset_target"}                                            # which Maya Shapes item resets a target delta is unclear                                # no-op in mayapy whatever is selected


def main():
    start = 1600
    for i, (slug, desc, menu, body, mel, extra) in enumerate(SPECS):
        n = start + i
        if slug in DROP:
            continue
        name = "%d_%s.py" % (n, slug)
        parity = {"tol": extra.get("tol", {}), "skip": extra.get("skip", ["uvs"]), "menu": menu}
        for key in ("dump", "unverified", "limit"):
            if key in extra:
                parity[key] = extra[key]
        head = '"""%s"""\nPARITY = %r\n\nimport maya.cmds as cmds\n' % (desc, parity)
        if mel:
            head += "import maya.mel as mel\n"
        with open(os.path.join(OUT, name), "w") as f:
            f.write(head + "\n" + body)
    print(len(SPECS), "scenarios", start, "-", start + len(SPECS) - 1)


if __name__ == "__main__":
    main()
