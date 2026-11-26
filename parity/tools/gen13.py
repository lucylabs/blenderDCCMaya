"""Generate batch-13 parity scenarios (2000+) into parity/scenarios/.

Untested Maya menu items (master/page/data.json) that a script can exercise, plus non-default option variants
("ov13_" rows) of everyday Mesh / Edit Mesh / Skeleton / Skin / Deform / Constrain / Key / UV commands. A menu item
runs its runtime command (maya.mel) or the command the menu item runs, with Maya's menu defaults; rows whose runtime
command acts on UI state (likely a headless no-op) are marked ``unverified`` for a GUI recording (gui_record.py)."""
import os

OUT = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
GUI = "the runtime command acts on UI state (%s): record in GUI Maya (gui_record.py)"
SPECS = []   # (slug, desc, menu, body, mel, extra)


def add(slug, desc, menu, body, mel=False, **extra):
    SPECS.append((slug, desc, menu, body, mel, extra))


TMP = "/tmp/claude-1000/parity13"
CUBE = 'b = cmds.polyCube(n="box")[0]\nshp = cmds.listRelatives(b, shapes=True)[0]\n'
TOPT = 'out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))\n'

# --- File: scenes and projects ------------------------------------------------------------------------------------------
FILE_HEAD = 'import os\nD = "%s"\nos.makedirs(D, exist_ok=True)\n' % TMP
add("fi_new_scene", "File > New Scene (file -new -force) after making two cubes: an empty scene.",
    ["File/New Scene"], 'cmds.polyCube(n="box")\ncmds.polySphere(n="ball")\nout_r = cmds.file(new=True, force=True)\n' + TOPT +
    'out_mod = cmds.file(q=True, modified=True)\n')
add("fi_save_scene_as", "File > Save Scene As (file -rename, file -save -type mayaAscii): the scene's new short name.",
    ["File/Save Scene As..."], FILE_HEAD + 'cmds.polyCube(n="box")\ncmds.file(rename=os.path.join(D, "fi_save_as.ma"))\n'
    'cmds.file(save=True, type="mayaAscii", force=True)\nout_name = os.path.splitext(cmds.file(q=True, shortName=True, sceneName=True))[0]\n'
    'out_mod = cmds.file(q=True, modified=True)\n')
add("fi_save_scene", "File > Save Scene (file -save) of a named scene after a change: no unsaved changes left.",
    ["File/Save Scene"], FILE_HEAD + 'b = cmds.polyCube(n="box")[0]\ncmds.file(rename=os.path.join(D, "fi_save.ma"))\n'
    'cmds.file(save=True, type="mayaAscii", force=True)\ncmds.move(2, 0, 0, b)\nout_before = cmds.file(q=True, modified=True)\n'
    'cmds.file(save=True, force=True)\nout_after = cmds.file(q=True, modified=True)\n')
add("fi_open_scene", "File > Open Scene (file -open -force) of a saved scene after File > New: its objects are back.",
    ["File/Open Scene..."], FILE_HEAD + 'b = cmds.polyCube(n="box")[0]\ncmds.move(1, 2, 3, b)\ncmds.file(rename=os.path.join(D, "fi_open.ma"))\n'
    'p = cmds.file(save=True, type="mayaAscii", force=True)\ncmds.file(new=True, force=True)\ncmds.file(p, open=True, force=True)\n'
    + TOPT + 'out_tr = cmds.getAttr("box.translate")\nout_name = os.path.splitext(cmds.file(q=True, shortName=True, sceneName=True))[0]\n')
add("fi_set_project", "File > Set Project (workspace -openWorkspace) on a new project folder: the workspace root.",
    ["File/Set Project..."], FILE_HEAD + 'P = os.path.join(D, "proj_a")\nos.makedirs(P, exist_ok=True)\n'
    'old = cmds.workspace(q=True, rootDirectory=True)\ncmds.workspace(P, newWorkspace=True)\ncmds.workspace(saveWorkspace=True)\n'
    'cmds.workspace(P, openWorkspace=True)\nout_rd = cmds.workspace(q=True, rootDirectory=True).rstrip("/").rsplit("/", 1)[-1]\n'
    'cmds.workspace(old, openWorkspace=True)\n')
add("fi_project_window", "File > Project Window (workspace -fileRule) setting the images and scenes folders of the project.",
    ["File/Project Window"], FILE_HEAD + 'P = os.path.join(D, "proj_b")\nos.makedirs(P, exist_ok=True)\n'
    'old = cmds.workspace(q=True, rootDirectory=True)\ncmds.workspace(P, newWorkspace=True)\ncmds.workspace(P, openWorkspace=True)\n'
    'cmds.workspace(fileRule=["images", "renders"])\ncmds.workspace(fileRule=["scene", "maya_scenes"])\n'
    'out_img = cmds.workspace(fileRuleEntry="images")\nout_scn = cmds.workspace(fileRuleEntry="scene")\n'
    'cmds.workspace(old, openWorkspace=True)\n')

# --- Edit / Modify ------------------------------------------------------------------------------------------------------
add("ed_delete_all_sounds", "Edit > Delete All by Type > Sounds (DeleteAllSounds) with two audio nodes.",
    ["Edit/Delete All by Type/Sounds"], 'cmds.createNode("audio", n="snd1")\ncmds.createNode("audio", n="snd2")\n'
    'cmds.polyCube(n="box")\nmel.eval("DeleteAllSounds")\nout_a = cmds.ls(type="audio")\n' + TOPT, mel=True)
add("ed_transfer_attribute_values", "Edit > Transfer Attribute Values (TransferAttributeValues): from the first selected cube to the second.",
    ["Edit/Transfer Attribute Values"], 'a = cmds.polyCube(n="src")[0]\nb = cmds.polyCube(n="dst")[0]\ncmds.move(1, 2, 3, a)\n'
    'cmds.rotate(10, 20, 30, a)\ncmds.addAttr(a, ln="speed", at="double", k=True)\ncmds.setAttr(a + ".speed", 4.5)\n'
    'cmds.select(a, b)\nmel.eval("TransferAttributeValues")\nout_t = cmds.getAttr(b + ".translate")\nout_r = cmds.getAttr(b + ".rotate")\n', mel=True)
EVAL = (("Particles", "Particles", 'n = cmds.particle(p=[(0, 0, 0), (1, 0, 0)], n="pt")[1]\n'),
        ("RigidBodies", "Rigid Bodies", 'b = cmds.polyCube(n="box")[0]\nn = cmds.rigidBody(b, active=True, n="rb1")\n'),
        ("Snapshots", "Snapshots", 'b = cmds.polyCube(n="box")[0]\ncmds.setKeyframe(b, at="tx", t=1, v=0)\n'
         'cmds.setKeyframe(b, at="tx", t=5, v=4)\nn = cmds.snapshot(b, startTime=1, endTime=5, increment=2, n="snap")[1]\n'),
        ("Fluids", "Fluids", 'mel.eval("create3DFluid 5 5 5 5 5 5")\nn = cmds.ls(type="fluidShape")[0]\n'))
for rt, item, body in EVAL:
    add("mo_evaluate_" + rt.lower(), "Modify > Evaluate Nodes > %s off (Disable%s), then on again (Enable%s): node state." % (item, rt, rt),
        ["Modify/Evaluate Nodes/" + item], body + 'mel.eval("Disable%s")\nout_off = cmds.getAttr(n + ".nodeState")\n'
        'mel.eval("Enable%s")\nout_on = cmds.getAttr(n + ".nodeState")\n' % (rt, rt), mel=True)
HIER = 'g = cmds.group(empty=True, n="grp")\na = cmds.polyCube(n="box")[0]\nc = cmds.polySphere(n="ball")[0]\ncmds.parent(a, c, g)\n'
add("mo_prefix_hierarchy", "Modify > Prefix Hierarchy Names (prefixHierarchy, prefix \"pfx_\") of a selected group.",
    ["Modify/Prefix Hierarchy Names..."], HIER + 'cmds.select(g)\nmel.eval(\'prefixHierarchy "pfx_"\')\n' + TOPT +
    'out_s = sorted(cmds.ls(shapes=True, type="mesh"))\n', mel=True)
