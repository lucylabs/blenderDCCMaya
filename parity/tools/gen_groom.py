"""Generate the XGen / Interactive Groom / Bifrost parity scenarios (4000-4099, tag groom) into parity/scenarios/.

Interactive Groom (4000-4049): ``xgmCreateSplineDescription`` (Generate > Create Interactive Groom Splines: the menu's
options window runs this command; ``-name`` is required), ``xgmSplineQuery``, ``xgmRebuildSplineDescription``,
``xgmSplineBaseDensityScaleChangeCmd``, the modifier nodes added the way the Interactive Groom Editor / Node Editor
does it (``createNode xgmModifier<Type>``, inserted between the stack's top node and the shape's ``inSplineData``;
Autodesk docs: "add modifiers using the Interactive Groom Editor or by creating the modifier nodes in the Node
Editor"), Generate > Convert Interactive Groom to Polygons (``xgmSplineGeometryConvert``), curves -> splines
(``xgmCurveToSpline``) and Generate > Cache > Export Cache (``xgmSplineCache -export``) read back as NURBS curves.
The opt-in "xgen" dump (parity/xgen_dump.py) records spline count, every spline's CVs, history, node values and the
shape's width attributes.

Legacy XGen (4050-4069): collections / descriptions through Maya's public XGen Python API (``xgenm``):
createDescription, palettes / descriptions / objects, getAttr / setAttr, addFXModule, exportPalette (.xgen),
deleteDescription. Each sets ``xgenm.setProjectPath`` to files/b40/xgproj/ first (XGen writes folders under the
project; never the user's ~/maya default project).

Bifrost (4080-4089): Bifrost, Bifrost Fluids and BOSS are not installed in this Maya 2027.3 (no bifrostGraph /
bifrostvisplugin / Boss on MAYA_PLUG_IN_PATH; ``/usr/autodesk/modules/maya`` has no bifrost module). The rows are
written ahead (``unverified`` + ``todo``) so they can be recorded once Bifrost is installed.
"""
import os

ROOT = "/DATA/lucylabs/experiments/BlenderDCC"
OUT = ROOT + "/parity/scenarios"
SPECS = []   # (number, slug, desc, menu, body, extra)

ROOTS = ("root placement: XGen's own seeded random generator (the kit spreads area x density splines with "
         "Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at "
         "0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are "
         "compared")
NOISE = ("XGen's own noise function (the kit's Noise modifier uses Blender's noise: different offsets per CV)")
BIF = ("Bifrost is not installed in this Maya 2027.3 (no bifrostGraph / Boss plug-in); record once it is installed")
BIF_TODO = "Bifrost graph evaluation (no Blender equivalent; Geometry Nodes stand-in not built)"


def add(n, slug, desc, menu, body, **extra):
    SPECS.append((n, slug, desc, menu, body, extra))


PLANE = "plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]\n"
IG = ('desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.04, length=2.0, cvCount=5, '
      'generatorSeed=1, createDefaultHair=True)\n')
Q = 'out_desc = desc\nout_count = cmds.xgmSplineQuery("groom_Shape", splineCount=True)\n'
CREATE = ["Generate/Create Interactive Groom Splines"]
EDITOR = ["Generate/Interactive Groom Editor"]


def mod(typ, sets="", var="mod", top="sculpt"):
    s = ('%s = cmds.createNode("%s")\n'
         'cmds.connectAttr("%s.outSplineData", %s + ".inSplineData")\n'
         'cmds.connectAttr(%s + ".outSplineData", "groom_Shape.inSplineData", force=True)\n' % (var, typ, top, var,
                                                                                               var))
    for attr, v in sets:
        s += 'cmds.setAttr(%s + ".%s", %r)\n' % (var, attr, v)
    return s


# --- create ------------------------------------------------------------------------------------------------------------
add(4000, "ig_create_default", "Generate > Create Interactive Groom Splines with the defaults (density 1 per cm2, "
    "length 1, width 1, 5 CVs) on a 10 x 10 plane: 100 splines straight along the normal.", CREATE,
    PLANE + 'desc = cmds.xgmCreateSplineDescription(plane, name="description1", createDefaultHair=True)\n'
    'out_desc = desc\nout_count = cmds.xgmSplineQuery("description1_Shape", splineCount=True)\n'
    'out_list = cmds.xgmSplineQuery(listSplineDescriptions=True)\n', limit=ROOTS)
add(4001, "ig_create_params", "Create Interactive Groom Splines: density 0.04, length 2, width 0.1, 5 CVs, seed 1 "
    "(4 splines on a 100 cm2 plane).", CREATE, PLANE + IG + Q, limit=ROOTS)
add(4002, "ig_create_seed", "Create Interactive Groom Splines: density 0.5, seed 7, length 1.5, 6 CVs.", CREATE,
    PLANE + 'desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.5, length=1.5, cvCount=6, '
    'generatorSeed=7, createDefaultHair=True)\n' + Q, limit=ROOTS)
add(4003, "ig_density_rounding", "Spline count = world area x density, rounded: 3 x 7 plane at density 0.33 "
    "(6.93 -> 7).", CREATE,
    'plane = cmds.polyPlane(w=3, h=7, sx=2, sy=2)[0]\n'
    'desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.33, length=1.0, cvCount=4, '
    'generatorSeed=1, createDefaultHair=True)\n' + Q, limit=ROOTS)
add(4004, "ig_sphere", "Create Interactive Groom Splines on a sphere (radius 2, density 2, length 0.5, 4 CVs): "
    "splines along the interpolated vertex normals.", CREATE,
    'plane = cmds.polySphere(r=2)[0]\n'
    'desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=2.0, length=0.5, cvCount=4, '
    'generatorSeed=1, createDefaultHair=True)\n' + Q, limit=ROOTS)
add(4005, "ig_no_hair", "xgmCreateSplineDescription without -createDefaultHair: an empty description (0 splines) "
    "with its base / scale / sculpt nodes.", CREATE,
    PLANE + 'desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=1.0, length=2.0)\n' + Q)
add(4006, "ig_cvcount10", "Create Interactive Groom Splines with 10 CVs and length 3 (one spline: density 0.01 on "
    "100 cm2).", CREATE,
    PLANE + 'desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.01, length=3.0, cvCount=10, '
    'generatorSeed=1, createDefaultHair=True)\n' + Q, limit=ROOTS)
add(4007, "ig_transformed_mesh", "Create Interactive Groom Splines on a moved, rotated (30 X) and scaled (2 X) plane: "
    "count from the world area (200 cm2), splines in world space, the description's transform stays at the "
    "origin.", CREATE,
    PLANE + 'cmds.move(1, 2, 3, plane)\ncmds.rotate(30, 0, 0, plane)\ncmds.scale(2, 1, 1, plane)\n' + IG + Q,
    limit=ROOTS)
add(4008, "ig_two_descriptions", "Two descriptions named \"groom\": the second becomes groom1 (groom1_base, scale1, "
    "sculpt1, hairPhysicalShader2).", CREATE,
    PLANE + IG + 'desc2 = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.02, length=1.0, '
    'cvCount=4, generatorSeed=2, createDefaultHair=True)\n' + Q +
    'out_desc2 = desc2\nout_list = cmds.xgmSplineQuery(listSplineDescriptions=True)\n'
    'out_sel = cmds.xgmSplineQuery(listSelectedSplineDescriptions=True)\n', limit=ROOTS)