add("mo_position_along_curve", "Modify > Snap Align Objects > Position Along Curve (PositionAlongCurve, defaults) of three cubes on a curve.",
    ["Modify/Snap Align Objects/Position Along Curve"], 'crv = cmds.curve(d=1, p=[(0, 0, 0), (10, 0, 0)], n="crv")\n'
    'objs = [cmds.polyCube(n="c%d" % i)[0] for i in range(3)]\ncmds.select(objs + [crv])\nmel.eval("PositionAlongCurve")\n'
    'out_t = [cmds.xform(o, q=True, ws=True, t=True) for o in objs]\n', mel=True)

# --- Deform -------------------------------------------------------------------------------------------------------------
add("df_hide_intermediate", "Deform > Hide Intermediate Objects (HideIntermediateObjects) after Display Intermediate Objects.",
    ["Deform/Hide Intermediate Objects"], 'b = cmds.polyCube(n="box")[0]\ncmds.nonLinear(b, type="bend")\ncmds.select(b)\n'
    'mel.eval("DisplayIntermediateObjects")\ncmds.select(b)\nmel.eval("HideIntermediateObjects")\n'
    'out_io = {s: cmds.getAttr(s + ".intermediateObject") for s in sorted(cmds.listRelatives(b, shapes=True))}\n', mel=True)
add("df_prune_sculpt", "Deform > Prune Membership > Sculpt (sculpt -e -prune) on a sphere's sculpt deformer.",
    ["Deform/Prune Membership/Sculpt"], 'b = cmds.polySphere(n="ball", sx=8, sy=6)[0]\nsc = cmds.sculpt(b, n="sc1")\n'
    'cmds.move(3, 0, 0, sc[1])\ncmds.sculpt(sc[0], e=True, prune=True)\ncmds.sculpt(sc[0], e=True, dropoffDistance=4)\ncmds.move(1.5, 0, 0, sc[1])\n')
add("df_prune_wire", "Deform > Prune Membership > Wire (wire -e -prune) on a plane deformed by a wire.",
    ["Deform/Prune Membership/Wire"], 'p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="p")[0]\n'
    'c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")\n'
    'w = cmds.wire(p, wire=c1, dropoffDistance=(0, 0.5), n="wire1")[0]\ncmds.wire(w, e=True, prune=True)\n'
    'cmds.wire(w, e=True, dropoffDistance=(0, 3))\ncmds.move(0, 1, 0, c1 + ".cv[1:2]", r=True)\n')
CLW = ('b = cmds.polyPlane(w=4, h=4, sx=4, sy=1, n="pl")[0]\nshp = cmds.listRelatives(b, shapes=True)[0]\n'
       'cl, hd = cmds.cluster(b, n="cl1")\ncmds.percent(cl, b + ".vtx[0:2]", b + ".vtx[5:7]", v=0.0)\n'
       'cmds.percent(cl, b + ".vtx[0]", b + ".vtx[5]", v=0.25)\n')
CLQ = 'out_w = [round(v, 4) for v in cmds.percent(cl, b + ".vtx[0:9]", q=True, v=True)]\n'
add("df_mirror_deformer_weights", "Deform > Mirror Deformer Weights (copyDeformerWeights -mirrorMode YZ) of a cluster painted on -X.",
    ["Deform/Mirror Deformer Weights"], CLW + 'cmds.copyDeformerWeights(ss=shp, ds=shp, sd=cl, dd=cl, mirrorMode="YZ")\n' + CLQ)
add("df_export_import_weights", "Deform > Export Weights / Import Weights (deformerWeights -export / -im) of a cluster, weights flooded in between.",
    ["Deform/Export Weights...", "Deform/Import Weights..."], FILE_HEAD + CLW +
    'cmds.deformerWeights("df13_cl.xml", export=True, deformer=cl, path=D)\ncmds.percent(cl, b + ".vtx[0:9]", v=1.0)\n'
    'cmds.deformerWeights("df13_cl.xml", im=True, deformer=cl, path=D)\n' + CLQ)
add("df_reset_target_delta", "Shape Editor > Shapes > Reset (blendShape -resetTargetDelta) of a blend shape target at weight 1.",
    ["Shape Editor/Shapes/Reset"], 'base = cmds.polyCube(n="base")[0]\nt = cmds.duplicate(base, n="tgt")[0]\n'
    'cmds.move(0, 1, 0, t + ".vtx[2:3]", r=True)\nbs = cmds.blendShape(t, base, n="bs1")[0]\ncmds.delete(t)\n'
    'cmds.setAttr(bs + ".weight[0]", 1)\ncmds.blendShape(bs, e=True, resetTargetDelta=(0, 0))\nout_p = cmds.pointPosition(base + ".vtx[2]")\n',
    dump=["blendshape"])

# --- Select: component masks, convert, quick select sets ------------------------------------------------------------------
MSK = CUBE + 'cmds.select(b)\nmel.eval("%s")\nout_hl = cmds.ls(hilite=True)\nout_pv = [cmds.selectType(q=True, %s=True) for _ in (0,)]\n'
for rt, item, flag in (("SelectVertexMask", "Vertex", "polymeshVertex"), ("SelectEdgeMask", "Edge", "polymeshEdge"),
                       ("SelectFacetMask", "Face", "polymeshFace"), ("SelectUVMask", "UV", "polymeshUV"),
                       ("SelectMeshUVShell", "UV Shell", "polymeshUV"),
                       ("SelectMultiComponentMask", "Multi-Component", "polymeshVertex")):
    menu = ["Select/Components/" + item]
    if item in ("Vertex", "Edge", "Face", "UV", "UV Shell"):
        menu.append("UV Editor/Select/Components/" + item)
    add("se_mask_" + item.lower().replace(" ", "_").replace("-", "_"), "Select > Components > %s (%s) on a selected cube: hilite and component mask." % (item, rt),
        menu, (MSK % (rt, flag)) + 'out_mode = cmds.selectMode(q=True, component=True)\ncmds.selectMode(object=True)\n', mel=True,
        unverified=GUI % "component selection mode, no hilite in headless mayapy")
add("se_object_component", "Select > Object/Component (SelectToggleMode) on a selected cube, twice.",
    ["Select/Object/Component"], CUBE + 'cmds.select(b)\nmel.eval("SelectToggleMode")\nout_c = cmds.selectMode(q=True, component=True)\n'
    'mel.eval("SelectToggleMode")\nout_o = cmds.selectMode(q=True, object=True)\ncmds.selectMode(object=True)\n', mel=True,
    unverified=GUI % "selection mode, unchanged in headless mayapy")
add("se_convert_face_path", "Select > Convert Selection > To Face Path (ConvertSelectionToFacePath) of two faces of a plane.",
    ["Select/Convert Selection/To Face Path", "UV Editor/Select/Convert Selection/To Face Path"],
    'p = cmds.polyPlane(w=5, h=5, sx=5, sy=5, n="pl")[0]\ncmds.select(p + ".f[0]", p + ".f[4]")\nmel.eval("ConvertSelectionToFacePath")\n'
    'out_sel = cmds.ls(sl=True, flatten=True)\n', mel=True)
add("se_quick_select_set", "Select > Quick Select Sets / Trax Editor > Create > Quick Select Set (sets -text gCharacterSet), then selecting it.",
    ["Select/Quick Select Sets", "Trax Editor/Create/Quick Select Set..."], 'a = cmds.polyCube(n="a")[0]\nc = cmds.polySphere(n="c")[0]\n'
    'cmds.polyCone(n="d")\nqs = cmds.sets(a, c, text="gCharacterSet", n="qs1")\nout_text = cmds.sets(qs, q=True, text=True)\n'
    'cmds.select(clear=True)\ncmds.select(qs)\nout_sel = sorted(cmds.ls(sl=True))\n')