add(4009, "ig_query", "xgmSplineQuery: -isSplineDescription (description / mesh), -listBoundMeshes, "
    "-listSplineDescriptions, -listSelectedSplineDescriptions, -splineCount.", CREATE,
    PLANE + IG + Q + 'out_is = cmds.xgmSplineQuery("groom_Shape", isSplineDescription=True)\n'
    'out_is_mesh = cmds.xgmSplineQuery(plane, isSplineDescription=True)\n'
    'out_bound = cmds.xgmSplineQuery("groom_Shape", listBoundMeshes=True)\n'
    'out_list = cmds.xgmSplineQuery(listSplineDescriptions=True)\n'
    'cmds.select(clear=True)\nout_sel_none = cmds.xgmSplineQuery(listSelectedSplineDescriptions=True)\n'
    'cmds.select("groom")\nout_sel = cmds.xgmSplineQuery(listSelectedSplineDescriptions=True)\n', limit=ROOTS)
add(4010, "ig_rebuild_cv8", "Interactive Groom Editor > Rebuild (xgmRebuildSplineDescription -cvCount 8): every "
    "spline resampled to 8 CVs.", EDITOR,
    PLANE + IG + 'cmds.xgmRebuildSplineDescription("groom_Shape", cvCount=8)\n' + Q, limit=ROOTS)
add(4011, "ig_rebuild_global_4", "xgmRebuildSplineDescription -cvCount 4 -cvMode global (Maya 2027: unitLength "
    "\"is not supported yet\"; fewer than 4 CVs is refused).", EDITOR,
    PLANE + IG + 'cmds.xgmRebuildSplineDescription("groom_Shape", cvCount=4, cvMode="global")\n' + Q,
    limit=ROOTS)
add(4012, "ig_density_scale", "Base density scale (xgmSplineBaseDensityScaleChangeCmd -value 2): twice the "
    "splines.", EDITOR,
    PLANE + IG + 'cmds.xgmSplineBaseDensityScaleChangeCmd("groom_base", value=2.0)\n' + Q, limit=ROOTS)
add(4013, "ig_width", "Create Interactive Groom Splines -width 0.3 -widthScale 2: the base's initWidth and the "
    "shape's width.", CREATE,
    PLANE + 'desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.04, length=2.0, width=0.3, '
    'widthScale=2.0, cvCount=5, generatorSeed=1, createDefaultHair=True)\n' + Q +
    'out_width = cmds.getAttr("groom_Shape.width")\nout_init_width = cmds.getAttr("groom_base.initWidth")\n'
    'out_init_length = cmds.getAttr("groom_base.initLength")\n', limit=ROOTS)
add(4014, "ig_delete", "Delete a description: its base / scale / sculpt nodes go, the hair shader stays.", CREATE,
    PLANE + IG + 'cmds.delete("groom")\nout_bases = cmds.ls(type="xgmSplineBase")\n'
    'out_mods = cmds.ls(type=["xgmModifierScale", "xgmModifierSculpt"])\n'
    'out_list = cmds.xgmSplineQuery(listSplineDescriptions=True)\n'
    'out_shaders = cmds.ls(type="hairPhysicalShader")\n')
add(4015, "ig_base_attrs_baked", "setAttr of the base's initLength / cvCount / generatorSeed after creation: the "
    "splines are baked at creation and don't change.", EDITOR,
    PLANE + IG + 'cmds.setAttr("groom_base.initLength", 3.0)\ncmds.setAttr("groom_base.cvCount", 7)\n'
    'cmds.setAttr("groom_base.generatorSeed", 5)\n' + Q, limit=ROOTS)

# --- modifiers ---------------------------------------------------------------------------------------------------------
add(4016, "ig_mod_scale", "Scale modifier (the default stack's scale node) scale 0.5: half-length splines.", EDITOR,
    PLANE + IG + 'cmds.setAttr("scale.scale", 0.5)\n' + Q, limit=ROOTS)
add(4017, "ig_mod_scale_mask", "Scale modifier mask 0.5 (scale 1).", EDITOR,
    PLANE + IG + 'cmds.setAttr("scale.mask", 0.5)\n' + Q, limit=ROOTS)
add(4018, "ig_mod_scale_mask_scale", "Scale modifier mask 0.5, scale 0.5.", EDITOR,
    PLANE + IG + 'cmds.setAttr("scale.mask", 0.5)\ncmds.setAttr("scale.scale", 0.5)\n' + Q, limit=ROOTS)