UVSEL = 'p = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="pl")[0]\ncmds.select(p + ".map[0:2]")\n'
add("uv_select_all", "UV Editor > Select > All (select -r <mesh>.map[*]) after picking three UVs.",
    ["UV Editor/Select/All"], UVSEL + 'cmds.select(p + ".map[*]")\nout_sel = len(cmds.ls(sl=True, flatten=True))\n')
add("uv_select_clear", "UV Editor > Select > Clear (select -cl) after picking three UVs.",
    ["UV Editor/Select/Clear"], UVSEL + 'cmds.select(clear=True)\nout_sel = cmds.ls(sl=True)\n')
add("uv_select_inverse", "UV Editor > Select > Inverse (select -tgl <mesh>.map[*]) of three picked UVs.",
    ["UV Editor/Select/Inverse"], UVSEL + 'cmds.select(p + ".map[*]", toggle=True)\nout_sel = cmds.ls(sl=True, flatten=True)\n')

# --- Graph Editor curve colours / curve nodes -----------------------------------------------------------------------------------
GK = 'b = cmds.polyCube(n="box")[0]\nfor t, v in ((1, 0), (10, 5)):\n    cmds.setKeyframe(b, at="tx", t=t, v=v)\n    cmds.setKeyframe(b, at="ry", t=t, v=v * 9)\ncv = sorted(cmds.keyframe(b, q=True, name=True))\n'
add("ge_change_curve_color", "Graph Editor > Edit > Change Curve Color (animCurve useCurveColor / curveColor) of a keyed channel.",
    ["Graph Editor/Edit/Change Curve Color"], GK + 'cmds.setAttr(cv[0] + ".useCurveColor", 1)\ncmds.setAttr(cv[0] + ".curveColor", 1, 0.5, 0, type="double3")\n'
    'out_use = [cmds.getAttr(c + ".useCurveColor") for c in cv]\nout_col = cmds.getAttr(cv[0] + ".curveColor")\n')
add("ge_remove_curve_color", "Graph Editor > Edit > Remove Curve Color (animCurve useCurveColor 0) after Change Curve Color.",
    ["Graph Editor/Edit/Remove Curve Color"], GK + 'cmds.setAttr(cv[0] + ".useCurveColor", 1)\ncmds.setAttr(cv[0] + ".useCurveColor", 0)\n'
    'out_use = [cmds.getAttr(c + ".useCurveColor") for c in cv]\n')
add("ge_select_curve_nodes", "Graph Editor > Edit > Select Curve Nodes (select the animCurves of the keyed object).",
    ["Graph Editor/Edit/Select Curve Nodes"], GK + 'cmds.select(cmds.keyframe(b, q=True, name=True))\nout_sel = sorted(cmds.ls(sl=True))\n'
    'out_types = sorted(set(cmds.nodeType(n) for n in out_sel))\n')

# --- Visualize: time slider bookmarks -------------------------------------------------------------------------------------
BM = ('cmds.loadPlugin("timeSliderBookmark", quiet=True)\ncmds.playbackOptions(min=1, max=100, animationStartTime=1, animationEndTime=100)\n'
      'for nm, s, e in (("bmA", 10, 20), ("bmB", 40, 60)):\n    n = cmds.createNode("timeSliderBookmark", n=nm)\n'
      '    cmds.setAttr(n + ".name", nm, type="string")\n    cmds.setAttr(n + ".timeRangeStart", s)\n    cmds.setAttr(n + ".timeRangeStop", e)\n'
      'cmds.select(clear=True)\n')
BMQ = 'out_time = cmds.currentTime(q=True)\nout_range = [cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True)]\n'
for rt, item, t in (("NextTimeSliderBookmark", "Next Bookmark", 25), ("PreviousTimeSliderBookmark", "Previous Bookmark", 50),
                    ("FrameTimeSliderBookmark", "Frame Bookmark", 45), ("FrameNextTimeSliderBookmark", "Frame Next Bookmark", 15),
                    ("FramePreviousTimeSliderBookmark", "Frame Previous Bookmark", 50)):
    add("vi_bm_" + item.lower().replace(" ", "_"), "Visualize > Time Slider Bookmarks > %s (%s) from frame %d with bookmarks 10-20 and 40-60." % (item, rt, t),
        ["Visualize/Time Slider Bookmarks/" + item], BM + 'cmds.currentTime(%d)\nmel.eval("%s")\n' % (t, rt) + BMQ, mel=True,
        unverified=GUI % "the bookmark under the current time; the range is unchanged in headless mayapy" if rt == "FrameTimeSliderBookmark" else None)
add("vi_bm_quick_create", "Visualize > Time Slider Bookmarks > Create (QuickCreateTimeSliderBookmark) over the playback range 5-15.",
    ["Visualize/Time Slider Bookmarks/Create"], 'cmds.loadPlugin("timeSliderBookmark", quiet=True)\ncmds.playbackOptions(min=5, max=15)\n'
    'mel.eval("QuickCreateTimeSliderBookmark")\nbms = cmds.ls(type="timeSliderBookmark")\n'
    'out_r = [[cmds.getAttr(n + ".timeRangeStart"), cmds.getAttr(n + ".timeRangeStop")] for n in bms]\n', mel=True,
    unverified=GUI % "the time slider range; headless mayapy makes a 0-0 bookmark")
add("vi_bm_delete_all", "Visualize > Time Slider Bookmarks > Delete All Bookmarks (DeleteAllTimeSliderBookmarks).",
    ["Visualize/Time Slider Bookmarks/Delete All Bookmarks"], BM + 'mel.eval("DeleteAllTimeSliderBookmarks")\nout_b = cmds.ls(type="timeSliderBookmark")\n', mel=True)

# --- Trax ---------------------------------------------------------------------------------------------------------------
TX = ('c = cmds.polyCube(n="box")[0]\nfor t, v in ((1, 0), (24, 10)):\n    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)\n'
      'ch = cmds.character(c + ".translateX", n="char1")\ncl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)\n'
      'sched = cmds.character(ch, q=True, scheduler=True)\n')
TXQ = 'out_clips = sorted(cmds.clipSchedule(sched, q=True) or [])\nout_x = [cmds.getAttr(c + ".translateX", time=t) for t in (6, 12, 20)]\n'
add("tx_split", "Trax Editor > Edit > Split (clip -split 12) of the only clip.", ["Trax Editor/Edit/Split"],
    TX + 'cmds.clip(ch, split=12, name="clip1")\n' + TXQ)
add("tx_duplicate", "Trax Editor > Edit > Duplicate (clip -copy, clip -paste at frame 30) of the only clip.", ["Trax Editor/Edit/Duplicate"],
    TX + 'cmds.clip(ch, copy=True, name=cl[0])\ncmds.clip(ch, paste=True, startTime=30)\n' + TXQ)

# --- Render ---------------------------------------------------------------------------------------------------------------
for item, ren in (("Maya Software", "mayaSoftware"), ("Maya Hardware 2.0", "mayaHardware2")):
    add("rn_render_using_" + ren.lower(), "Render > Render Using > %s (defaultRenderGlobals.currentRenderer %s)." % (item, ren),
        ["Render/Render Using/" + item], 'cmds.setAttr("defaultRenderGlobals.currentRenderer", "%s", type="string")\n'
        'out_r = cmds.getAttr("defaultRenderGlobals.currentRenderer")\n' % ren)

# --- Display: Grid, polygon sizes, HUD ---------------------------------------------------------------------------------------
add("dp_grid_toggle", "Display > Grid (grid -toggle 0, then 1): the grid visibility.", ["Display/Grid"],
    'cmds.grid(toggle=False)\nout_off = cmds.grid(q=True, toggle=True)\ncmds.grid(toggle=True)\nout_on = cmds.grid(q=True, toggle=True)\n')
for item, flag, val in (("Vertex Size...", "sizeVertex", 6), ("Normals Size...", "sizeNormal", 0.8), ("Edge Width...", "sizeBorder", 4)):
    add("dp_poly_" + flag.lower(), "Display > Polygons > %s (polyOptions -%s %s) on a selected cube." % (item, flag, val),
        ["Display/Polygons/" + item], CUBE + 'cmds.select(b)\ncmds.polyOptions(%s=%r)\nout_v = cmds.polyOptions(b, q=True, %s=True)\n' % (flag, val, flag))
HUDV = ["cameraNamesVisibility", "currentFrameVisibility", "focalLengthVisibility", "frameRateVisibility",
        "objectDetailsVisibility", "polyCountVisibility", "sceneTimecodeVisibility", "selectDetailsVisibility",
        "viewAxisVisibility", "viewCubeShowCube", "inViewMessageEnable", "inViewEditorVisible"]
for rt, item in (("ToggleCameraNames", "Camera Names"), ("ToggleCurrentFrame", "Current Frame"), ("ToggleFocalLength", "Focal Length"),
                 ("ToggleFrameRate", "Frame Rate"), ("ToggleObjectDetails", "Object Details"), ("TogglePolyCount", "Poly Count"),
                 ("ToggleSceneTimecode", "Scene Timecode"), ("ToggleSelectDetails", "Select Details"), ("ToggleViewAxis", "View Axis"),
                 ("ToggleViewCube", "ViewCube"), ("ToggleInViewMessage", "In-view Messages"), ("ToggleInViewEditor", "In-View Editors")):
    add("dp_hud_" + item.lower().replace(" ", "_").replace("-", "_"), "Display > Heads Up Display > %s (%s), twice: the HUD option variables that change." % (item, rt),
        ["Display/Heads Up Display/" + item], 'V = %r\nb0 = {k: cmds.optionVar(q=k) for k in V}\nmel.eval("%s")\nb1 = {k: cmds.optionVar(q=k) for k in V}\n'
        'mel.eval("%s")\nb2 = {k: cmds.optionVar(q=k) for k in V}\nout_on = sorted(k for k in V if b1[k] != b0[k])\nout_back = sorted(k for k in V if b2[k] != b0[k])\n'
        % (HUDV, rt, rt), mel=True, unverified=GUI % "heads-up display")

# --- Cache: Alembic menu items ------------------------------------------------------------------------------------------
ABC = ('import os\nABC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b13_%s.abc")\n'
       'for plug in ("AbcExport", "AbcImport"):\n    cmds.loadPlugin(plug, quiet=True)\n'
       'c = cmds.polyCube(n="box")[0]\ns = cmds.polySphere(n="ball")[0]\ncmds.move(3, 0, 0, s)\n'
       'cmds.setKeyframe(c, attribute="translateY", t=1, v=0)\ncmds.setKeyframe(c, attribute="translateY", t=10, v=5)\n')
ROOTS = 'out_roots = sorted(r for r in cmds.ls(assemblies=True) if r not in ("persp", "top", "front", "side"))\n'
add("ca_abc_export_all", "Cache > Alembic Cache > Export All to Alembic (AbcExport -frameRange 1 10, all roots), then imported into a new scene.",
    ["Cache/Alembic Cache/Export All to Alembic..."], ABC % "export_all" + 'cmds.AbcExport(j="-frameRange 1 10 -file " + ABC)\n'
    'cmds.file(new=True, force=True)\ncmds.AbcImport(ABC, mode="import")\n' + ROOTS +
    'cmds.currentTime(10)\nout_y = cmds.xform("box", q=True, ws=True, t=True)\n', skip=["uvs", "edge_ids"])
add("ca_abc_export_selection", "Cache > Alembic Cache > Export Selection to Alembic (AbcExport -sl) of the sphere, then imported into a new scene.",
    ["Cache/Alembic Cache/Export Selection to Alembic..."], ABC % "export_sel" + 'cmds.select(s)\n'
    'cmds.AbcExport(j="-frameRange 1 10 -sl -file " + ABC)\ncmds.file(new=True, force=True)\ncmds.AbcImport(ABC, mode="import")\n' + ROOTS,
    skip=["uvs", "edge_ids"])
add("ca_abc_import", "Cache > Alembic Cache > Import Alembic (AbcImport -mode import) into a scene that has a cone.",
    ["Cache/Alembic Cache/Import Alembic..."], ABC % "import" + 'cmds.AbcExport(j="-frameRange 1 10 -root |box -file " + ABC)\n'
    'cmds.delete(c)\ncmds.polyCone(n="cone")\ncmds.AbcImport(ABC, mode="import")\n' + ROOTS +
    'cmds.currentTime(5)\nout_y = cmds.xform("box", q=True, ws=True, t=True)\n', skip=["uvs", "edge_ids"])
add("ca_abc_open", "Cache > Alembic Cache > Open Alembic (AbcImport -mode open): a new scene with the file's objects only.",
    ["Cache/Alembic Cache/Open Alembic..."], ABC % "open" + 'cmds.AbcExport(j="-frameRange 1 10 -root |ball -file " + ABC)\n'
    'cmds.AbcImport(ABC, mode="open")\n' + ROOTS, skip=["uvs", "edge_ids"])

# --- Key / Control: character sets ----------------------------------------------------------------------------------------
CH = 'c = cmds.polyCube(n="box")[0]\ns = cmds.polySphere(n="ball")[0]\ncmds.character(c, s, name="hero", excludeVisibility=True, excludeScale=True)\n'
add("ky_select_character_node", "Key / Control > Select Character Set Node (select the character set) after clearing the selection.",
    ["Key/Select Character Set Node", "Control/Select Character Set Node"], CH + 'cmds.select(clear=True)\ncmds.select("hero")\n'
    'out_sel = cmds.ls(sl=True)\nout_type = cmds.nodeType(out_sel[0])\n')
add("ky_select_character_members", "Key / Control > Select Character Set Members (select the set's member objects).",
    ["Key/Select Character Set Members", "Control/Select Character Set Members"], CH + 'cmds.select(clear=True)\n'
    'cmds.select(cmds.character("hero", q=True, nodesOnly=True))\nout_sel = sorted(cmds.ls(sl=True))\n')

# --- Shape Editor / Skin ---------------------------------------------------------------------------------------------------
add("sh_duplicate_target", "Shape Editor > Shapes > Duplicate Target (blendShape -duplicateTarget) of target 0.",
    ["Shape Editor/Shapes/Duplicate Target"], 'base = cmds.polyCube(n="base")[0]\nt = cmds.duplicate(base, n="tgt")[0]\n'
    'cmds.move(0, 1, 0, t + ".vtx[2:3]", r=True)\nbs = cmds.blendShape(t, base, n="bs1")[0]\n'
    'mel.eval("blendShapeDuplicateTarget %s 0" % bs)\nout_alias = cmds.aliasAttr(bs, q=True)\n'
    'out_idx = cmds.getAttr(bs + ".weight", multiIndices=True)\n', mel=True, dump=["blendshape"])

# --- Option variants of everyday commands (already-tested menu items) --------------------------------------------------------
OV = []


def ov(slug, desc, menu, body, **extra):
    add("ov13_" + slug, desc, menu, body, **extra)


PL = 'p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="pl")[0]\n'
CB = 'b = cmds.polyCube(n="box")[0]\n'
ov("bevel_segments3", "Edit Mesh > Bevel (polyBevel3 -segments 3 -fraction 0.3) on one cube edge.", ["Edit Mesh/Bevel"],
   CB + 'out_n = cmds.polyBevel3(b + ".e[0]", fraction=0.3, segments=3)\n')
ov("bevel_chamfer_off", "Edit Mesh > Bevel (polyBevel3 -chamfer 0 -segments 2) on one cube edge.", ["Edit Mesh/Bevel"],
   CB + 'cmds.polyBevel3(b + ".e[0]", fraction=0.4, segments=2, chamfer=False)\n')
ov("bevel_depth_half", "Edit Mesh > Bevel (polyBevel3 -segments 3 -depth 0.5) on two cube edges.", ["Edit Mesh/Bevel"],
   CB + 'cmds.polyBevel3(b + ".e[0]", b + ".e[1]", fraction=0.3, segments=3, depth=0.5)\n')
ov("extrude_divisions3", "Edit Mesh > Extrude (polyExtrudeFacet -divisions 3 -localTranslateZ 1) on the top face.", ["Edit Mesh/Extrude"],
   CB + 'cmds.polyExtrudeFacet(b + ".f[1]", divisions=3, localTranslateZ=1)\n')