add(4019, "ig_mod_cut_amount", "Cut modifier (xgmModifierCut, Amount mode) amount 0.5: 0.5 cm off every tip, CVs "
    "redistributed.", EDITOR, PLANE + IG + mod("xgmModifierCut", [("amount", 0.5)]) + Q, limit=ROOTS)
add(4020, "ig_mod_cut_percentage", "Cut modifier Percentage mode, 50 %.", EDITOR,
    PLANE + IG + mod("xgmModifierCut", [("cutMode", 1), ("percentage", 50.0)]) + Q, limit=ROOTS)
add(4021, "ig_mod_cut_default_percentage", "Cut modifier Percentage mode with the default 10 %.", EDITOR,
    PLANE + IG + mod("xgmModifierCut", [("cutMode", 1)]) + Q, limit=ROOTS)
add(4022, "ig_mod_cut_no_redistribute", "Cut modifier amount 0.5 with Redistribute CVs off: CVs past the cut sit on "
    "the cut point.", EDITOR,
    PLANE + IG + mod("xgmModifierCut", [("amount", 0.5), ("redistributingCV", False)]) + Q, limit=ROOTS)
add(4023, "ig_mod_cut_min_remain", "Cut modifier amount 1.9 with Min Remain Length 0.5.", EDITOR,
    PLANE + IG + mod("xgmModifierCut", [("amount", 1.9), ("minRemainLength", 0.5)]) + Q, limit=ROOTS)
add(4024, "ig_mod_cut_all", "Cut modifier amount 3 on 2 cm splines: zero-length splines at the roots.", EDITOR,
    PLANE + IG + mod("xgmModifierCut", [("amount", 3.0)]) + Q, limit=ROOTS)
add(4025, "ig_mod_cut_default", "Cut modifier with its defaults (Amount mode, amount 0): no change.", EDITOR,
    PLANE + IG + mod("xgmModifierCut") + Q, limit=ROOTS)
add(4026, "ig_mod_displacement", "Displacement modifier displacement 1: splines moved 1 cm along the surface "
    "normal.", EDITOR, PLANE + IG + mod("xgmModifierDisplacement", [("displacement", 1.0)]) + Q, limit=ROOTS)
add(4027, "ig_mod_displacement_offset_scale", "Displacement modifier displacement 0.25, offset 0.5, scale 2.",
    EDITOR, PLANE + IG + mod("xgmModifierDisplacement", [("displacement", 0.25), ("offset", 0.5), ("scale", 2.0)])
    + Q, limit=ROOTS)
add(4028, "ig_mod_displacement_base", "Displacement modifier base 1.", EDITOR,
    PLANE + IG + mod("xgmModifierDisplacement", [("base", 1.0)]) + Q, limit=ROOTS,
    todo="Displacement base: Maya moves the roots by (-1, -2, -1) on a +Y plane; rule not identified")
add(4029, "ig_mod_noise", "Noise modifier with its defaults (frequency 1, magnitude 1).", EDITOR,
    PLANE + IG + mod("xgmModifierNoise") + Q, limit=ROOTS + "; " + NOISE)
add(4030, "ig_mod_noise_params", "Noise modifier frequency 2, magnitude 0.3, correlation 0.5.", EDITOR,
    PLANE + IG + mod("xgmModifierNoise", [("frequency", 2.0), ("magnitude", 0.3), ("correlation", 0.5)]) + Q,
    limit=ROOTS + "; " + NOISE)
add(4031, "ig_mod_noise_muted", "Noise modifier muted: no change.", EDITOR,
    PLANE + IG + mod("xgmModifierNoise", [("mute", True)]) + Q, limit=ROOTS)
add(4032, "ig_mod_clump", "Clump modifier with its defaults (no clump map generated headless: no change).", EDITOR,
    PLANE + IG + mod("xgmModifierClump") + Q, limit=ROOTS)