ov("extrude_faces_apart", "Edit Mesh > Extrude (polyExtrudeFacet -keepFacesTogether 0 -ltz 0.5) on two faces.", ["Edit Mesh/Extrude"],
   CB + 'cmds.polyExtrudeFacet(b + ".f[0]", b + ".f[1]", keepFacesTogether=False, localTranslateZ=0.5)\n')
ov("extrude_twist_taper", "Edit Mesh > Extrude (polyExtrudeFacet -twist 45 -taper 0.5 -divisions 2 -ltz 1) on the top face.", ["Edit Mesh/Extrude"],
   CB + 'cmds.polyExtrudeFacet(b + ".f[1]", divisions=2, localTranslateZ=1, twist=45, taper=0.5)\n')
ov("extrude_edge", "Edit Mesh > Extrude (polyExtrudeEdge -localTranslateZ 1) on a plane border edge.", ["Edit Mesh/Extrude"],
   PL + 'cmds.polyExtrudeEdge(p + ".e[0]", localTranslateZ=1)\n')
ov("extrude_edge_offset", "Edit Mesh > Extrude (polyExtrudeEdge -offset 0.1 -divisions 2 -ltz 0.5) on two border edges.", ["Edit Mesh/Extrude"],
   PL + 'cmds.polyExtrudeEdge(p + ".e[0]", p + ".e[2]", offset=0.1, divisions=2, localTranslateZ=0.5)\n')
ov("extrude_vertex", "Edit Mesh > Extrude (polyExtrudeVertex -width 0.5 -length 1 -divisions 2) on a plane vertex.", ["Edit Mesh/Extrude"],
   PL + 'cmds.polyExtrudeVertex(p + ".vtx[12]", width=0.5, length=1, divisions=2)\n')
ov("insert_loop_weight", "Mesh Tools > Insert Edge Loop (polySplitRing -weight 0.25) on a cube edge ring.", ["Mesh Tools/Insert Edge Loop"],
   CB + 'cmds.polySplitRing(b + ".e[0]", splitType=1, weight=0.25, smoothingAngle=30)\n')
ov("insert_loop_multi", "Mesh Tools > Insert Edge Loop (Multiple edge loops: polySplitRing -splitType 2 -divisions 3).", ["Mesh Tools/Insert Edge Loop"],
   CB + 'cmds.polySplitRing(b + ".e[0]", splitType=2, divisions=3)\n')
ov("insert_loop_abs", "Mesh Tools > Insert Edge Loop (absolute distance: polySplitRing -splitType 0 -weight 0.2 -direction 1).", ["Mesh Tools/Insert Edge Loop"],
   CB + 'cmds.polySplitRing(b + ".e[0]", splitType=0, weight=0.2, direction=1)\n')
ov("poke_offset", "Edit Mesh > Poke (polyPoke -localTranslateZ 0.5) on the top face.", ["Edit Mesh/Poke"],
   CB + 'cmds.polyPoke(b + ".f[1]", localTranslateZ=0.5)\n')
ov("wedge_90_4", "Edit Mesh > Wedge (polyWedgeFace -wedgeAngle 90 -divisions 4) of the top face around one of its edges.", ["Edit Mesh/Wedge"],
   CB + 'cmds.polyWedgeFace(b + ".f[1]", wedgeAngle=90, divisions=4, edge=[1])\n')
ov("merge_threshold", "Edit Mesh > Merge (polyMergeVertex -distance 0.6) on a plane's vertices (1.0 apart: none, then all within the threshold).",
   ["Edit Mesh/Merge"], 'p = cmds.polyPlane(w=2, h=2, sx=4, sy=4, n="pl")[0]\ncmds.polyMergeVertex(p + ".vtx[0:24]", distance=0.6)\n'
   'out_v = cmds.polyEvaluate(p, v=True)\n')
ov("extract_no_separate", "Mesh > Extract (polyChipOff -duplicate 0 -keepFacesTogether 1 -ltz 0.3) without separating.", ["Edit Mesh/Extract"],
   CB + 'cmds.polyChipOff(b + ".f[1]", b + ".f[2]", duplicate=False, keepFacesTogether=True, localTranslateZ=0.3)\n')
ov("duplicate_face_offset", "Edit Mesh > Duplicate (polyChipOff -duplicate 1 -ltz 0.5) of the top face.", ["Edit Mesh/Duplicate"],
   CB + 'cmds.polyChipOff(b + ".f[1]", duplicate=True, localTranslateZ=0.5)\n')
ov("quadrangulate_angle", "Mesh > Quadrangulate (polyQuad -angle 10) of a triangulated cube.", ["Mesh/Quadrangulate"],
   CB + 'cmds.polyTriangulate(b)\ncmds.polyQuad(b, angle=10)\nout_f = cmds.polyEvaluate(b, f=True)\n')
ov("add_divisions_tri", "Edit Mesh > Add Divisions (polySubdivideFacet -divisions 2 -mode 1: triangles) on a cube face.", ["Edit Mesh/Add Divisions"],
   CB + 'cmds.polySubdivideFacet(b + ".f[1]", divisions=2, mode=1)\n')
ov("add_divisions_uv", "Edit Mesh > Add Divisions (polySubdivideFacet -divisionsU 2 -divisionsV 3, linear) on a cube face.", ["Edit Mesh/Add Divisions"],
   CB + 'cmds.polySubdivideFacet(b + ".f[1]", divisionsU=2, divisionsV=3, subdMethod=1)\n')
ov("soften_30", "Mesh Display > Soften/Harden Edges (polySoftEdge -angle 30) on a 8x6 sphere: face-corner normals.", ["Mesh Display/Soften/Harden Edges"],
   'b = cmds.polySphere(sx=8, sy=6, n="ball")[0]\ncmds.polySoftEdge(b, angle=30)\n', dump=["normals"])
ov("average_vertices_5", "Mesh > Smooth > Average Vertices (polyAverageVertex -iterations 5) on a deformed plane.", ["Edit Mesh/Average Vertices"],
   PL + 'cmds.move(0, 1, 0, p + ".vtx[12]", r=True)\ncmds.polyAverageVertex(p + ".vtx[6:18]", iterations=5)\n')
ov("fill_hole_cyl", "Mesh > Fill Hole (polyCloseBorder) of a cylinder without its caps.", ["Mesh/Fill Hole"],
   'c = cmds.polyCylinder(sx=8, n="cyl")[0]\ncmds.delete(c + ".f[8:9]")\ncmds.polyCloseBorder(c)\nout_f = cmds.polyEvaluate(c, f=True)\n')
ov("smooth_linear", "Mesh > Smooth (polySmooth -method 1: linear, -divisions 1) on a cube.", ["Mesh/Smooth"],
   CB + 'cmds.polySmooth(b, method=1, divisions=1)\n')
ov("smooth_dv2_noborder", "Mesh > Smooth (polySmooth -dv 2 -keepBorder 0) on a plane.", ["Mesh/Smooth"],
   'p = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="pl")[0]\ncmds.polySmooth(p, divisions=2, keepBorder=False)\n')
ov("bridge_taper", "Edit Mesh > Bridge (polyBridgeEdge -divisions 3 -taper 0.5) between two cube-face border loops.", ["Edit Mesh/Bridge"],
   'a = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n="pa")[0]\nb = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n="pb")[0]\ncmds.move(0, 3, 0, b)\n'
   'm = cmds.polyUnite(a, b, ch=False, n="m")[0]\ncmds.polyBridgeEdge(m + ".e[0:7]", divisions=3, taper=0.5)\nout_f = cmds.polyEvaluate(m, f=True)\n')
ov("crease_2", "Mesh > Smooth Proxy > Crease Tool (polyCrease -value 2) on the cube's top edges.", ["Mesh/Smooth Proxy/Crease Tool"],
   CB + 'cmds.polyCrease(b + ".e[1]", b + ".e[4:5]", value=2)\nout_c = cmds.polyCrease(b + ".e[0:11]", q=True, value=True)\n', dump=["creases"])