add(4033, "ig_mod_collision", "Collision modifier with no collider: no change.", EDITOR,
    PLANE + IG + mod("xgmModifierCollision") + Q, limit=ROOTS)
add(4034, "ig_mod_linear_wire", "Linear Wire modifier with no wires: no change.", EDITOR,
    PLANE + IG + mod("xgmModifierLinearWire") + Q, limit=ROOTS)
add(4035, "ig_mod_guide", "Guide modifier with no guides: no change.", EDITOR,
    PLANE + IG + mod("xgmModifierGuide") + Q, limit=ROOTS)
add(4036, "ig_mod_stack", "Cut (amount 0.5) then Scale 0.5 on top of the default stack: order matters (2 -> 1.5 -> "
    "0.75).", EDITOR,
    PLANE + IG + mod("xgmModifierCut", [("amount", 0.5)], var="cut") +
    mod("xgmModifierScale", [("scale", 0.5)], var="sc", top="xgmModifierCut1") + Q, limit=ROOTS)
add(4037, "ig_mod_scale_muted", "The stack's scale node at 0.5, muted: no change.", EDITOR,
    PLANE + IG + 'cmds.setAttr("scale.scale", 0.5)\ncmds.setAttr("scale.mute", True)\n' + Q, limit=ROOTS)
add(4038, "ig_mod_displacement_sphere", "Displacement 0.5 on a sphere groom: along each root's normal.", EDITOR,
    'plane = cmds.polySphere(r=2)[0]\n'
    'desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.5, length=0.5, cvCount=4, '
    'generatorSeed=1, createDefaultHair=True)\n' + mod("xgmModifierDisplacement", [("displacement", 0.5)]) + Q,
    limit=ROOTS)

# --- conversions -------------------------------------------------------------------------------------------------------
NOJ = "createGuideJoints=False, createStripJoints=False, autoBindSkin=False"
add(4039, "ig_to_polygons", "Generate > Convert Interactive Groom to Polygons (xgmSplineGeometryConvert, no joints): "
    "one combined card mesh, 2 vertices per CV.", ["Generate/Convert Interactive Groom to Polygons..."],
    PLANE + IG + 'cmds.select("groom")\ncmds.xgmSplineGeometryConvert("groom_Shape", %s)\n' % NOJ + Q +
    'out_meshes = sorted(cmds.ls(type="mesh"))\n'
    'out_counts = [cmds.polyEvaluate(m, vertex=True, face=True) for m in out_meshes]\n', skip=["uvs", "points"],
    limit=ROOTS + "; card orientation faces the current view's camera (none headless)")
add(4040, "ig_to_polygons_separate", "Convert Interactive Groom to Polygons with Combine Mesh off: one card mesh per "
    "spline.", ["Generate/Convert Interactive Groom to Polygons..."],
    PLANE + IG + 'cmds.select("groom")\ncmds.xgmSplineGeometryConvert("groom_Shape", combineMesh=False, %s)\n' % NOJ
    + Q + 'out_meshes = sorted(cmds.ls(type="mesh"))\n'
    'out_counts = [cmds.polyEvaluate(m, vertex=True, face=True) for m in out_meshes]\n', skip=["uvs", "points"],
    limit=ROOTS + "; card orientation faces the current view's camera (none headless)")
add(4041, "ig_to_polygons_joints", "Convert Interactive Groom to Polygons with its defaults: card mesh plus guide / "
    "strip joints bound to it.", ["Generate/Convert Interactive Groom to Polygons..."],
    PLANE + IG + 'cmds.select("groom")\ncmds.xgmSplineGeometryConvert("groom_Shape")\n' + Q +
    'out_joints = len(cmds.ls(type="joint"))\nout_skins = cmds.ls(type="skinCluster")\n', skip=["uvs", "points"],
    limit=ROOTS, todo="the joints and skin binding of Convert to Polygons")