ov("crease_vertex", "Mesh > Smooth Proxy > Crease Tool (polyCrease -vertexValue 3) on two cube vertices.", ["Mesh/Smooth Proxy/Crease Tool"],
   CB + 'cmds.polyCrease(b + ".vtx[0]", b + ".vtx[1]", vertexValue=3)\nout_c = cmds.polyCrease(b + ".vtx[0:7]", q=True, vertexValue=True)\n')
ov("circularize_offset", "Edit Mesh > Circularize (polyCircularize -radialOffset 0.2) of a 3x3 plane's middle faces.", ["Edit Mesh/Circularize"],
   'p = cmds.polyPlane(w=3, h=3, sx=3, sy=3, n="pl")[0]\ncmds.polyCircularize(p + ".f[4]", radialOffset=0.2)\n')
ov("triangulate_faces", "Mesh > Triangulate (polyTriangulate) of two cube faces only.", ["Mesh/Triangulate"],
   CB + 'cmds.polyTriangulate(b + ".f[0]", b + ".f[3]")\nout_f = cmds.polyEvaluate(b, f=True)\n')
ov("reverse_normals_faces", "Mesh Display > Reverse (polyNormal -normalMode 0) of two cube faces.", ["Mesh Display/Reverse"],
   CB + 'cmds.polyNormal(b + ".f[0]", b + ".f[1]", normalMode=0)\n', dump=["normals"])
ov("conform_normals", "Mesh Display > Conform (polyNormal -normalMode 2) after reversing two faces.", ["Mesh Display/Conform"],
   CB + 'cmds.polyNormal(b + ".f[0]", b + ".f[1]", normalMode=0)\ncmds.polyNormal(b, normalMode=2)\n', dump=["normals"])
ov("collapse_edges", "Edit Mesh > Collapse (polyCollapseEdge) of two cube edges.", ["Edit Mesh/Collapse"],
   PL + 'cmds.polyCollapseEdge(p + ".e[5]", p + ".e[14]")\nout_v = cmds.polyEvaluate(p, v=True)\n')
ov("delete_edge_vertices", "Edit Mesh > Delete Edge/Vertex (polyDelEdge -cleanVertices 1) on a plane's inner edge loop.", ["Edit Mesh/Delete Edge/Vertex"],
   PL + 'cmds.polyDelEdge(p + ".e[1]", p + ".e[10]", p + ".e[19]", p + ".e[28]", cleanVertices=True)\nout_v = cmds.polyEvaluate(p, v=True)\n')
ov("flip_edge", "Edit Mesh > Flip (polyFlipEdge) of a triangulated plane's diagonal.", ["Edit Mesh/Flip"],
   'p = cmds.polyPlane(w=2, h=2, sx=1, sy=1, n="pl")[0]\ncmds.polyTriangulate(p)\ncmds.polyFlipEdge(p + ".e[4]")\n')
ov("spin_edge_back", "Edit Mesh > Spin Edge Backward (polySpinEdge -offset -1) of a plane's inner edge.", ["Edit Mesh/Spin Edge Backward"],
   PL + 'cmds.polySpinEdge(p + ".e[5]", offset=-1)\n')
ov("separate_extract_offset", "Mesh > Extract (polyChipOff -keepFacesTogether 0, separate) of two faces of a cube.", ["Edit Mesh/Extract"],
   CB + 'cmds.polyChipOff(b + ".f[0]", b + ".f[1]", duplicate=False, keepFacesTogether=False)\nparts = cmds.polySeparate(b)\n' + TOPT)
ov("planar_x", "UV > Planar (polyPlanarProjection -mapDirection x) on a cube.", ["UV/Planar"],
   CB + 'cmds.polyPlanarProjection(b + ".f[0:5]", mapDirection="x")\n', skip=[])
ov("auto_planes4", "UV > Automatic (polyAutoProjection -planes 4) on a cube.", ["UV/Automatic"],
   CB + 'cmds.polyAutoProjection(b + ".f[0:5]", planes=4)\nout_n = cmds.polyEvaluate(b, uv=True)\n', skip=[])
ov("normalize_uv_noaspect", "UV Editor > Modify > Normalize (polyNormalizeUV -normalizeType 1 -preserveAspectRatio 0) of a planar-mapped cube.",
   ["UV Editor/Modify/Normalize"], CB + 'cmds.polyPlanarProjection(b + ".f[0:5]", mapDirection="z")\n'
   'cmds.polyNormalizeUV(b + ".map[*]", normalizeType=1, preserveAspectRatio=False)\n', skip=[])
ov("flip_uv_v", "UV Editor > Modify > Flip (polyFlipUV -flipType 1: vertical) of a plane's UVs.", ["UV Editor/Modify/Flip"],
   'p = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="pl")[0]\ncmds.polyFlipUV(p + ".map[*]", flipType=1)\n', skip=[])
ov("cylindrical_cyl", "UV > Cylindrical (polyCylindricalProjection) on a cylinder.", ["UV/Cylindrical"],
   'c = cmds.polyCylinder(sx=8, n="cyl")[0]\ncmds.polyCylindricalProjection(c + ".f[0:7]")\nout_n = cmds.polyEvaluate(c, uv=True)\n')

# Skeleton / skin
JN = ('cmds.select(clear=True)\nj1 = cmds.joint(p=(0, 0, 0), n="j1")\nj2 = cmds.joint(p=(0, 3, 1), n="j2")\nj3 = cmds.joint(p=(0, 6, 0), n="j3")\n')
JQ = 'out_jo = [cmds.getAttr(j + ".jointOrient")[0] for j in (j1, j2, j3)]\n'
ov("orient_yzx_zup", "Skeleton > Orient Joint (joint -e -oj yzx -sao zup -ch) of a three-joint chain.", ["Skeleton/Orient Joint"],
   JN + 'cmds.joint(j1, e=True, oj="yzx", sao="zup", ch=True, zso=True)\n' + JQ)
ov("orient_none", "Skeleton > Orient Joint (Orient to World: joint -e -oj none -ch) of a three-joint chain.", ["Skeleton/Orient Joint"],
   JN + 'cmds.joint(j1, e=True, oj="xyz", sao="yup", ch=True)\ncmds.joint(j1, e=True, oj="none", ch=True, zso=True)\n' + JQ)
ov("ik_sc_solver", "Skeleton > Create IK Handle (ikHandle -solver ikSCsolver) on a three-joint chain, handle moved.", ["Skeleton/Create IK Handle"],
   JN + 'h = cmds.ikHandle(sj=j1, ee=j3, solver="ikSCsolver", n="ik1")[0]\ncmds.move(2, 4, 0, h)\n'
   'out_p = [cmds.xform(j, q=True, ws=True, t=True) for j in (j2, j3)]\n')
ov("mirror_joint_xy_search", "Skeleton > Mirror Skeleton (mirrorJoint -mirrorXY -mirrorBehavior -searchReplace L_ R_).", ["Skeleton/Mirror Joints"],
   'cmds.select(clear=True)\na = cmds.joint(p=(1, 0, 2), n="L_a")\nb2 = cmds.joint(p=(2, 1, 3), n="L_b")\n'
   'out_m = cmds.mirrorJoint(a, mirrorXY=True, mirrorBehavior=True, searchReplace=("L_", "R_"))\n'
   'out_p = cmds.xform("R_b", q=True, ws=True, t=True)\n')
ov("insert_joint_tool", "Skeleton > Insert Joint (insertJoint) between two joints, then moved.", ["Skeleton/Insert Joints"],
   'cmds.select(clear=True)\nj1 = cmds.joint(p=(0, 0, 0), n="j1")\nj2 = cmds.joint(p=(0, 4, 0), n="j2")\n'
   'nj = cmds.insertJoint(j1)\ncmds.joint(nj, e=True, component=True, p=(0, 2, 1))\n'
   'out_c = cmds.listRelatives(j1, children=True)\nout_p = cmds.xform(nj, q=True, ws=True, t=True)\n')
SKN = ('m = cmds.polyCylinder(r=0.5, h=6, sx=6, sy=6, n="arm")[0]\ncmds.move(0, 3, 0, m)\ncmds.select(clear=True)\n'
       'j1 = cmds.joint(p=(0, 0, 0), n="j1")\nj2 = cmds.joint(p=(0, 3, 0), n="j2")\nj3 = cmds.joint(p=(0, 6, 0), n="j3")\n')
ov("bind_max2", "Skin > Bind Skin (skinCluster -toSelectedBones -maximumInfluences 2 -obeyMaxInfluences -dropoffRate 6).", ["Skin/Bind Skin"],
   SKN + 'sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True, maximumInfluences=2, obeyMaxInfluences=True, dropoffRate=6)[0]\n'
   'cmds.rotate(0, 0, 40, j2)\n', dump=["skin"], tol={"weight": 1e-3, "pos": 1e-3})
ov("bind_hierarchy", "Skin > Bind Skin (skinCluster -bindMethod 1: closest in hierarchy).", ["Skin/Bind Skin"],
   SKN + 'sc = cmds.skinCluster(j1, m, bindMethod=1)[0]\ncmds.rotate(0, 0, 40, j2)\n', dump=["skin"], tol={"weight": 1e-3, "pos": 1e-3})
ov("bind_post_normalize", "Skin > Bind Skin (skinCluster -normalizeWeights 2: post) then one weight set by hand.", ["Skin/Bind Skin"],
   SKN + 'sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True, normalizeWeights=2)[0]\n'
   'cmds.skinPercent(sc, m + ".vtx[0]", transformValue=[(j1, 0.3)], normalize=False)\nout_w = cmds.skinPercent(sc, m + ".vtx[0]", q=True, value=True)\n',
   dump=["skin"], tol={"weight": 1e-3, "pos": 1e-3})
ov("mirror_skin_inverse", "Skin > Mirror Skin Weights (copySkinWeights -mirrorMode YZ -mirrorInverse) on a mirrored two-joint rig.", ["Skin/Mirror Skin Weights"],
   'm = cmds.polyCube(w=4, h=1, d=1, sx=4, n="bar")[0]\ncmds.select(clear=True)\nr = cmds.joint(p=(0, 0, 0), n="root")\n'
   'l = cmds.joint(p=(-2, 0, 0), n="L_j")\ncmds.select(r)\nrr = cmds.joint(p=(2, 0, 0), n="R_j")\n'
   'sc = cmds.skinCluster(r, l, rr, m, toSelectedBones=True)[0]\ncmds.skinPercent(sc, m + ".vtx[0]", transformValue=[(l, 1.0)])\n'
   'cmds.copySkinWeights(ss=sc, ds=sc, mirrorMode="YZ", mirrorInverse=True, surfaceAssociation="closestPoint", influenceAssociation="closestJoint")\n',
   dump=["skin"], tol={"weight": 1e-3})
ov("copy_skin_closest_comp", "Skin > Copy Skin Weights (copySkinWeights -noMirror -surfaceAssociation closestComponent) between two bound cylinders.", ["Skin/Copy Skin Weights"],
   SKN + 'sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True)[0]\nm2 = cmds.duplicate(m, n="arm2")[0]\n'
   'cmds.delete(m2, ch=True)\nsc2 = cmds.skinCluster(j1, j2, j3, m2, toSelectedBones=True, bindMethod=1, maximumInfluences=1)[0]\n'
   'cmds.copySkinWeights(ss=sc, ds=sc2, noMirror=True, surfaceAssociation="closestComponent", influenceAssociation="oneToOne")\n',
   dump=["skin"], tol={"weight": 1e-3})
# Deform
DCB = 'b = cmds.polyCube(w=2, h=4, d=2, sx=2, sy=4, sz=2, n="box")[0]\n'
ov("cluster_relative", "Deform > Cluster (cluster -relative) on a parented cube, parent then moved.", ["Deform/Cluster"],
   DCB + 'g = cmds.group(b, n="grp")\ncl, hd = cmds.cluster(b + ".vtx[0:5]", relative=True)\ncmds.parent(hd, g)\n'
   'cmds.move(2, 0, 0, g, r=True)\ncmds.move(0, 1, 0, hd, r=True)\n')
ov("lattice_345", "Deform > Lattice (lattice -divisions 3 4 5 -ldv 3 3 3 -objectCentered) of a cube, one point moved.", ["Deform/Lattice"],
   DCB + 'ffd, lat, base = cmds.lattice(b, divisions=(3, 4, 5), ldv=(3, 3, 3), objectCentered=True)\n'
   'cmds.move(1, 0, 0, lat + ".pt[1][3][2]", r=True)\n')
for typ, params in (("sine", "amplitude=0.5, wavelength=2"), ("twist", "startAngle=0, endAngle=90"),
                    ("squash", "factor=-0.5"), ("flare", "startFlareX=2"), ("wave", "amplitude=0.3, wavelength=1"),
                    ("bend", "curvature=90, lowBound=-0.5, highBound=1")):
    ov("nonlinear_" + typ, "Deform > Nonlinear > %s (nonLinear -type %s, %s) on a subdivided cube." % (typ.title(), typ, params.replace("=", " ")),
       ["Deform/Nonlinear/" + typ.title()], DCB + 'd, h = cmds.nonLinear(b, type="%s")\ncmds.nonLinear(d, e=True, %s)\n' % (typ, params))
ov("softmod_radius2", "Deform > Soft Modification (softMod -falloffRadius 2 -falloffCenter 0 2 0) handle moved.", ["Deform/Soft Modification Tool", "Modify/Transformation Tools/Soft Modification Tool"],
   DCB + 'sm, hd = cmds.softMod(b, falloffRadius=2, falloffCenter=(0, 2, 0))\ncmds.move(0, 1, 0, hd, r=True)\n')
ov("wire_dropoff3", "Deform > Wire (wire -dropoffDistance 0 3) on a plane, curve CV moved.", ["Deform/Wire"],
   'p = cmds.polyPlane(w=4, h=4, sx=8, sy=8, n="p")[0]\nc1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")\n'
   'cmds.wire(p, wire=c1, dropoffDistance=(0, 3))\ncmds.move(0, 1, 0, c1 + ".cv[1:2]", r=True)\n')
ov("delta_mush_20", "Deform > Delta Mush (deltaMush -smoothingIterations 20 -smoothingStep 0.8) on a bent cylinder.", ["Deform/Delta Mush"],
   SKN + 'sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True)[0]\ncmds.deltaMush(m, smoothingIterations=20, smoothingStep=0.8)\n'
   'cmds.rotate(0, 0, 45, j2)\n', tol={"pos": 1e-3})
ov("sculpt_stretch", "Deform > Sculpt (sculpt -mode stretch -maxDisplacement 0.5) on a sphere, sculptor moved.", ["Deform/Sculpt"],
   'b = cmds.polySphere(sx=12, sy=8, n="ball")[0]\nsc = cmds.sculpt(b, mode="stretch", maxDisplacement=0.5)\ncmds.move(0.5, 0, 0, sc[1])\n', tol={"pos": 1e-3})
ov("blendshape_world", "Deform > Blend Shape (blendShape -origin world) with a moved target at weight 1.", ["Deform/Blend Shape"],
   'base = cmds.polyCube(n="base")[0]\nt = cmds.duplicate(base, n="tgt")[0]\ncmds.move(3, 0, 0, t)\ncmds.move(0, 0.5, 0, t + ".vtx[2:3]", r=True)\n'
   'bs = cmds.blendShape(t, base, origin="world", n="bs1")[0]\ncmds.setAttr(bs + ".weight[0]", 1)\n', dump=["blendshape"])
ov("tension_default", "Deform > Tension (tension -smoothingIterations 5) on a skinned bent cylinder.", ["Deform/Tension"],
   SKN + 'sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True)[0]\ncmds.tension(m, smoothingIterations=5)\ncmds.rotate(0, 0, 45, j2)\n', tol={"pos": 1e-3})