CURVES = ('c1 = cmds.curve(p=[(1, 0, 1), (1, 1, 1), (1.5, 2, 1), (2, 3, 1)], d=3)\n'
          'c2 = cmds.curve(p=[(-2, 0, -2), (-2, 1, -2.5), (-2, 2, -3)], d=1)\n')
C2S = ('c2s = cmds.createNode("xgmCurveToSpline")\n'
       'cmds.connectAttr(cmds.listRelatives(c1, shapes=True)[0] + ".worldSpace[0]", c2s + ".inputCurves[0]")\n'
       'cmds.connectAttr(cmds.listRelatives(c2, shapes=True)[0] + ".worldSpace[0]", c2s + ".inputCurves[1]")\n'
       'cmds.connectAttr("groom_base.outMeshData", c2s + ".inMeshData")\n'
       'cmds.connectAttr("sculpt.outSplineData", c2s + ".inSplineData")\n'
       'cmds.connectAttr(c2s + ".outSplineData", "groom_Shape.inSplineData", force=True)\n')
add(4042, "ig_curves_to_splines", "Interactive Groom Editor > Curve to Spline modifier (xgmCurveToSpline) fed by a "
    "cubic and a linear NURBS curve: the description's splines become the curves.", EDITOR,
    PLANE + CURVES + 'desc = cmds.xgmCreateSplineDescription(plane, name="groom", cvCount=5)\n' + C2S + Q,
    todo="root snapping of Curve to Spline (Maya moves a root 0.0034 cm towards the plane's centre)")
add(4043, "ig_curves_to_splines_replace", "Curve to Spline on a description that already has splines: the curves "
    "replace them; alignToNormal off.", EDITOR,
    PLANE + 'c1 = cmds.curve(p=[(0, 0, 0), (0, 1, 0.5), (0.5, 2, 1), (1, 3, 1), (1.5, 3.5, 1), (2, 4, 1)], d=3)\n'
    'c2 = cmds.curve(p=[(3, 0, 3), (3, 1, 3), (3, 2, 3), (3, 3, 3)], d=3)\n' + IG + C2S +
    'cmds.setAttr(c2s + ".alignToNormal", False)\n' + Q,
    todo="root snapping of Curve to Spline")
add(4044, "ig_cache_to_curves", "Generate > Cache > Export Cache (xgmSplineCache -export, Alembic) read back with "
    "AbcImport: the splines as NURBS curves (splines-to-curves export).", ["Generate/Cache/Export Cache"],
    PLANE + IG + 'import os\nimport tempfile\npath = os.path.join(tempfile.mkdtemp(), "ig_cache_to_curves.abc")\n'
    'cmds.select("groom")\ncmds.loadPlugin("AbcImport", quiet=True)\n'
    'cmds.xgmSplineCache(export=True, j=[\'-file %s -df "ogawa" -fr 1 1 -step 1 -wfw -obj groom\' % path])\n'
    'cmds.delete("groom")\ncmds.AbcImport(path)\n' +
    'out_curves = len(cmds.ls(type="nurbsCurve"))\n', dump=["nurbs"], limit=ROOTS,
    todo="xgmSplineCache -export / AbcImport of the spline groups")

# --- legacy XGen -------------------------------------------------------------------------------------------------------
XG = ('import os\nimport xgenm as xg\n'
      'xg.setProjectPath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "files", "b40", "xgproj") '
      '+ "/")\n'
      'plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2, n="skin")[0]\ncmds.select(plane)\n')
XQ = ('out_palettes = list(xg.palettes())\nout_descs = list(xg.descriptions("collection1"))\n'
      'out_objects = {d: list(xg.objects("collection1", d)) for d in out_descs}\n'
      'out_attrs = {d: {o: {a: xg.getAttr(a, "collection1", d, o) for a in xg.allAttrs("collection1", d, o)} '
      'for o in out_objects[d]} for d in out_descs}\n'
      'out_desc_attrs = {d: {a: xg.getAttr(a, "collection1", d) for a in xg.allAttrs("collection1", d)} '
      'for d in out_descs}\n'
      'out_nodes = sorted([n, cmds.nodeType(n)] for n in cmds.ls(type=["xgmPalette", "xgmDescription"]))\n')