# Constrain
CN = 'a = cmds.polyCube(n="a")[0]\nt1 = cmds.spaceLocator(n="t1")[0]\nt2 = cmds.spaceLocator(n="t2")[0]\ncmds.move(2, 3, 1, t1)\ncmds.move(-1, 0, 4, t2)\ncmds.rotate(20, 40, 0, t1)\n'
CNQ = 'out_t = cmds.xform(a, q=True, ws=True, t=True)\nout_r = cmds.xform(a, q=True, ws=True, ro=True)\n'
ov("parent_mo_skip", "Constrain > Parent (parentConstraint -mo -skipRotate x y) then the target moved and rotated.", ["Constrain/Parent"],
   CN + 'cmds.move(1, 0, 0, a)\ncmds.parentConstraint(t1, a, mo=True, skipRotate=["x", "y"])\ncmds.move(3, 3, 1, t1)\ncmds.rotate(30, 60, 45, t1)\n' + CNQ)
ov("point_two_offset", "Constrain > Point (pointConstraint -offset 1 0 0, two targets, weight 0.25 on the second).", ["Constrain/Point"],
   CN + 'cmds.pointConstraint(t1, t2, a, offset=(1, 0, 0))\ncmds.pointConstraint(t2, a, e=True, weight=0.25)\n' + CNQ)
ov("orient_offset", "Constrain > Orient (orientConstraint -offset 0 45 0) to a rotated locator.", ["Constrain/Orient"],
   CN + 'cmds.orientConstraint(t1, a, offset=(0, 45, 0))\n' + CNQ)
ov("aim_objrot_up", "Constrain > Aim (aimConstraint -aimVector 0 1 0 -upVector 1 0 0 -worldUpType objectrotation -wuo t2).", ["Constrain/Aim"],
   CN + 'cmds.rotate(0, 0, 30, t2)\ncmds.aimConstraint(t1, a, aimVector=(0, 1, 0), upVector=(1, 0, 0), worldUpType="objectrotation", '
   'worldUpVector=(0, 1, 0), worldUpObject=t2)\n' + CNQ)
ov("aim_vector_up", "Constrain > Aim (aimConstraint -worldUpType vector -worldUpVector 1 0 0).", ["Constrain/Aim"],
   CN + 'cmds.aimConstraint(t1, a, worldUpType="vector", worldUpVector=(1, 0, 0))\n' + CNQ)
ov("scale_mo_skipz", "Constrain > Scale (scaleConstraint -mo -skip z) to a scaled locator.", ["Constrain/Scale"],
   CN + 'cmds.scale(1, 2, 1, a)\ncmds.scaleConstraint(t1, a, mo=True, skip="z")\ncmds.scale(2, 3, 4, t1)\nout_s = cmds.getAttr(a + ".scale")\n')
ov("normal_aim_z", "Constrain > Normal (normalConstraint -aimVector 0 0 1 -upVector 0 1 0) to a sphere.", ["Constrain/Normal"],
   'a = cmds.polyCube(n="a", w=0.2, h=0.2, d=0.2)[0]\ns = cmds.polySphere(n="ball", r=2)[0]\ncmds.move(1, 1.5, 0.5, a)\n'
   'cmds.geometryConstraint(s, a)\ncmds.normalConstraint(s, a, aimVector=(0, 0, 1), upVector=(0, 1, 0), worldUpType="scene")\n' + CNQ, tol={"angle": 0.05, "pos": 1e-3})
ov("tangent_aim_y", "Constrain > Tangent (tangentConstraint -aimVector 0 1 0) to a curve, with a geometry constraint.", ["Constrain/Tangent"],
   'a = cmds.polyCube(n="a", w=0.2, h=0.2, d=0.2)[0]\nc = cmds.curve(p=[(0, 0, 0), (2, 0, 2), (4, 0, 0), (6, 0, 2)], n="crv")\n'
   'cmds.move(2, 0, 1, a)\ncmds.geometryConstraint(c, a)\ncmds.tangentConstraint(c, a, aimVector=(0, 1, 0), upVector=(1, 0, 0))\n' + CNQ, tol={"angle": 0.05, "pos": 1e-3})
ov("pole_vector_weight", "Constrain > Pole Vector (poleVectorConstraint) on an RP IK chain, locator moved.", ["Constrain/Pole Vector"],
   JN + 'h = cmds.ikHandle(sj=j1, ee=j3, solver="ikRPsolver")[0]\nloc = cmds.spaceLocator(n="pv")[0]\ncmds.move(4, 3, 0, loc)\n'
   'cmds.poleVectorConstraint(loc, h)\nout_p = cmds.xform(j2, q=True, ws=True, t=True)\n')
# Key
KC = 'b = cmds.polyCube(n="box")[0]\nfor t, v in ((1, 0), (5, 3), (10, 1), (20, 6)):\n    cmds.setKeyframe(b, at="tx", t=t, v=v)\n'
ov("bake_sample2", "Key > Bake Simulation (bakeResults -sampleBy 2 -time 1:10) of a constrained cube.", ["Key/Bake Simulation"],
   'b = cmds.polyCube(n="box")[0]\nl = cmds.spaceLocator(n="drv")[0]\ncmds.setKeyframe(l, at="ty", t=1, v=0)\ncmds.setKeyframe(l, at="ty", t=10, v=9)\n'
   'cmds.pointConstraint(l, b)\ncmds.bakeResults(b, t=(1, 10), sampleBy=2, simulation=True, attribute=["ty"])\n'
   'out_k = cmds.keyframe(b + ".ty", q=True, timeChange=True)\n')
ov("set_breakdown", "Key > Set Breakdown (setKeyframe -breakdown) at frame 5 between two keys.", ["Key/Set Breakdown Key"],
   'b = cmds.polyCube(n="box")[0]\ncmds.setKeyframe(b, at="tx", t=1, v=0)\ncmds.setKeyframe(b, at="tx", t=10, v=10)\n'
   'cmds.setKeyframe(b, at="tx", t=5, v=8, breakdown=True)\nout_bd = cmds.keyframe(b + ".tx", q=True, breakdown=True)\n')
ov("snap_keys_mult2", "Graph Editor > Keys > Snap (snapKey -timeMultiple 2) of keys at odd frames.", ["Key/Snap Keys"],
   KC + 'cmds.snapKey(b, attribute="tx", timeMultiple=2)\nout_k = cmds.keyframe(b + ".tx", q=True, timeChange=True)\n')
ov("scale_keys_value", "Graph Editor > Keys > Scale Keys (scaleKey -valueScale 2 -valuePivot 1).", ["Key/Scale Keys"],
   KC + 'cmds.scaleKey(b, attribute="tx", valueScale=2, valuePivot=1)\nout_v = cmds.keyframe(b + ".tx", q=True, valueChange=True)\n')
ov("insert_key_tangents", "Key > Set Key with Insert (setKeyframe -insert) at frame 7: the curve shape is kept.", ["Key/Set Key"],
   KC + 'cmds.setKeyframe(b, at="tx", t=7, insert=True)\nout_v = cmds.keyframe(b + ".tx", q=True, valueChange=True)\n')


# headless mayapy can't record these (filled in after the first recording)
DROP = {"tx_split", "mo_prefix_hierarchy", "se_convert_face_path", "vi_bm_delete_all"}


def main():
    start = 2000
    for i, (slug, desc, menu, body, mel, extra) in enumerate(SPECS):
        n = start + i
        if slug in DROP:
            continue
        name = "%d_%s.py" % (n, slug)
        parity = {"tol": extra.get("tol", {}), "skip": extra.get("skip", ["uvs"]), "menu": menu}
        for key in ("dump", "unverified", "limit"):
            if extra.get(key):
                parity[key] = extra[key]
        head = '"""%s"""\nPARITY = %r\n\nimport maya.cmds as cmds\n' % (desc, parity)
        if mel:
            head += "import maya.mel as mel\n"
        with open(os.path.join(OUT, name), "w") as f:
            f.write(head + "\n" + body)
    print(len(SPECS), "scenarios", start, "-", start + len(SPECS) - 1)


if __name__ == "__main__":
    main()