LEG = ["Generate/Create Description..."]
LTODO = None    # the kit's xgenm stand-in (command_line/xgenm_api.py) matches these rows
add(4050, "xg_create_spline_random", "Generate > Create Description: Splines, Random placement, Placing and shaping "
    "guides (xgenm.createDescription collection1 / description1 / Spline / Random / Renderman / Guides).", LEG,
    XG + 'out_desc = xg.createDescription("collection1", "description1", "Spline", "Random", "Renderman", "Guides")\n'
    + XQ, todo=LTODO)
add(4051, "xg_create_card_uniform", "Create Description: Cards, Uniform placement.", LEG,
    XG + 'out_desc = xg.createDescription("collection1", "cards1", "Card", "Uniform", "Renderman", "Guides")\n' + XQ,
    todo=LTODO)
add(4052, "xg_create_sphere", "Create Description: Spheres, Random placement.", LEG,
    XG + 'out_desc = xg.createDescription("collection1", "spheres1", "Sphere", "Random", "Renderman", "Guides")\n'
    + XQ, todo=LTODO)
add(4053, "xg_create_archive", "Create Description: Archives, Uniform placement.", LEG,
    XG + 'out_desc = xg.createDescription("collection1", "archives1", "Archive", "Uniform", "Renderman", '
    '"Guides")\n' + XQ, todo=LTODO)
add(4054, "xg_set_attr", "XGen Editor: Primitive length 2.5, Generator density 5 (xgenm.setAttr / getAttr).", LEG,
    XG + 'xg.createDescription("collection1", "description1", "Spline", "Random", "Renderman", "Guides")\n'
    'out_set = [xg.setAttr("length", "2.5", "collection1", "description1", "SplinePrimitive"),\n'
    '           xg.setAttr("density", "5.0", "collection1", "description1", "RandomGenerator")]\n' + XQ,
    todo=LTODO)
add(4055, "xg_fx_modules", "XGen Editor > Modifiers: add Noise, Clumping, Cut and Coil modules "
    "(xgenm.addFXModule).", LEG,
    XG + 'xg.createDescription("collection1", "description1", "Spline", "Random", "Renderman", "Guides")\n'
    'out_added = [xg.addFXModule("collection1", "description1", t) for t in ("NoiseFXModule", "ClumpingFXModule", '
    '"CutFXModule", "CoilFXModule")]\n'
    'out_fx = list(xg.fxModules("collection1", "description1"))\n'
    'out_fx_types = [xg.fxModuleType("collection1", "description1", m) for m in out_fx]\n' + XQ, todo=LTODO)
add(4056, "xg_two_descriptions", "Two descriptions in one collection (spline + card).", LEG,
    XG + 'xg.createDescription("collection1", "description1", "Spline", "Random", "Renderman", "Guides")\n'
    'cmds.select(plane)\n'
    'xg.createDescription("collection1", "description2", "Card", "Uniform", "Renderman", "Guides")\n' + XQ,
    todo=LTODO)
add(4057, "xg_export_palette", "Generate > Export Collections (xgenm.exportPalette): the .xgen file's sections and "
    "attributes (header, dates and paths left out).", ["Generate/Export Collections or Descriptions..."],
    XG + 'xg.createDescription("collection1", "description1", "Spline", "Random", "Renderman", "Guides")\n'
    'import tempfile\npath = os.path.join(tempfile.mkdtemp(), "xg_export_palette.xgen")\n'
    'xg.exportPalette("collection1", path)\n'
    'out_sections = []\n'
    'for line in open(path).read().splitlines():\n'
    '    if line and not line.startswith(("#", "\\t", " ")):\n'
    '        out_sections.append(line.split()[0])\n'
    'out_keys = sorted(set(line.split()[0] for line in open(path).read().splitlines() if line.startswith("\\t") '
    'and line.split() and "Path" not in line))\n', todo=LTODO)
add(4058, "xg_delete_description", "XGen Editor > Delete Description (xgenm.deleteDescription): the collection "
    "stays.", LEG,
    XG + 'xg.createDescription("collection1", "description1", "Spline", "Random", "Renderman", "Guides")\n'
    'out_deleted = xg.deleteDescription("collection1", "description1")\n'
    'out_palettes = list(xg.palettes())\nout_descs = list(xg.descriptions("collection1"))\n'
    'out_nodes = sorted([n, cmds.nodeType(n)] for n in cmds.ls(type=["xgmPalette", "xgmDescription"]))\n',
    todo=LTODO)

# --- Bifrost (not installed) -------------------------------------------------------------------------------------------
add(4080, "bif_graph_create", "Create > Bifrost Graph: an empty bifrostGraphShape under bifrostGraph1.",
    ["Create/Bifrost Graph"],
    'cmds.loadPlugin("bifrostGraph")\nshape = cmds.createNode("bifrostGraphShape")\n'
    'out_shape = shape\nout_parent = cmds.listRelatives(shape, parent=True)\n', unverified=BIF, todo=BIF_TODO)
add(4081, "bif_scatter_points", "Bifrost Graph: scatter_points on a mesh with a fixed seed (point count).",
    ["Create/Bifrost Graph"],
    'cmds.loadPlugin("bifrostGraph")\nplane = cmds.polyPlane(w=10, h=10)[0]\n'
    'shape = cmds.createNode("bifrostGraphShape")\n'
    'cmds.vnnCompound(shape, "/", addNode="BifrostGraph,Core::Sampling,scatter_points")\n'
    'out_nodes = cmds.vnnCompound(shape, "/", listNodes=True)\n', unverified=BIF, todo=BIF_TODO)
add(4082, "bif_volume_to_mesh", "Bifrost Graph: mesh_to_volume then volume_to_mesh of a cube.",
    ["Create/Bifrost Graph"],
    'cmds.loadPlugin("bifrostGraph")\ncube = cmds.polyCube()[0]\nshape = cmds.createNode("bifrostGraphShape")\n'
    'cmds.vnnCompound(shape, "/", addNode="BifrostGraph,Modeling::Converters,mesh_to_volume")\n'
    'cmds.vnnCompound(shape, "/", addNode="BifrostGraph,Modeling::Converters,volume_to_mesh")\n'
    'out_nodes = cmds.vnnCompound(shape, "/", listNodes=True)\n', unverified=BIF, todo=BIF_TODO)
add(4083, "boss_ocean", "Bifrost > Boss > Create Boss Ocean (BOSS spectral wave on a plane).", ["Boss/Create Ocean"],
    'cmds.loadPlugin("Boss")\nplane = cmds.polyPlane(w=100, h=100, sx=50, sy=50)[0]\n'
    'wave = cmds.createNode("BossSpectralWave")\nout_wave = wave\n', unverified=BIF,
    todo="BOSS ocean: map to Blender's Ocean modifier")


def main():
    for n, slug, desc, menu, body, extra in SPECS:
        name = "%d_%s.py" % (n, slug)
        parity = {"tol": extra.get("tol", {}), "skip": extra.get("skip", ["uvs"]), "menu": menu,
                  "dump": extra.get("dump", []) + ["xgen"]}
        for key in ("unverified", "limit", "todo"):     # (a None value: no key)
            if extra.get(key):
                parity[key] = extra[key]
        head = '"""%s"""\nPARITY = %r\n\nimport maya.cmds as cmds\n' % (desc, parity)
        with open(os.path.join(OUT, name), "w") as f:
            f.write(head + "\n" + body)
    print(len(SPECS), "scenarios")


if __name__ == "__main__":
    main()
