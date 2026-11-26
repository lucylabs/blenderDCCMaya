"""Generate batch-16 parity scenarios (2600+) into parity/scenarios/.

The rest of the scriptable Maya menu items (report_batch15.md "Not attempted yet"): File > Increment and Save, Edit >
LOD, Create > Polygon Type, Select > Components > Edit Point / Isoparm masks, Modify > Evaluate Nodes / Convert (subdiv,
type, texture, displacement) / Asset (lock, unpublish), Display hide / show of strokes, hair systems, markers and CVs,
Mesh (transfer vertex order, proxy mirror, reorder vertices), Mesh Display colour-set instance sharing / prelight,
Curves / Surfaces seams and tangents, Deform (Curve Warp, jiggle disk cache, wire holder), UV checker shader, Paint
Effects (Generate) strokes, brushes, modifiers and curve utilities, Toon outlines, Skin, Set Motion Path Key, Playback
ranges, Visualize ghosting, Fluids contents / motion field / dynamic surface, nHair selection conversion, display and
dynamic curves, nConstraint Replace Members, nCache and geometry cache create / append / replace / merge / delete /
frames, Fields/Solvers (Volume Axis, assign, initial state), Effects, Render > Set NURBS Tessellation, Stereo links,
Graph Editor / Dope Sheet key selection, UV Editor stack / snap / instance sharing, Hypershade convert to file texture,
Reference Editor save edits, Trax constraint / expression clips and split. A menu item runs its runtime command
(maya.mel, the command string read with ``runTimeCommand -q -command`` in mayapy) or the command the item runs, with
Maya's menu defaults. Rows whose runtime command acts on UI state (or isn't defined in headless mayapy) are marked
``unverified`` for a GUI recording (gui_record.py). ``--notes`` rewrites the notes at the end of report_batch16.md:
the untested items that only open a window / tool ("Not scriptable", with a reason), the skipped plug-ins and the
items still not attempted (gen15's lists plus NOT_SCRIPTABLE16 / LEFT16 below)."""
import os
import sys

OUT = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
GUI = "the runtime command acts on UI state (%s): record in GUI Maya (gui_record.py)"
NOPROC = "%s isn't defined in headless mayapy: record in GUI Maya (gui_record.py)"
SPECS = []   # (slug, desc, menu, body, mel, extra)


def add(slug, desc, menu, body, mel=True, **extra):
    SPECS.append((slug, desc, menu, body, mel, extra))


TOPT = 'out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))\n'
FD = ('import os\nD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b16")\n'
      'os.makedirs(D, exist_ok=True)\n')
MESHQ = 'out_m = sorted((m, cmds.polyEvaluate(m, vertex=True), cmds.polyEvaluate(m, face=True)) for m in cmds.ls(type="mesh", noIntermediate=True))\n'

# --- File / Edit / Create / Select ------------------------------------------------------------------------------------
add("fi_increment_and_save", "File > Increment and Save (IncrementAndSave) of a scene saved as inc_scene.ma.",
    ["File/Increment and Save"], FD + 'import shutil\nI = os.path.join(D, "inc")\nshutil.rmtree(I, ignore_errors=True)\nos.makedirs(I)\n'
    'cmds.polyCube(n="box")\ncmds.file(rename=os.path.join(I, "inc_scene.ma"))\ncmds.file(save=True, type="mayaAscii", force=True)\n'
    'mel.eval("IncrementAndSave")\nout_sn = os.path.basename(cmds.file(q=True, sceneName=True))\n'
    'out_files = sorted(os.path.relpath(os.path.join(r, f), I) for r, _d, fs in os.walk(I) for f in fs)\n')
add("ed_lod_generate_meshes", "Edit > LOD (Level of Detail) > Generate LOD Meshes (LODGenerateMeshes, default options) of a 20x20 sphere.",
    ["Edit/LOD (Level of Detail)/Generate LOD Meshes"], 's = cmds.polySphere(n="ball", sx=20, sy=20)[0]\ncmds.select(s)\n'
    'mel.eval("LODGenerateMeshes")\nout_lod = cmds.ls(type="lodGroup")\n' + TOPT + MESHQ, skip=["uvs", "points"])
add("cr_polygon_type", "Create > Polygon Type (CreatePolygonType, default options): a type node and its mesh.",
    ["Create/Polygon Type"], 'mel.eval("CreatePolygonType")\nout_type = cmds.ls(type="type")\nout_text = [cmds.getAttr(n + ".textInput") for n in out_type]\n' + TOPT,
    skip=["uvs", "points"])
SM = 'cmds.polyCube(n="box")\ncmds.sphere(n="ns")\ncmds.select("ns")\n'
for rt, item, flags in (("SelectPointsMask", "Edit Point", ("editPoint", "controlVertex", "curveParameterPoint")),
                        ("SelectLinesMask", "Isoparm", ("isoparm", "hull", "controlVertex"))):
    add("se_mask16_" + item.lower().replace(" ", "_"), "Select > Components > %s (%s: setSelectMode %s Components): the component mask." % (
        item, rt, "points" if "Points" in rt else "lines"), ["Select/Components/" + item],
        SM + 'mel.eval("%s")\nout_m = [cmds.selectType(q=True, **{k: True}) for k in %r]\nout_mode = cmds.selectMode(q=True, component=True)\n'
        % (rt, flags), unverified=GUI % "setSelectMode / selectType")

# --- Modify -----------------------------------------------------------------------------------------------------------
EVAL = GUI % "doEnableNodeItems, a no-op in headless mayapy (2011_mo_evaluate_fluids too)"
add("mo_evaluate_global_stitch", "Modify > Evaluate Nodes > Global Stitch off, then on (doEnableNodeItems false / true globalstitch).",
    ["Modify/Evaluate Nodes/Global Stitch"], 'a = cmds.nurbsPlane(n="surfA", w=2, u=2, v=2)[0]\nb = cmds.nurbsPlane(n="surfB", w=2, u=2, v=2)[0]\n'
    'cmds.move(2.1, 0, 0, b)\ngs = cmds.globalStitch(a, b)[-1]\nmel.eval("doEnableNodeItems false globalstitch")\n'
    'out_off = cmds.getAttr(gs + ".nodeState")\nmel.eval("doEnableNodeItems true globalstitch")\nout_on = cmds.getAttr(gs + ".nodeState")\n', unverified=EVAL)
CL = ('pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]\ncmds.move(0, 2, 0, pl)\ncmds.select(pl)\nmel.eval("nClothCreate")\n'
      'cs = cmds.ls(type="nCloth")[0]\n')
add("mo_evaluate_nucleuses", "Modify > Evaluate Nodes > nucleuses off, then on (doEnableNodeItems false / true nucleus).",
    ["Modify/Evaluate Nodes/nucleuses"], CL + 'nu = cmds.ls(type="nucleus")[0]\nmel.eval("doEnableNodeItems false nucleus")\n'
    'out_off = cmds.getAttr(nu + ".enable")\nmel.eval("doEnableNodeItems true nucleus")\nout_on = cmds.getAttr(nu + ".enable")\n', unverified=EVAL)
SDQ = 'out_sd = sorted(cmds.ls(type="subdiv"))\n' + TOPT
add("mo_nurbs_to_subdiv", "Modify > Convert > NURBS to Subdiv (CreateSubdivSurface, default options) of a NURBS sphere.",
    ["Modify/Convert/NURBS to Subdiv"], 's = cmds.sphere(n="ns")[0]\ncmds.select(s)\nmel.eval("CreateSubdivSurface")\n' + SDQ)
add("mo_polygons_to_subdiv", "Modify > Convert > Polygons to Subdiv (CreateSubdivSurfacePoly, default options) of a cube.",
    ["Modify/Convert/Polygons to Subdiv"], 'b = cmds.polyCube(n="box")[0]\ncmds.select(b)\nmel.eval("CreateSubdivSurfacePoly")\n' + SDQ)
SD = 'b = cmds.polyCube(n="box")[0]\nsd = cmds.polyToSubdiv(b, n="sub")[0]\ncmds.select(sd)\n'
add("mo_subdiv_to_polygons", "Modify > Convert > Subdiv to Polygons (TesselateSubdivSurface, default options) of a subdiv cube.",
    ["Modify/Convert/Subdiv to Polygons"], SD + 'mel.eval("TesselateSubdivSurface")\n' + SDQ + MESHQ, skip=["uvs", "points"])
add("mo_subdiv_to_nurbs", "Modify > Convert > Subdiv to NURBS (SubdivToNURBS, default options) of a subdiv cube.",
    ["Modify/Convert/Subdiv to NURBS"], SD + 'mel.eval("SubdivToNURBS")\n' + SDQ + 'out_ns = len(cmds.ls(type="nurbsSurface"))\n')
TY = 'mel.eval("CreatePolygonType")\nty = cmds.ls(type="type")[0]\ncmds.select(cmds.listConnections(ty + ".outputMesh", destination=True, source=False) or ty)\n'
add("mo_type_to_curves", "Modify > Convert > Type to Curves (ConvertTypeCapsToCurves) of a polygon type object.",
    ["Modify/Convert/Type to Curves"], TY + 'mel.eval("ConvertTypeCapsToCurves")\nout_nc = len(cmds.ls(type="nurbsCurve"))\n' + TOPT, skip=["uvs", "points"])
PNG = ('import struct, zlib\n'
       'def _png(path, w=8, h=8):\n'
       '    rows = b"".join(b"\\x00" + b"".join(b"\\xff\\xff\\xff" if (x // 4 + y // 4) % 2 else b"\\x00\\x00\\x00" for x in range(w)) for y in range(h))\n'
       '    def chunk(t, d):\n'
       '        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)\n'
       '    open(path, "wb").write(b"\\x89PNG\\r\\n\\x1a\\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))\n'
       'img = os.path.join(D, "checker8.png")\n_png(img)\n')
add("mo_texture_to_geometry", "Modify > Convert > Texture to Geometry (TextureToGeometry, default options) of a plane with an 8x8 checker file texture.",
    ["Modify/Convert/Texture to Geometry"], FD + PNG + 'p = cmds.polyPlane(n="pl", w=2, h=2)[0]\nm = cmds.shadingNode("lambert", asShader=True, n="mat")\n'
    'f = cmds.shadingNode("file", asTexture=True, n="tex")\ncmds.setAttr(f + ".fileTextureName", img, type="string")\n'
    'cmds.connectAttr(f + ".outColor", m + ".color")\ncmds.select(p)\ncmds.hyperShade(assign=m)\ncmds.select(p)\n'
    'mel.eval("TextureToGeometry")\n' + TOPT + MESHQ, skip=["uvs", "points"])
add("mo_displacement_with_history", "Modify > Convert > Displacement to Polygons with History (SetupAnimatedDisplacement) of a plane with a noise displacement.",
    ["Modify/Convert/Displacement to Polygons with History"], 'p = cmds.polyPlane(n="pl", w=2, h=2, sx=4, sy=4)[0]\nm = cmds.shadingNode("lambert", asShader=True, n="mat")\n'
    'sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="matSG")\ncmds.connectAttr(m + ".outColor", sg + ".surfaceShader")\n'
    'd = cmds.shadingNode("displacementShader", asShader=True, n="disp")\nn = cmds.shadingNode("noise", asTexture=True, n="nz")\n'
    'cmds.connectAttr(n + ".outAlpha", d + ".displacement")\ncmds.connectAttr(d + ".displacement", sg + ".displacementShader")\n'
    'cmds.sets(p, e=True, forceElement=sg)\ncmds.select(p)\nmel.eval("SetupAnimatedDisplacement")\n' + TOPT + MESHQ, skip=["uvs", "points"])
AS = ('a = cmds.polyCube(n="box")[0]\nc = cmds.polySphere(n="ball")[0]\nct = cmds.container(n="asset1", addNode=[a, c])\n')
LKQ = ('out_bb = cmds.getAttr(ct + ".blackBox")\nout_lock = cmds.lockNode(ct, q=True, lock=True)\n'
       'out_al = [cmds.getAttr(a + "." + x, lock=True) for x in ("tx", "ry", "sz")]\n')
add("mo_lock_unpublished", "Modify > Asset > Lock Unpublished Attributes (LockContainer) of a selected asset.",
    ["Modify/Asset/Lock Unpublished Attributes"], AS + 'cmds.select(ct)\nmel.eval("LockContainer")\n' + LKQ)
add("mo_unlock_unpublished", "Modify > Asset > Unlock Unpublished Attributes (UnlockContainer) after Lock.",
    ["Modify/Asset/Unlock Unpublished Attributes"], AS + 'cmds.select(ct)\nmel.eval("LockContainer")\ncmds.select(ct)\nmel.eval("UnlockContainer")\n' + LKQ)
add("mo_unpublish_node", "Modify > Asset > Unpublish Node (UnpublishNode) of a node published as 'pub'.",
    ["Modify/Asset/Unpublish Node"], AS + 'cmds.containerPublish(ct, publishNode=("pub", ""))\ncmds.containerPublish(ct, bindNode=("pub", a))\n'
    'cmds.select(a)\nmel.eval("UnpublishNode")\nout_pn = cmds.containerPublish(ct, q=True, publishNode=True)\nout_bn = cmds.containerPublish(ct, q=True, bindNode=True)\n')
add("mo_unpublish_selection_transform", "Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Selection Transform (UnpublishRootTransform).",
    ["Modify/Asset/Advanced Assets/Node Unpublishing/Unpublish Selection Transform"], AS + 'cmds.select(a)\nmel.eval("PublishRootTransform")\n'
    'out_before = cmds.container(ct, q=True, publishAsRoot=True)\ncmds.select(a)\nmel.eval("UnpublishRootTransform")\n'
    'out_root = cmds.container(ct, q=True, publishAsRoot=True)\n')

# --- Display hide / show ----------------------------------------------------------------------------------------------
HSG = GUI % "hideShow, a no-op in headless mayapy"
VISQ = 'out_v = sorted((t, cmds.getAttr(t + ".visibility")) for t in cmds.ls(transforms=True) if t not in ("persp", "top", "front", "side"))\n'
PFX = ('c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])\ncmds.select(c)\nmel.eval("AttachBrushToCurves")\n'
       'st = sorted(cmds.ls(type="stroke"))\nstt = cmds.listRelatives(st[0], parent=True)[0]\n')
STQ = 'out_st = sorted(cmds.ls(type="stroke"))\nout_br = sorted(cmds.ls(type="brush"))\n' + TOPT
HR = ('pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]\ncmds.select(pl)\nmel.eval("CreateHair")\nhs = cmds.ls(type="hairSystem")[0]\n')
MP = ('b = cmds.polyCube(n="box")[0]\ncmds.select(b)\ncmds.currentTime(1)\ncmds.setKeyPath()\ncmds.currentTime(10)\ncmds.move(4, 2, 0, b)\n'
      'cmds.select(b)\ncmds.setKeyPath()\ncmds.currentTime(1)\n')
for rt, item, setup in (("Strokes", "Hide Geometry/Strokes", PFX), ("StrokePathCurves", "Hide Geometry/Stroke Path Curves", PFX),
                        ("StrokeControlCurves", "Hide Geometry/Stroke Control Curves", PFX), ("HairSystems", "Hair Systems", HR),
                        ("Markers", "Animation Markers", MP)):
    for verb in ("Hide", "Show"):
        path = "Display/%s/%s" % (verb, item.replace("Hide Geometry", "Show Geometry") if verb == "Show" else item)
        add("dp16_%s_%s" % (verb.lower(), rt.lower()), "Display > %s > %s (%s%s): the visibility of those objects." % (
            verb, item.split("/")[-1], verb, rt), [path], setup + ('mel.eval("Hide%s")\n' % rt if verb == "Show" else "") +
            'mel.eval("%s%s")\n' % (verb, rt) + VISQ, unverified=HSG)
CVQ = 'out_cvd = [cmds.getAttr(s + ".dispCV") for s in cmds.ls(type="nurbsSurface")]\nout_sel = cmds.ls(sl=True, flatten=True)[:6]\n'
add("dp_hide_unselected_cvs", "Display > Hide > Hide Unselected CVs (HideUnselectedCVs) with two CVs of a NURBS sphere selected.",
    ["Display/Hide/Hide Unselected CVs"], 's = cmds.sphere(n="ns")[0]\ncmds.select(s + ".cv[0][0]", s + ".cv[1][1]")\nmel.eval("HideUnselectedCVs")\n' + CVQ,
    unverified=GUI % "selectiveCvsDisplay draws CVs in the viewport")
add("dp_show_all_surface_cvs", "Display > Show > All Surface CVs (ShowSurfaceCVs) after Hide Unselected CVs.",
    ["Display/Show/All Surface CVs"], 's = cmds.sphere(n="ns")[0]\ncmds.select(s + ".cv[0][0]")\nmel.eval("HideUnselectedCVs")\ncmds.select(s)\n'
    'mel.eval("ShowSurfaceCVs")\n' + CVQ, unverified=GUI % "selectiveCvsDisplay draws CVs in the viewport")
add("dp_show_all_components", "Display > Show > All Components (ShowAllPolyComponents) after hiding two faces of a cube.",
    ["Display/Show/All Components"], 'b = cmds.polyCube(n="box")[0]\ncmds.polyHide(b + ".f[0:1]") if hasattr(cmds, "polyHide") else None\n'
    'cmds.select(b)\nmel.eval("ShowAllPolyComponents")\n' + MESHQ, unverified=NOPROC % "showAllComponents")

# --- Mesh / Edit Mesh / Mesh Display ----------------------------------------------------------------------------------
add("me_transfer_vertex_order", "Mesh > Transfer Vertex Order (TransferVertexOrder): three vertices of a reordered copy, then the source.",
    ["Mesh/Transfer Vertex Order"], 'a = cmds.polyPlane(n="src", w=2, h=2, sx=2, sy=2)[0]\nb = cmds.polyPlane(n="dst", w=2, h=2, sx=2, sy=2)[0]\n'
    'cmds.move(3, 0, 0, b)\n'
    'cmds.select(a + ".vtx[0]", a + ".vtx[1]", a + ".vtx[3]", b + ".vtx[0]", b + ".vtx[1]", b + ".vtx[3]")\nmel.eval("TransferVertexOrder")\n' + MESHQ,
    unverified=GUI % "performTransferVertexOrder picks vertices interactively")
add("me_remove_proxy_mirror", "Mesh > Smooth Proxy > Remove Subdiv Proxy Mirror (UnmirrorSmoothProxy) of a proxy made with mirror X.",
    ["Mesh/Smooth Proxy/Remove Subdiv Proxy Mirror"], 'b = cmds.polyCube(n="box")[0]\ncmds.move(1, 0, 0, b)\ncmds.select(b)\n'
    'mel.eval("SmoothProxy")\n' + TOPT + 'cmds.select(out_t[0])\nmel.eval("UnmirrorSmoothProxy")\nout_after = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))\n' + MESHQ,
    skip=["uvs", "points"])
add("em_reorder_vertices", "Edit Mesh > Reorder Vertices (ReorderVertex) with three vertices of a plane selected.",
    ["Edit Mesh/Reorder Vertices"], 'p = cmds.polyPlane(n="pl", w=2, h=2, sx=2, sy=2)[0]\ncmds.select(p + ".vtx[4]", p + ".vtx[5]", p + ".vtx[8]")\n'
    'mel.eval("ReorderVertex")\n' + MESHQ, unverified=GUI % "performPolyReorderVertex picks vertices interactively")
INST = ('b = cmds.polyCube(n="box")[0]\ncmds.polyColorPerVertex(b, rgb=(1, 0, 0), colorDisplayOption=True)\n'
        'i = cmds.instance(b, n="boxInst")[0]\ncmds.move(2, 0, 0, i)\n')
CSQ = 'out_cs = cmds.polyColorSet(b, q=True, allColorSets=True)\nout_ci = cmds.polyColorSet(b, q=True, currentColorSet=True)\n'
add("md_share_instances", "Mesh Display > Per Instance Sharing > Share Instances (ShareColorInstances) of an instanced cube.",
    ["Mesh Display/Per Instance Sharing/Share Instances"], INST + 'cmds.select(i)\nmel.eval("ShareColorInstances")\n' + CSQ +
    'out_sel = cmds.ls(sl=True)\n', unverified=GUI % "polyColorShareInstances reads per-instance colour sets")
add("md16_select_shared_instances", "Mesh Display > Per Instance Sharing > Select Shared Instances (SelectSharedColorInstances).",
    ["Mesh Display/Per Instance Sharing/Select Shared Instances"], INST + 'cmds.select(b)\nmel.eval("SelectSharedColorInstances")\nout_sel = cmds.ls(sl=True)\n',
    unverified=GUI % "polyColorSelectSharedInstances (batch 15's headless run failed)")
add("md16_prelight", "Mesh Display > Prelight (Maya) (PreflightPolygon, default options) of a lit cube.",
    ["Mesh Display/Prelight (Maya)"], 'b = cmds.polyCube(n="box")[0]\ncmds.directionalLight(n="sun")\ncmds.select(b)\nmel.eval("PreflightPolygon")\n' + CSQ,
    unverified=GUI % "performPrelight renders the lighting (batch 15's headless run failed)")

# --- Curves / Surfaces ------------------------------------------------------------------------------------------------
NCQ = 'out_cv = [[round(v, 4) for v in p] for p in cmds.getAttr(c + ".cv[*]")]\n'
add("cu_move_seam", "Curves > Move Seam (MoveCurveSeam) of a circle to the curve point u[2].", ["Curves/Move Seam"],
    'c = cmds.circle(n="ring", nr=(0, 1, 0))[0]\ncmds.select(c + ".u[2]")\nmel.eval("MoveCurveSeam")\n' + NCQ, tol={"pos": 1e-3})
NSQ = 'out_cv = [[round(v, 4) for v in p] for p in cmds.getAttr(s + ".cv[0][*]")]\nout_rng = cmds.getAttr(s + ".minMaxRangeU")[0]\n'
add("su_move_seam", "Surfaces > Move Seam (MoveSurfaceSeam) of a NURBS sphere to the isoparm u[1].", ["Surfaces/Move Seam"],
    's = cmds.sphere(n="ns")[0]\ncmds.select(s + ".v[2]")\nmel.eval("MoveSurfaceSeam")\n' + NSQ, tol={"pos": 1e-3})
NS = ('a = cmds.nurbsPlane(n="surfA", w=2, u=2, v=2)[0]\nb = cmds.nurbsPlane(n="surfB", w=2, u=2, v=2)[0]\ncmds.move(2.5, 0, 0, b)\n')
add("su16_attach_without_moving", "Surfaces > Attach Without Moving (AttachSurfaceWithoutMoving) of two plane edge isoparms.",
    ["Surfaces/Attach Without Moving"], NS + 'cmds.select(a + ".u[1]", b + ".u[0]")\nmel.eval("AttachSurfaceWithoutMoving")\n' + TOPT +
    'out_ns = len(cmds.ls(type="nurbsSurface"))\n', unverified=GUI % "attachWithoutMoving (batch 15's isoparm pick failed headless)")
for rt, item in (("BreakTangent", "Break Tangent"), ("SmoothTangent", "Smooth Tangent")):
    add("su16_" + rt.lower(), "Surfaces > Surface Editing > %s (%s) at the isoparm u[0.5] of a NURBS plane." % (item, rt),
        ["Surfaces/Surface Editing/" + item], 's = cmds.nurbsPlane(n="surf", w=2, u=2, v=2)[0]\ncmds.select(s + ".u[0.5]")\n'
        'mel.eval("%s")\nout_sp = (cmds.getAttr(s + ".spansU"), cmds.getAttr(s + ".spansV"))\nout_cvn = len(cmds.ls(s + ".cv[*][*]", flatten=True))\n' % rt + TOPT,
        unverified=GUI % "the surface editing tool script (batch 15's isoparm pick failed headless)")

# --- Deform -----------------------------------------------------------------------------------------------------------
add("df16_curve_warp", "Deform > Curve Warp (CurveWarp): a cylinder, then a curve.", ["Deform/Curve Warp"],
    'm = cmds.polyCylinder(n="tube", h=4, sy=8)[0]\nc = cmds.curve(n="path", d=3, p=[(0, -2, 0), (1, -1, 0), (1, 1, 0), (0, 2, 0)])\n'
    'cmds.select(m, c)\nmel.eval("CurveWarp")\nout_cw = cmds.ls(type="curveWarp")\n' + TOPT, unverified=NOPROC % "createCurveWarp")
add("df_jiggle_disk_cache", "Deform > Jiggle > Jiggle Disk Cache (CreateDiskCache) of a jiggled, keyed cube.", ["Deform/Jiggle/Jiggle Disk Cache"],
    'b = cmds.polyCube(n="box")[0]\ncmds.setKeyframe(b, attribute="tx", t=1, v=0)\ncmds.setKeyframe(b, attribute="tx", t=10, v=5)\n'
    'cmds.playbackOptions(min=1, max=10)\ncmds.deformer(b, type="jiggle")\ncmds.select(b)\nmel.eval("CreateDiskCache")\nout_dc = cmds.ls(type="diskCache")\n'
    'out_j = cmds.ls(type="jiggle")\n')
add("df16_wire_add_holder", "Deform > Wire > Add Holder (AddHolder): the wire curve, then a holder curve.", ["Deform/Wire/Add Holder"],
    'p = cmds.polyPlane(n="pl", w=4, h=4, sx=8, sy=8)[0]\nw = cmds.curve(n="wireC", d=1, p=[(-2, 0, 0), (2, 0, 0)])\nh = cmds.curve(n="holdC", d=1, p=[(-2, 0, 1), (2, 0, 1)])\n'
    'wd = cmds.wire(p, w=w)[0]\ncmds.select(w, h)\nmel.eval("AddHolder")\nout_bw = cmds.listConnections(wd + ".baseWire", source=True, destination=False)\n',
    unverified=GUI % "performWireAddHolder (batch 15's headless run failed)")

# --- UV ---------------------------------------------------------------------------------------------------------------
for path, slug in (("UV/Assign Checker Shader", "uv_assign_checker_shader"), ("UV Editor/Create/Assign Checker Shader", "uve_assign_checker_shader")):
    add(slug, "%s (TogglePolyUVsCreateShader) on a selected cube: a checker material assigned." % path.replace("/", " > "), [path],
        'b = cmds.polyCube(n="box")[0]\ncmds.select(b)\nmel.eval("TogglePolyUVsCreateShader")\n'
        'out_sg = cmds.listConnections(cmds.listRelatives(b, shapes=True)[0], type="shadingEngine")\nout_tex = sorted(cmds.ls(textures=True))\n',
        unverified=NOPROC % "togglePolyCreateShaderWithMapping")

# --- Generate (Paint Effects) -----------------------------------------------------------------------------------------
add("ge_attach_brush_to_curves", "Generate > Curve Utilities > Attach Brush to Curves (AttachBrushToCurves) of a selected curve.",
    ["Generate/Curve Utilities/Attach Brush to Curves"], PFX + STQ)
add("ge_make_collide", "Generate > Make Collide (PfxMakeCollide): a stroke, then a sphere.", ["Generate/Make Collide"],
    PFX + 's = cmds.polySphere(n="ball")[0]\ncmds.select(stt, s)\nmel.eval("PfxMakeCollide")\nout_col = cmds.listConnections(st[0], source=True, destination=False, type="mesh", shapes=True)\n' + STQ)
add("ge_flip_tube_direction", "Generate > Flip Tube Direction (PfxFlipTubeDir) of a selected stroke.", ["Generate/Flip Tube Direction"],
    PFX + 'cmds.select(stt)\nmel.eval("PfxFlipTubeDir")\nb = cmds.listConnections(st[0] + ".brush")[0]\nout_dir = cmds.getAttr(b + ".tubeDirection")\n',
    unverified=NOPROC % "changeTubeDirection")
add("ge_apply_settings_selected", "Generate > Apply Settings to Selected Strokes (ApplySettingsToSelectedStroke) of a selected stroke.",
    ["Generate/Apply Settings to Selected Strokes"], PFX + 'cmds.select(stt)\nmel.eval("ApplySettingsToSelectedStroke")\n'
    'b = cmds.listConnections(st[0] + ".brush")[0]\nout_bw = cmds.getAttr(b + ".brushWidth")\n' + STQ)
add("ge_apply_settings_last", "Generate > Apply Settings to Last Stroke (ApplySettingsToLastStroke).", ["Generate/Apply Settings to Last Stroke"],
    PFX + 'mel.eval("ApplySettingsToLastStroke")\nb = cmds.listConnections(st[0] + ".brush")[0]\nout_bw = cmds.getAttr(b + ".brushWidth")\n' + STQ)
PFX2 = PFX + ('c2 = cmds.curve(n="path2", d=3, p=[(0, 0, 2), (1, 1, 2), (2, 0, 2), (3, 1, 2)])\ncmds.select(c2)\nmel.eval("AttachBrushToCurves")\n'
              'st = sorted(cmds.ls(type="stroke"))\nstts = [cmds.listRelatives(x, parent=True)[0] for x in st]\n')
add("ge_remove_brush_sharing", "Generate > Remove Brush Sharing (RemoveBrushSharing) of two strokes made with one brush.",
    ["Generate/Remove Brush Sharing"], PFX2 + 'cmds.select(stts)\nmel.eval("RemoveBrushSharing")\n'
    'out_b = sorted(set(cmds.listConnections(x + ".brush")[0] for x in st))\n' + STQ)
add("ge_create_modifier", "Generate > Create Modifier (CreateLineModifier): a line modifier for a selected stroke.", ["Generate/Create Modifier"],
    PFX + 'cmds.select(stt)\nmel.eval("CreateLineModifier")\nout_lm = cmds.ls(type="lineModifier")\n' + TOPT)
add("ge_set_modifier_fill_object", "Generate > Set Modifier Fill Object (PfxSetLineModifierObject): a line modifier, then a sphere.",
    ["Generate/Set Modifier Fill Object"], PFX + 'cmds.select(stt)\nmel.eval("CreateLineModifier")\nlm = cmds.ls(type="lineModifier")[0]\n'
    's = cmds.polySphere(n="ball")[0]\ncmds.select(cmds.listRelatives(lm, parent=True)[0], s)\nmel.eval("PfxSetLineModifierObject")\n'
    'out_c = cmds.listConnections(lm, source=True, destination=False, shapes=True)\n')
for rt, item in (("LoopBrushAnimation", "Loop Brush Animation"), ("MakeBrushSpring", "Make Brush Spring"),
                 ("BakeSpringAnimation", "Bake Spring Animation")):
    add("ge_" + rt.lower(), "Generate > Brush Animation > %s (%s, default options) of a selected stroke." % (item, rt),
        ["Generate/Brush Animation/" + item], PFX + 'cmds.select(stt)\nmel.eval("%s")\n' % rt +
        'b = cmds.listConnections(st[0] + ".brush")[0]\nout_ac = sorted(cmds.listConnections(b, source=True, destination=False) or [])\n' + STQ)
add("ge_simplify_stroke_path_curves", "Generate > Curve Utilities > Simplify Stroke Path Curves (SimplifyStrokePathCurves) of a selected stroke.",
    ["Generate/Curve Utilities/Simplify Stroke Path Curves"], PFX + 'cmds.select(stt)\nmel.eval("SimplifyStrokePathCurves")\n' + STQ)
add("ge_set_stroke_control_curves", "Generate > Curve Utilities > Set Stroke Control Curves (SetStrokeControlCurves): a stroke, then two curves.",
    ["Generate/Curve Utilities/Set Stroke Control Curves"], PFX + 'k1 = cmds.curve(n="ctlA", d=1, p=[(0, 2, 0), (3, 2, 0)])\nk2 = cmds.curve(n="ctlB", d=1, p=[(0, 3, 0), (3, 3, 0)])\n'
    'cmds.select(stt, k1, k2)\nmel.eval("SetStrokeControlCurves")\nout_cc = sorted(cmds.listConnections(st[0], source=True, destination=False, type="nurbsCurve", shapes=True) or [])\n')
add("ge_transfer_strokes", "Generate > Curve Utilities > Transfer All Strokes to new Object (PfxBrushTransfer): a painted plane's stroke, then a sphere.",
    ["Generate/Curve Utilities/Transfer All Strokes to new Object"], PFX + 's = cmds.polySphere(n="ball")[0]\ncmds.select(stt, s)\nmel.eval("PfxBrushTransfer")\n' + STQ)
add("ge_make_pressure_curve", "Generate > Curve Utilities > Make Pressure Curve (MakePressureCurve, default options) of a selected stroke.",
    ["Generate/Curve Utilities/Make Pressure Curve"], PFX + 'cmds.select(stt)\nmel.eval("MakePressureCurve")\nout_nc = sorted(cmds.ls(type="nurbsCurve"))\n' + TOPT)
add("tn_create_modifier", "Toon > Create Modifier (CreateLineModifier) with nothing selected.", ["Toon/Create Modifier"],
    'cmds.select(clear=True)\nmel.eval("CreateLineModifier")\nout_lm = cmds.ls(type="lineModifier")\n' + TOPT)

# --- Toon outlines ----------------------------------------------------------------------------------------------------
TO = 'b = cmds.polySphere(n="ball")[0]\ncmds.select(b)\nmel.eval("AssignNewPfxToon")\n'
TOQ = 'out_pt = sorted(cmds.ls(type="pfxToon"))\n' + TOPT
add("tn_add_new_toon_outline", "Toon > Assign Outline > Add New Toon Outline (AssignNewPfxToon) of a selected sphere.",
    ["Toon/Assign Outline/Add New Toon Outline"], TO + TOQ)
add("tn_remove_toon_outlines", "Toon > Assign Outline > Remove Current Toon Outlines (RemoveNewPfxToon) of a selected sphere.",
    ["Toon/Assign Outline/Remove Current Toon Outlines"], TO + 'cmds.select(b)\nmel.eval("RemoveNewPfxToon")\n' + TOQ)
add("tn_convert_toon_to_polygons", "Toon > Convert Toon To Polygons (ConvertPaintEffectsToPoly) of a sphere's toon outline.",
    ["Toon/Convert Toon To Polygons"], TO + 'cmds.select(cmds.listRelatives(cmds.ls(type="pfxToon")[0], parent=True))\nmel.eval("ConvertPaintEffectsToPoly")\n' + TOQ +
    'out_nm = len(cmds.ls(type="mesh", noIntermediate=True))\n')

# --- Skin / Constrain / Playback / Visualize --------------------------------------------------------------------------
SK = ('m = cmds.polyCylinder(n="arm", h=4, sy=4)[0]\ncmds.select(clear=True)\nj1 = cmds.joint(n="j1", p=(0, -2, 0))\nj2 = cmds.joint(n="j2", p=(0, 0, 0))\n'
      'j3 = cmds.joint(n="j3", p=(0, 2, 0))\n')
WQ = ('sc = cmds.ls(type="skinCluster")\nout_sc = sc\nout_w = [[round(w, 4) for w in cmds.skinPercent(sc[0], m + ".vtx[%d]" % i, q=True, value=True)] for i in (0, 12, 22)] if sc else None\n')
add("sk_interactive_bind_skin", "Skin > Interactive Bind Skin (InteractiveBindSkin, default options): the joints, then the mesh.",
    ["Skin/Interactive Bind Skin"], SK + 'cmds.select(j1, m)\nmel.eval("InteractiveBindSkin")\n' + WQ + 'out_bm = [cmds.getAttr(s + ".bindMethod") for s in sc]\n',
    tol={"out": 1e-3})
add("sk_move_weights_to_influences", "Skin > Move Weights to Influences (MoveInfluence): two vertices, j1 (source), then j3 (target).",
    ["Skin/Move Weights to Influences"], SK + 'sc0 = cmds.skinCluster(j1, m, toSelectedBones=False)[0]\ncmds.select(m + ".vtx[10:13]", j1, j3)\n'
    'mel.eval("MoveInfluence")\n' + WQ, tol={"out": 1e-3})
add("sk_delete_skin_layers", "Skin > Delete Skin Layers (DeleteSkinLayers) after Initialize Skin Layers.", ["Skin/Delete Skin Layers"],
    SK + 'sc0 = cmds.skinCluster(j1, m, toSelectedBones=False)[0]\ncmds.loadPlugin("ngSkinTools2", quiet=True)\ncmds.select(m)\n'
    'mel.eval("InitSkinLayers") if mel.eval(\'exists "InitSkinLayers"\') else None\ncmds.select(m)\nmel.eval("DeleteSkinLayers")\n'
    'out_dn = sorted(cmds.ls(type="ngst2SkinLayerData"))\n' + WQ, tol={"out": 1e-3})
add("cn_set_motion_path_key", "Constrain > Motion Paths > Set Motion Path Key (SetKeyPath) at frames 1 and 10: a path curve and motion path.",
    ["Constrain/Motion Paths/Set Motion Path Key"], MP + 'out_mp = cmds.ls(type="motionPath")\nout_nc = len(cmds.ls(type="nurbsCurve"))\n'
    'cmds.currentTime(10)\nout_p10 = [round(v, 4) for v in cmds.xform(b, q=True, ws=True, t=True)]\ncmds.currentTime(1)\n' + TOPT)
CLIP = ('c = cmds.polyCube(n="box")[0]\nfor t, v in ((1, 0), (24, 10)):\n    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)\n'
        'ch = cmds.character(c + ".translateX", n="char1")\ncl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)\n')
PBQ = 'out_r = (cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True))\n'
add("pb_range_enabled_clips", "Playback > Set Range to > Enabled Clips (PlaybackRangeEnabledClips) with one clip at 1-24.",
    ["Playback/Set Range to/Enabled Clips"], CLIP + 'cmds.playbackOptions(min=1, max=120)\nmel.eval("PlaybackRangeEnabledClips")\n' + PBQ,
    unverified=NOPROC % "setPlaybackRangeToEnabledClips")
add("pb_range_selected", "Playback > Set Range to > Selected (PlaybackRangeHighlight): the time slider highlight.",
    ["Playback/Set Range to/Selected"], 'cmds.playbackOptions(min=1, max=120)\nmel.eval("PlaybackRangeHighlight")\n' + PBQ,
    unverified=NOPROC % "setPlaybackRangeToHighlight (reads the Time Slider highlight)")
add("pb_range_sound_length", "Playback > Set Range to > Sound Length (PlaybackRangeSound) with a 2 s clip at frame 1.",
    ["Playback/Set Range to/Sound Length"], 'import os\nF = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_tone_2s.wav")\n'
    'cmds.sound(file=F, offset=1, n="tone")\ncmds.playbackOptions(min=1, max=120)\nmel.eval("PlaybackRangeSound")\n' + PBQ,
    unverified=NOPROC % "setPlaybackRangeToSound")
GHU = "ghosting hangs headless mayapy (the scenario stops there): record in GUI Maya (gui_record.py)"
GH = ('if cmds.about(batch=True):\n    raise RuntimeError("ghosting hangs in headless mayapy: GUI recording only")\nb = cmds.polyCube(n="box")[0]\ncmds.setKeyframe(b, attribute="tx", t=1, v=0)\ncmds.setKeyframe(b, attribute="tx", t=10, v=5)\n'
      's = cmds.polySphere(n="ball")[0]\ncmds.setKeyframe(s, attribute="ty", t=1, v=0)\ncmds.setKeyframe(s, attribute="ty", t=10, v=5)\n')
GHQ = 'out_g = [cmds.getAttr(n + ".ghosting") for n in (b, s)]\nout_go = sorted(cmds.ghosting(q=True, allGhostedObjects=True) or [])\n'
add("vi_ghost_selected", "Visualize > Ghost Selected (ghosting -action ghost) of a selected keyed cube.", ["Visualize/Ghost Selected"],
    GH + 'cmds.select(b)\ncmds.ghosting(b, action="ghost")\n' + GHQ, mel=False, unverified=GHU)
add("vi_unghost_selected", "Visualize > Unghost Selected (ghosting -action unghost) after ghosting both objects.", ["Visualize/Unghost Selected"],
    GH + 'cmds.ghosting(b, s, action="ghost")\ncmds.select(b)\ncmds.ghosting(b, action="unghost")\n' + GHQ, mel=False, unverified=GHU)
add("vi_unghost_all", "Visualize > Unghost All (ghosting -action unghostAll) after ghosting both objects.", ["Visualize/Unghost All"],
    GH + 'cmds.ghosting(b, s, action="ghost")\ncmds.ghosting(action="unghostAll")\n' + GHQ, mel=False, unverified=GHU)

# --- Dynamics: nParticles / Fluids / nHair / nConstraint / Fields / Effects --------------------------------------------
add("np16_per_point_emission", "nParticles > Per-Point Emission Rates (PerPointEmissionRates) of a selected point emitter.",
    ["nParticles/Per-Point Emission Rates"], 'pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0)], n="src")[0]\ncmds.select(pt)\n'
    'e = cmds.emitter(pt, type="omni", n="em")[-1]\ncmds.select(e)\nmel.eval("PerPointEmissionRates")\n'
    'out_a = [a for a in cmds.listAttr(cmds.listRelatives(pt, shapes=True)[0]) if "Rate" in a and "PP" in a]\n',
    unverified=GUI % "addPP -atr rate (batch 15's headless run failed)")
FL = 'mel.eval("Create3DContainer")\nfs = cmds.ls(type="fluidShape")[0]\nft = cmds.listRelatives(fs, parent=True)[0]\n'
FLQ = ('out_dm = cmds.getAttr(fs + ".densityMethod")\nout_dg = cmds.getAttr(fs + ".densityGradient")\nout_vm = cmds.getAttr(fs + ".velocityMethod")\n'
       'out_tm = cmds.getAttr(fs + ".temperatureMethod")\n')
add("fl_gradients", "Fluids > Add/Edit Contents > Gradients (FluidGradients, default options) of a selected 3D container.",
    ["Fluids/Add/Edit Contents/Gradients"], FL + 'cmds.select(ft)\nmel.eval("FluidGradients")\n' + FLQ)
add("fl_with_curve", "Fluids > Add/Edit Contents > With Curve (SetFluidAttrFromCurve, default options): a curve inside a container.",
    ["Fluids/Add/Edit Contents/With Curve"], FL + 'c = cmds.curve(n="path", d=1, p=[(-3, 0, 0), (3, 0, 0)])\ncmds.select(c, ft)\n'
    'mel.eval("SetFluidAttrFromCurve")\nout_d = round(sum(cmds.getFluidAttr(fs, at="density", xi=i, yi=5, zi=5)[0] for i in range(10)), 4)\n' + FLQ)
add("fl16_extend_fluid", "Fluids > Extend Fluid (ExtendFluid, default options) of a selected 3D container.", ["Fluids/Extend Fluid"],
    FL + 'cmds.select(ft)\nmel.eval("ExtendFluid")\nout_res = cmds.getAttr(fs + ".resolution")[0]\nout_size = cmds.getAttr(fs + ".dimensions")[0]\n',
    unverified=GUI % "performFluids ExtendFluid (batch 15's headless run had a script error)")
add("fl16_edit_resolution", "Fluids > Edit Fluid Resolution (EditFluidResolution, default options) of a selected 3D container.",
    ["Fluids/Edit Fluid Resolution"], FL + 'cmds.select(ft)\nmel.eval("EditFluidResolution")\nout_res = cmds.getAttr(fs + ".resolution")[0]\n',
    unverified=GUI % "performFluids ResampleFluid (batch 15's headless run had a script error)")
add("fl_make_motion_field", "Fluids > Make Motion Field (MakeMotionField): a sphere, then the container.", ["Fluids/Make Motion Field"],
    FL + 's = cmds.polySphere(n="ball")[0]\ncmds.select(s, ft)\nmel.eval("MakeMotionField")\n' + TOPT +
    'out_f = sorted(set(cmds.nodeType(n) for n in cmds.ls(type="field")))\n')
add("fl_dynamic_surface", "Fluids > Add Dynamic Locator > Dynamic Surface (AddDynamicBuoy) on a selected ocean.",
    ["Fluids/Add Dynamic Locator/Dynamic Surface"], 'mel.eval("CreateOcean")\nop = [t for t in cmds.ls(transforms=True) if t.startswith("oceanPlane")][0]\n'
    'cmds.select(op)\nmel.eval("AddDynamicBuoy")\n' + TOPT + 'out_fl = cmds.ls(type="fluidShape")\n')
HRQ = 'out_sel = cmds.ls(sl=True)\n'
HC = 'fol = cmds.ls(type="follicle")\nfolt = [cmds.listRelatives(f, parent=True)[0] for f in fol]\n'
for rt, item in (("ConvertHairSelectionToCurrentPositions", "To Current Positions"),
                 ("ConvertHairSelectionToConstraints", "To Hair Constraints"),
                 ("ConvertHairSelectionToStartCurveEndCVs", "To Start Curve End CVs"),
                 ("ConvertHairSelectionToRestCurveEndCVs", "To Rest Curve End CVs"),
                 ("ConvertHairSelectionToStartAndRestCurveEndCVs", "To Start and Rest End CVs")):
    add("nh_conv_" + item.lower().replace("to ", "").replace(" ", "_"), "nHair > Convert Selection > %s (%s) of two selected follicles." % (item, rt),
        ["nHair/Convert Selection/" + item], HR + HC + 'cmds.select(folt[:2])\nmel.eval("%s")\n' % rt + HRQ)
for rt, item in (("DisplayHairCurves", "All Curves"), ("DisplayCurrentHairCurves", "Current Position"),
                 ("DisplayHairCurvesStart", "Start Position"), ("DisplayHairCurvesRestPosition", "Rest Position"),
                 ("DisplayHairCurvesCurrentAndStart", "Current and Start"), ("DisplayHairCurvesCurrentAndRest", "Current and Rest")):
    add("nh16_display_" + item.lower().replace(" ", "_"), "nHair > Display > %s (%s) of a hair system." % (item, rt), ["nHair/Display/" + item],
        HR + HC + 'cmds.select(hs)\nmel.eval("%s")\n' % rt + 'out_v = sorted((c, cmds.getAttr(c + ".visibility")) for c in cmds.ls(type="nurbsCurve"))\n',
        unverified=GUI % "displayHairCurves (batch 15's headless runs failed)")
DYN = 'c = cmds.curve(n="strand", d=3, p=[(0, 0, 0), (0.5, 1, 0), (-0.5, 2, 0.3), (0, 3, 0)])\ncmds.select(c)\n'
add("nh_make_curves_dynamic", "nHair > Make Selected Curves Dynamic (MakeCurvesDynamic, default options) of a selected curve.",
    ["nHair/Make Selected Curves Dynamic"], DYN + 'mel.eval("MakeCurvesDynamic")\nout_hs = cmds.ls(type="hairSystem")\nout_f = len(cmds.ls(type="follicle"))\n' + TOPT)
add("nh_add_output_curves", "nHair > Add Output Curves to Hair (AddCurvesToHairSystem) of a selected hair system.",
    ["nHair/Add Output Curves to Hair"], HR + 'cmds.select(hs)\nmel.eval("AddCurvesToHairSystem")\nout_nc = len(cmds.ls(type="nurbsCurve"))\n' + TOPT)
add("nh_new_hair_system", "nHair > Assign Hair System > New Hair System (assignHairSystem \"\") of selected follicles.",
    ["nHair/Assign Hair System/New Hair System"], HR + HC + 'cmds.select(folt[:2])\nmel.eval(\'assignHairSystem ""\')\nout_hs = sorted(cmds.ls(type="hairSystem"))\n'
    'out_c = sorted(set(str((cmds.listConnections(f, type="hairSystem") or [None])[0]) for f in fol))\n')
add("nh_transplant_hair", "nHair > Transplant Hair (TransplantHair, default options): the hair system, then a new surface.",
    ["nHair/Transplant Hair"], HR + 'p2 = cmds.polyPlane(n="scalp2", w=2, h=2, sx=2, sy=2)[0]\ncmds.move(3, 0, 0, p2)\ncmds.select(hs, p2)\n'
    'mel.eval("TransplantHair")\nout_f = len(cmds.ls(type="follicle"))\nout_par = sorted(set(cmds.listConnections(f + ".inputMesh", shapes=True)[0] for f in cmds.ls(type="follicle") if cmds.listConnections(f + ".inputMesh")))\n')
NC1 = CL + 'cmds.select(pl + ".vtx[0:4]")\nmel.eval("nConstraintComponent")\ndc = cmds.ls(type="dynamicConstraint")[0]\n'
add("ncn_replace_members", "nConstraint > Replace Members (nConstraintReplaceMembers) with two other vertices.", ["nConstraint/Replace Members"],
    NC1 + 'cmds.select("dynamicConstraint1", pl + ".vtx[20:21]")\nmel.eval("nConstraintReplaceMembers")\n'
    'cmds.select("dynamicConstraint1")\nmel.eval("nConstraintSelectMembers")\nout_mem = cmds.ls(sl=True, flatten=True)\n')
PT = 'pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]\n'
add("fs_volume_axis", "Fields/Solvers > Volume Axis (VolumeAxis, default options) of a selected particle object.", ["Fields/Solvers/Volume Axis"],
    PT + 'cmds.select(pt)\nmel.eval("VolumeAxis")\nout_f = cmds.ls(type="volumeAxisField")\nout_c = cmds.listConnections(cmds.listRelatives(pt, shapes=True)[0], type="volumeAxisField")\n' + TOPT)
add("fs16_use_selected_as_source", "Fields/Solvers > Use Selected as Source of Field (AttachSelectedAsSourceField): a sphere, then a field.",
    ["Fields/Solvers/Use Selected as Source"], 's = cmds.polySphere(n="ball")[0]\nf = cmds.radial(n="rad")[0]\ncmds.select(s, f)\n'
    'mel.eval("AttachSelectedAsSourceField")\nout_p = cmds.listRelatives(f, parent=True)\n' + TOPT,
    unverified=GUI % "addDynamic (batch 15's headless run failed)")
add("fs_assign_to_selected", "Fields/Solvers > Assign to Selected (AffectSelectedObject): a particle object, then a field.",
    ["Fields/Solvers/Assign to Selected"], PT + 'f = cmds.gravity(n="grav")[0]\ncmds.select(pt, f)\nmel.eval("AffectSelectedObject")\n'
    'out_c = cmds.listConnections(cmds.listRelatives(pt, shapes=True)[0], type="gravityField")\n')
add("fs_initial_state_selected", "Fields/Solvers > Initial State > Set for Selected (setDynStartState) after moving a particle at frame 5.",
    ["Fields/Solvers/Initial State/Set for Selected"], PT + 'cmds.currentTime(5)\ncmds.particle(pt, e=True, order=1, attribute="position", vectorValue=(2, 3, 4))\n'
    'cmds.select(pt)\nmel.eval("setDynStartState")\ncmds.currentTime(1)\nout_p1 = [round(v, 4) for v in cmds.particle(pt, q=True, order=1, attribute="position")]\n')
add("fs_initial_state_clear", "Fields/Solvers > Initial State > Clear Initial State (clearDynStartState) after Set for Selected.",
    ["Fields/Solvers/Initial State/Clear Initial State"], PT + 'cmds.currentTime(5)\ncmds.particle(pt, e=True, order=1, attribute="position", vectorValue=(2, 3, 4))\n'
    'cmds.select(pt)\nmel.eval("setDynStartState")\ncmds.select(pt)\nmel.eval("clearDynStartState")\ncmds.currentTime(1)\n'
    'out_n = cmds.particle(pt, q=True, count=True)\n')
CLQ = 'out_pts = [[round(v, 4) for v in cmds.pointPosition(pl + ".vtx[%d]" % i, world=True)] for i in (0, 12, 24)]\n'
add("fs_initial_state_from_mesh", "Fields/Solvers > Initial State > Set From Mesh (SetNClothStartFromMesh): a moved copy, then the cloth.",
    ["Fields/Solvers/Initial State/Set From Mesh"], CL + 'r = cmds.polyPlane(n="shapeMesh", w=2, h=2, sx=4, sy=4)[0]\ncmds.move(0, 3, 0, r)\n'
    'cmds.select(r, pl)\nmel.eval("SetNClothStartFromMesh")\n' + CLQ + TOPT)
add("fs_relax_initial_state", "Fields/Solvers > Initial State > Relax Initial State (RelaxInitialState, default options) of a cloth.",
    ["Fields/Solvers/Initial State/Relax Initial State"], CL + 'cmds.select(pl)\nmel.eval("RelaxInitialState")\n' + CLQ, tol={"pos": 1e-3})
add("fs_resolve_interpenetration", "Fields/Solvers > Initial State > Resolve Interpenetration (ResolveInterpenetration, default options) of a cloth.",
    ["Fields/Solvers/Initial State/Resolve Interpenetration"], CL + 'cmds.select(pl)\nmel.eval("ResolveInterpenetration")\n' + CLQ, tol={"pos": 1e-3})
add("fs_set_initial_state", "Fields/Solvers > Initial State > Set Initial State (SetInitialState) of a fluid container at frame 3.",
    ["Fields/Solvers/Initial State/Set Initial State"], FL + 'cmds.select(ft)\nmel.eval("SetInitialState")\n'
    'out_ic = cmds.listConnections(fs + ".inputData", source=True, destination=False) if cmds.attributeQuery("inputData", node=fs, exists=True) else None\n'
    'out_ic2 = sorted(set(cmds.nodeType(n) for n in cmds.listConnections(fs, source=True, destination=False) or []))\n')
add("fs_new_solver", "Fields/Solvers > Assign Solver > New Solver (assignNSolver \"\") of a selected cloth.", ["Fields/Solvers/Assign Solver/New Solver"],
    CL + 'cmds.select(pl)\nmel.eval(\'assignNSolver ""\')\nout_nu = sorted(cmds.ls(type="nucleus"))\nout_c = cmds.listConnections(cs, type="nucleus")\n')
for rt, item in (("Fireworks", "Fireworks"), ("Shatter", "Shatter")):
    setup = '' if rt == "Fireworks" else 'b = cmds.polyCube(n="box", sx=2, sy=2, sz=2)[0]\ncmds.select(b)\n'
    add("ef_" + rt.lower(), "Effects > %s (%s, default options)." % (item, rt), ["Effects/" + item],
        setup + 'mel.eval("%s")\n' % rt + TOPT + 'out_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(dag=True, shapes=True)) - {"camera"})\n',
        skip=["uvs", "points"])
add("ef16_create_curve_flow", "Effects > Flow > Create Curve Flow (CurveFlow, default options) along a selected curve.", ["Effects/Flow/Create Curve Flow"],
    'c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (2, 2, 0), (4, 0, 0), (6, 2, 0)])\ncmds.select(c)\nmel.eval("CurveFlow")\n' + TOPT,
    unverified=GUI % "performDynamicsClipEffects Flow (batch 15's headless run failed)")
add("ef_delete_selected_flow", "Effects > Flow > Delete Selected Flow (DeleteSurfaceFlow) of a selected surface flow.", ["Effects/Flow/Delete Selected Flow"],
    's = cmds.nurbsPlane(n="surf", w=4, u=4, v=4)[0]\ncmds.select(s)\nmel.eval("CreateSurfaceFlow") if mel.eval(\'exists "CreateSurfaceFlow"\') else None\n'
    'g = [t for t in cmds.ls(transforms=True) if "Flow" in t or "flow" in t]\ncmds.select(g[:1])\nmel.eval("DeleteSurfaceFlow")\n' + TOPT)
add("ef16_smoke", "Effects > Smoke (Smoke, default options) of a selected sphere.", ["Effects/Smoke"],
    's = cmds.polySphere(n="ball")[0]\ncmds.select(s)\nmel.eval("Smoke")\n' + TOPT, unverified=GUI % "the Smoke sprite images (batch 15's headless run failed)")

# --- Caches -----------------------------------------------------------------------------------------------------------
CACHE = FD + ('import shutil\nC = os.path.join(D, "cache_%s")\nshutil.rmtree(C, ignore_errors=True)\nos.makedirs(C)\n'
              'cmds.playbackOptions(min=1, max=5, animationStartTime=1, animationEndTime=5)\n'
              '_rule = cmds.workspace(fileRuleEntry="fileCache")\ncmds.workspace(fileRule=["fileCache", C])\n')
# Maya's cache options write to the project's fileCache folder: the scenarios point it at their own folder, then back
CEND = 'cmds.workspace(fileRule=["fileCache", _rule])\n'
GC = ('b = cmds.polyCube(n="box")[0]\n'
      'bend = cmds.nonLinear(b, type="bend", curvature=0)\ncmds.setKeyframe(bend[0], attribute="curvature", t=1, v=0)\n'
      'cmds.setKeyframe(bend[0], attribute="curvature", t=5, v=90)\ncmds.select(b)\n')
CFQ = 'out_cf = sorted(cmds.ls(type="cacheFile"))\nout_en = [cmds.getAttr(n + ".enable") for n in out_cf]\nout_hc = sorted(cmds.ls(type="historySwitch"))\n'
add("ca_geometry_cache_create", "Cache > Geometry Cache > Create New Cache (geometryCache, default options) of a bent, keyed cube.",
    ["Cache/Geometry Cache/Create New Cache"], CACHE % "gc_create" + GC + 'mel.eval("geometryCache")\n' + CFQ +
    'cmds.currentTime(3)\nout_p3 = [round(v, 4) for v in cmds.pointPosition(b + ".vtx[2]", world=True)]\ncmds.currentTime(1)\n',
    tol={"pos": 1e-3, "out": 1e-3})
GCM = CACHE + GC + 'mel.eval("geometryCache")\ncmds.select(b)\n'
for rt, item, extra in (("geometryExportCache", "Export Cache", ""), ("DisableAllGeometryCache", "Disable All Caches On Selected", ""),
                        ("EnableAllGeometryCache", "Enable All Caches On Selected", 'mel.eval("DisableAllGeometryCache")\ncmds.select(b)\n'),
                        ("geometryReplaceCache", "Replace Cache", ""), ("geometryMergeCache", "Merge Caches", ""),
                        ("deleteGeometryCache", "Delete Cache", ""), ("geometryAppendCache", "Append to Cache", 'cmds.playbackOptions(max=8, animationEndTime=8)\n'),
                        ("geometryReplaceCacheFrames", "Replace Cache Frame", 'cmds.currentTime(3)\n'),
                        ("geometryDeleteCacheFrames", "Delete Cache Frame", 'cmds.currentTime(3)\n'),
                        ("deleteHistoryAheadOfGeomCache", "Delete History Ahead of Cache", "")):
    add("ca_gc_" + rt.lower(), "Cache > Geometry Cache > %s (%s, default options) of a cached cube." % (item, rt),
        ["Cache/Geometry Cache/" + item], GCM % ("gc_" + rt.lower()) + extra + 'mel.eval("%s")\n' % rt + CFQ +
        'out_hist = sorted(set(cmds.nodeType(n) for n in cmds.listHistory(b) or []))\n', tol={"pos": 1e-3})
NCA = CACHE + CL + 'cmds.select(pl)\nmel.eval("nClothCache")\ncmds.select(pl)\n'
NCQ2 = CFQ + 'out_cb = sorted(cmds.ls(type="cacheBlend"))\n'
add("nc_create_ncloth_cache", "nCache > Create New Cache > nObject (nClothCache, default options) of a cloth over frames 1-5.",
    ["nCache/Create New Cache/nObject"], CACHE % "nc_create" + CL + 'cmds.select(pl)\nmel.eval("nClothCache")\n' + NCQ2 + CLQ, tol={"pos": 1e-3})
for rt, item, extra in (("nClothMergeCache", "Merge Caches/nObject", ""), ("nClothReplaceCache", "Replace Caches/nObject", ""),
                        ("EnableAllCaches", "Enable All Caches on Selected", 'mel.eval("DisableAllCaches")\ncmds.select(pl)\n'),
                        ("DisableAllCaches", "Disable All Caches on Selected", ""),
                        ("cacheAppend", "Append to Cache", 'cmds.playbackOptions(max=8, animationEndTime=8)\n'),
                        ("fluidDeleteCache", "Delete Cache", ""), ("replaceCacheFrames", "Replace Cache Frame", 'cmds.currentTime(3)\n'),
                        ("fluidDeleteCacheFrames", "Delete Cache Frame", 'cmds.currentTime(3)\n'),
                        ("MoveCacheToInput", "Transfer Cache To Input Mesh", 'cmds.currentTime(4)\n')):
    add("nc_" + rt.lower(), "nCache > %s (%s, default options) of a cached cloth." % (item.replace("/", " > "), rt), ["nCache/" + item],
        NCA % ("nc_" + rt.lower()) + extra + 'mel.eval("%s")\n' % rt + NCQ2 + TOPT, tol={"pos": 1e-3})
FLC = CACHE + FL + 'cmds.select(ft)\n'
add("nc_create_fluid_cache", "nCache > Create New Cache > Maya Fluid (CreateFluidCache, default options) of a 3D container.",
    ["nCache/Create New Cache/Maya Fluid"], FLC % "fl_create" + 'mel.eval("CreateFluidCache")\n' + CFQ)
for rt, item in (("fluidMergeCache", "Merge Caches/Maya Fluid"), ("fluidReplaceCache", "Replace Caches/Maya Fluid")):
    add("nc_" + rt.lower(), "nCache > %s (%s, default options) of a cached 3D container." % (item.replace("/", " > "), rt), ["nCache/" + item],
        FLC % ("nc_" + rt.lower()) + 'mel.eval("CreateFluidCache")\ncmds.select(ft)\nmel.eval("%s")\n' % rt + CFQ)
add("nc_particle_disk_cache", "nCache > Create Particle Disk Cache (CreateParticleDiskCache, default options) of a particle emitter.",
    ["nCache/Create Particle Disk Cache"], CACHE % "pdc" + 'mel.eval("NCreateEmitter")\nmel.eval("CreateParticleDiskCache")\n'
    'out_pdc = cmds.dynGlobals(q=True, active=True) if hasattr(cmds, "dynGlobals") else None\nout_dg = cmds.ls(type="dynGlobals")\n')
for rt, item in (("EnableMemoryCaching", "Enable"), ("DisableMemoryCaching", "Disable"), ("DeleteMemoryCaching", "Delete")):
    add("nc_memory_" + item.lower(), "nCache > Memory Caching > %s (%s) of a selected particle object." % (item, rt), ["nCache/Memory Caching/" + item],
        PT + 'ps = cmds.listRelatives(pt, shapes=True)[0]\ncmds.select(pt)\n' + ('mel.eval("EnableMemoryCaching")\ncmds.select(pt)\n' if item != "Enable" else '') +
        'mel.eval("%s")\nout_cd = cmds.getAttr(ps + ".cacheData")\n' % rt)

# --- Render / Stereo --------------------------------------------------------------------------------------------------
add("rn_set_nurbs_tessellation", "Render > Set NURBS Tessellation (PerformTessellationSetup, default options) of a selected NURBS sphere.",
    ["Render/Set NURBS Tessellation"], 's = cmds.sphere(n="ns")[0]\nsh = cmds.listRelatives(s, shapes=True)[0]\ncmds.select(s)\nmel.eval("PerformTessellationSetup")\n'
    'out_tess = [cmds.getAttr(sh + "." + a) for a in ("modeU", "numberU", "modeV", "numberV", "smoothEdge", "useChordHeight", "useChordHeightRatio", "chordHeightRatio", "edgeSwap", "explicitTessellationAttributes", "curvatureTolerance", "uDivisionsFactor", "vDivisionsFactor")]\n')
ST = 'cmds.loadPlugin("stereoCamera", quiet=True)\nfrom maya.app.stereo import stereoCameraRig\nrig = stereoCameraRig.createStereoCameraRig("StereoCamera")\n'
STQ2 = 'out_cs = sorted(cmds.ls(type="cameraSet"))\nout_l = sorted(cmds.listConnections(rig[0], type="cameraSet") or [])\n' + TOPT
add("st_make_links", "Stereo > Make Links (MakeStereoLinks): a stereo rig and a camera set selected.", ["Stereo/Make Links"],
    ST + 'cs = cmds.createNode("cameraSet", n="camSet")\ncmds.select(rig[0], cs)\nmel.eval("MakeStereoLinks")\n' + STQ2)
add("st_break_links", "Stereo > Break Links (BreakStereoRigs) after Make Links.", ["Stereo/Break Links"],
    ST + 'cs = cmds.createNode("cameraSet", n="camSet")\ncmds.select(rig[0], cs)\nmel.eval("MakeStereoLinks")\ncmds.select(rig[0], cs)\nmel.eval("BreakStereoRigs")\n' + STQ2)

# --- Graph Editor / Dope Sheet key selection --------------------------------------------------------------------------
KY = ('b = cmds.polyCube(n="box")[0]\nfor t, v in ((1, 0), (10, 5), (20, 2)):\n    cmds.setKeyframe(b, attribute="tx", t=t, v=v)\n    cmds.setKeyframe(b, attribute="ry", t=t, v=v * 10)\n')
KSQ = ('out_sk = sorted(cmds.keyframe(q=True, selected=True, name=True) or [])\nout_kt = cmds.keyframe(q=True, selected=True, timeChange=True)\n'
       'out_it = cmds.keyframe(q=True, selected=True, indexValue=True)\n')
for slug, item, call in (("all", "All", 'cmds.selectKey(b)\n'),
                         ("curve", "Curve", 'cmds.selectKey(b + "_translateX")\n'),
                         ("key", "Key", 'cmds.selectKey(b + "_translateX", time=(10, 10), keyframe=True)\n'),
                         ("in_tangent", "In Tangent", 'cmds.selectKey(b + "_translateX", time=(10, 10), inTangent=True)\n'),
                         ("out_tangent", "Out Tangent", 'cmds.selectKey(b + "_translateX", time=(10, 10), outTangent=True)\n')):
    add("ge16_select_" + slug, "Graph Editor > Select > %s (%s)." % (item, call.strip().replace("cmds.", "")), ["Graph Editor/Select/" + item],
        KY + call + KSQ, mel=False)

# --- UV Editor --------------------------------------------------------------------------------------------------------
SH2 = ('p = cmds.polyPlane(n="pl", w=2, h=1, sx=2, sy=1)[0]\ncmds.polyProjection(p + ".f[*]", type="Planar", md="y")\n'
       'cmds.polyMapCut(p + ".e[1]")\n')
UVQ = 'out_uv = [[round(v, 4) for v in cmds.polyEditUV(p + ".map[%d]" % i, q=True)] for i in range(cmds.polyEvaluate(p, uvcoord=True))]\n'
for rt, item in (("texSnapStackShells", "Snap and Stack"), ("texStackShells({})", "Stack Shells")):
    add("uve16_" + rt.split("(")[0].lower(), "UV Editor > Modify > %s (%s) of the two shells of a cut plane." % (item, rt), ["UV Editor/Modify/" + item],
        SH2 + 'cmds.select(p + ".map[*]")\nmel.eval("%s")\n' % rt + UVQ, tol={"uv": 1e-3, "out": 1e-3},
        unverified=GUI % "getComponentMask reads the UV Editor (an error in headless mayapy, batch 10)")
add("uve16_snap_together", "UV Editor > Modify > Snap Together (UVSnapTogether, default options): two UVs of one shell, then two of the other.",
    ["UV Editor/Modify/Snap Together"], SH2 + 'cmds.select(p + ".map[0]", p + ".map[3]", p + ".map[1]", p + ".map[4]")\nmel.eval("UVSnapTogether")\n' + UVQ,
    tol={"uv": 1e-3, "out": 1e-3})
UINST = ('b = cmds.polyCube(n="box")[0]\ni = cmds.instance(b, n="boxInst")[0]\ncmds.move(2, 0, 0, i)\n')
add("uve_share_uv_instances", "UV Editor > UV Sets > Per Instance Sharing > Share Instances (ShareUVInstances) of an instanced cube.",
    ["UV Editor/UV Sets/Per Instance Sharing/Share Instances"], UINST + 'cmds.select(i)\nmel.eval("ShareUVInstances")\n'
    'out_us = cmds.polyUVSet(b, q=True, allUVSets=True)\nout_sel = cmds.ls(sl=True)\n', unverified=GUI % "per-instance UV sets")
add("uve_select_shared_uv_instances", "UV Editor > UV Sets > Per Instance Sharing > Select Shared Instances (SelectSharedUVInstances).",
    ["UV Editor/UV Sets/Per Instance Sharing/Select Shared Instances"], UINST + 'cmds.select(b)\nmel.eval("SelectSharedUVInstances")\nout_sel = cmds.ls(sl=True)\n',
    unverified=GUI % "per-instance UV sets")
add("uve_make_instance_current", "UV Editor > UV Sets > Per Instance Sharing > Make Selected Instance Current (MakeUVInstanceCurrent).",
    ["UV Editor/UV Sets/Per Instance Sharing/Make Selected Instance Current"], UINST + 'cmds.select(i)\nmel.eval("MakeUVInstanceCurrent")\n'
    'out_us = cmds.polyUVSet(b, q=True, currentUVSet=True)\nout_sel = cmds.ls(sl=True)\n', unverified=GUI % "per-instance UV sets")

# --- Hypershade / Reference Editor / Trax -----------------------------------------------------------------------------
add("hs_convert_to_file_texture", "Hypershade > Edit > Convert to File Texture (Maya Software) (convertSolidTx, the menu's 256x256 default) of a ramp on a plane.",
    ["Hypershade/Edit/Convert to File Texture (Maya Software)"], FD + 'p = cmds.polyPlane(n="pl", w=2, h=2)[0]\nm = cmds.shadingNode("lambert", asShader=True, n="mat")\n'
    'r = cmds.shadingNode("ramp", asTexture=True, n="rmp")\ncmds.connectAttr(r + ".outColor", m + ".color")\ncmds.select(p)\ncmds.hyperShade(assign=m)\n'
    'out_f = cmds.convertSolidTx(m + ".color", p, resolutionX=256, resolutionY=256, fileImageName=os.path.join(D, "conv_ramp.iff"))\n'
    'out_tex = sorted(cmds.ls(textures=True))\nout_mat = sorted(cmds.ls(materials=True))\n')
RF = (FD + 'cmds.file(new=True, force=True)\nb = cmds.polyCube(n="box")[0]\ncmds.move(1, 0, 0, b)\ncmds.file(rename=os.path.join(D, "r16_edits.ma"))\n'
      'src = cmds.file(save=True, type="mayaAscii", force=True)\ncmds.file(new=True, force=True)\ncmds.file(src, reference=True, namespace="prop")\n'
      'rn = cmds.referenceQuery(src, referenceNode=True)\n')
add("ref_save_reference_edits", "Reference Editor > File > Save Reference Edits (file -saveReference) after moving the referenced cube.",
    ["Reference Editor/File/Save Reference Edits"], RF + 'cmds.move(0, 3, 0, "prop:box")\ncmds.file(src, saveReference=True, referenceNode=rn)\n'
    'out_edits = len(cmds.referenceQuery(rn, editStrings=True) or [])\ncmds.file(new=True, force=True)\ncmds.file(src, open=True, force=True)\n'
    'out_pos = [round(v, 4) for v in cmds.xform("box", q=True, ws=True, t=True)]\ncmds.file(new=True, force=True)\n', mel=False)
CLIP2 = CLIP + 'cmds.select(c)\n'
add("tx_constraint_clip", "Trax Editor > Create > Constraint Clip (CreateConstraintClip, default options) of a point-constrained cube in a character.",
    ["Trax Editor/Create/Constraint Clip"], 'c = cmds.polyCube(n="box")[0]\nl = cmds.spaceLocator(n="drv")[0]\ncmds.pointConstraint(l, c)\n'
    'ch = cmds.character(c + ".translateX", c + ".translateY", c + ".translateZ", n="char1")\ncmds.select(c)\nmel.eval("CreateConstraintClip")\n'
    'out_all = cmds.clip(q=True, allClips=True)\n' + TOPT)
add("tx_expression_clip", "Trax Editor > Create > Expression Clip (CreateExpressionClip, default options) of an expression-driven cube in a character.",
    ["Trax Editor/Create/Expression Clip"], 'c = cmds.polyCube(n="box")[0]\ncmds.expression(s="box.translateX = frame * 0.5", n="ex")\n'
    'ch = cmds.character(c + ".translateX", n="char1")\ncmds.select(c)\nmel.eval("CreateExpressionClip")\nout_all = cmds.clip(q=True, allClips=True)\n' + TOPT)
add("tx_split", "Trax Editor > Edit > Split (clip -split 12) of a 1-24 clip.", ["Trax Editor/Edit/Split"],
    CLIP + 'cmds.clip(ch, split=12, name=cl[0])\nout_all = sorted(cmds.clip(q=True, allClips=True))\n'
    'out_x6 = cmds.getAttr(c + ".translateX", time=6)\nout_x18 = cmds.getAttr(c + ".translateX", time=18)\n', mel=False)
add("hs_export_selected_network", "Hypershade > File > Export Selected Network (HypershadeExportSelectedNetwork) of a selected material.",
    ["Hypershade/File/Export Selected Network"], 'm = cmds.shadingNode("lambert", asShader=True, n="matA")\ncmds.select(m)\n'
    'mel.eval("HypershadeExportSelectedNetwork")\nout_mat = sorted(cmds.ls(materials=True))\n',
    unverified=GUI % "hyperShadePanelMenuCommand isn't in headless mayapy; it opens a file dialog")


# headless mayapy can't record these (filled in after the first recording)
DROP = {"tx_split"}   # clip -split: headless mayapy rejects every clip name ("No clip with specified name")


# rows whose headless recording shows no change (the menu command needs the UI): GUI recording
NOOP = "no change in headless mayapy (%s): record in GUI Maya (gui_record.py)"
UNV = {"ed_lod_generate_meshes": NOOP % "no lodGroup", "mo_subdiv_to_nurbs": NOOP % "no NURBS surface",
       "mo_type_to_curves": NOOP % "no curves", "mo_texture_to_geometry": NOOP % "the plane unchanged",
       "cu_move_seam": NOOP % "the curve point pick", "su_move_seam": NOOP % "the isoparm pick",
       "df_jiggle_disk_cache": NOOP % "no diskCache", "ge_loopbrushanimation": NOOP % "no brush animation",
       "ge_makebrushspring": NOOP % "no brush spring", "ge_bakespringanimation": NOOP % "no baked keys",
       "ef_shatter": NOOP % "the cube not shattered", "nc_create_fluid_cache": NOOP % "no fluid cacheFile",
       "nc_fluidmergecache": NOOP % "no fluid cacheFile", "nc_fluidreplacecache": NOOP % "no fluid cacheFile",
       "st_make_links": NOOP % "no camera set link", "st_break_links": NOOP % "no camera set link"}


def main():
    start = 2600
    for i, (slug, desc, menu, body, mel, extra) in enumerate(SPECS):
        n = start + i
        if slug in DROP:
            continue
        if "_rule = cmds.workspace" in body:
            body += CEND
        name = "%d_%s.py" % (n, slug)
        parity = {"tol": extra.get("tol", {}), "skip": extra.get("skip", ["uvs"]), "menu": menu}
        if slug in UNV and not extra.get("unverified"):
            extra = dict(extra, unverified=UNV[slug])
        for key in ("dump", "unverified", "limit"):
            if extra.get(key):
                parity[key] = extra[key]
        head = '"""%s"""\nPARITY = %r\n\nimport maya.cmds as cmds\n' % (desc, parity)
        if mel:
            head += "import maya.mel as mel\n"
        with open(os.path.join(OUT, name), "w") as f:
            f.write(head + "\n" + body)
    print(len(SPECS), "scenarios", start, "-", start + len(SPECS) - 1)


if __name__ == "__main__" and "--notes" not in sys.argv:
    main()


# --- report_batch16.md notes ------------------------------------------------------------------------------------------
# items of batch 15's "Not attempted yet" that, on a second look, only open a window / tool or change UI state
NOT_SCRIPTABLE16 = {
    "File/Save Preferences": "writes the user preferences (savePrefs; no scene result)",
    "Create/Cameras/Multi Stereo Rig": "opens the Custom Multi Rig tool window (cameraSetTool.createIt)",
    "Stereo/Create/Multi Stereo Rig": "opens the Custom Multi Rig tool window (cameraSetTool.createIt)",
    "Display/Polygons/Metadata/Visualize Metadata": "viewport display toggle (toggleMetadata)",
    "Mesh Display/Modify Current Set": "opens the colour set modify dialog (colorSetEditCmd modify)",
    "Mesh Display/Edit Assigned Set": "opens the bake set in the Attribute Editor (polyOpenBakeSetAE)",
    "Deform/Wrinkle": "interactive tool (setToolTo wrinkleCtx)",
    "Deform/Jiggle/Jiggle Disk Cache Attributes": "opens the disk cache attributes window (globalDiskCacheControl)",
    "Deform/Blend Shape/Edit Normalization Groups": "opens the normalization groups window (editNormalizationGroups)",
    "UV/Best Plane": "interactive tool (polyBestPlaneTexturingTool)",
    "UV Editor/Create/Best Plane": "interactive tool (polyBestPlaneTexturingTool)",
    "UV Editor/Modify/Symmetrize": "interactive tool (the UV Symmetrize brush)",
    "UV Editor/Modify/Warp Image": "opens the Warp Image options window (performPolyWarpImage 1 for the item too)",
    "Generate/Make Paintable": "sets the Paint Effects tool's paint canvas (tool state)",
    "Generate/Get Settings from Selected Stroke": "copies a stroke's brush into the Paint Effects template brush (tool state)",
    "Generate/Mesh Quality Attributes": "opens the Paint Effects mesh quality window (paintEffectsMeshQuality)",
    "Generate/Preset Blending": "Visor preset blending window / option (brushPresetBlendWin, checkPresetBlend)",
    "Skeleton/Enable IK/FK Control": "global IK/FK manipulator toggle (UI option, no runtime command)",
    "Control/Set Current Character Set": "submenu of the character sets (the current character, UI state for the key hotkeys)",
    "Key/Set Current Character Set": "submenu of the character sets (the current character, UI state for the key hotkeys)",
    "Audio/Mute": "Time Slider sound mute (UI state)",
    "Audio/Adjust Volume": "opens a volume slider dialog",
    "Lighting/Shading/Assign Favorite Material": "submenu of the user's Hypershade favourites (preference list)",
    "Render/Export Pre-Compositing": "opens the pre-compositing export dialog (performPrecompExport)",
    "Hypershade/Edit/Edit Texture": "opens the image in an external editor",
    "Hypershade/Edit/Test Texture": "renders a texture test into the Render View (performCompositeTest)",
    "Hypershade/Edit/Render Texture Range": "renders texture frames to image files (performComposite)",
    "Hypershade/Create/2D Textures/2D Normal": "Hypershade create mode for 2D textures (Normal / As Projection / As Stencil): UI option",
    "Shape Editor/Create/Add Combination Target": "acts on the Shape Editor's target selection (performCombinationTargetAdd; batch 15's headless run failed)",
}
# scriptable, still untested (reason)
NOCMD = "no runtime command: the menu item's command string must be read in GUI Maya (menuItem -q -command) first"
LEFT16 = {
    "Modify/Asset/Publish Node": "doPublishNode prompts for the published name (a dialog; batch 15's headless run stopped there)",
    "Trax Editor/Edit/Split": "clip -split: headless mayapy rejects every clip name (\"No clip with specified name\"); needs a GUI recording",
    "nCloth/Convert Texture to Vertex Map/": NOCMD, "nCloth/Convert Vertex to Texture Map/": NOCMD,
    "nConstraint/Convert Texture to Vertex Map/": NOCMD, "nConstraint/Convert Vertex to Texture Map/": NOCMD,
    "Graph Editor/Select/Only Curve": NOCMD, "Graph Editor/Curves/Buffer Curve/Reference": NOCMD,
    "Graph Editor/Keys/Remove Key/": NOCMD, "Dope Sheet/Keys/Remove Key/": NOCMD, "Dope Sheet/Channels/Offset Keys": NOCMD,
    "UV Editor/Select/Filter Selection/": NOCMD, "UV Editor/Modify/Stack and Orient Shells": NOCMD,
    "Shape Editor/Edit/Group": NOCMD, "Shape Editor/Shapes/Merge Targets": NOCMD, "Trax Editor/": NOCMD,
    "Effects/Apply Effect": NOCMD, "Effects/Collide with Effect": NOCMD,
    "Hypershade/Create/Color Utilities/Cpv Color": "no cpvColor node type in this Maya (a renderer plug-in node)",
    "Reference Editor/Proxy/": "the proxy procedures' arguments aren't public (needs a GUI recording of the menu items)",
    "Texturing/Update PSD Networks": "needs a layered Photoshop PSD source file", "Hypershade/Edit/Update PSD Networks": "needs a layered Photoshop PSD source file",
    "Hypershade/Edit/Convert PSD to": "needs a layered Photoshop PSD source file",
}


def notes():
    """Rewrite the "Not scriptable" / "Plug-ins skipped" / "Not attempted yet" sections at the end of report_batch16.md
    (every untested menu item after batches 1-16, gen15's classifier plus NOT_SCRIPTABLE16 / LEFT16)."""
    import json
    sys.path.insert(0, "/DATA/lucylabs/experiments/BlenderDCC/master")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import build_master
    import gen15
    data = json.load(open("/DATA/lucylabs/experiments/BlenderDCC/master/page/data.json"))
    covered = set()
    for f in os.listdir(OUT):
        if f.endswith(".py"):
            covered.update(build_master.scenario_paths(f[:-3]))
    rows = {"not scriptable": [], "plug-in": [], None: []}
    for it in data["items"]:
        if it["kind"] != "menu" or it["parity"] != "untested" or it["id"] in covered:
            continue
        kind, why = gen15.classify(it["id"])
        if kind is None and it["id"] in NOT_SCRIPTABLE16:
            kind, why = "not scriptable", NOT_SCRIPTABLE16[it["id"]]
        if kind is None:
            why = next((w for pre, w in LEFT16.items() if it["id"].startswith(pre)), "")
        rows[kind].append((it["id"], why))
    rep = os.path.join(os.path.dirname(OUT), "report_batch16.md")
    text = open(rep).read().split("\n## Not scriptable")[0].rstrip() + "\n"
    text += ("\n## Not scriptable\n\nUntested menu items that only open a window / editor / tool or change UI state "
             "(no scriptable scene result): record nothing (%d).\n\n" % len(rows["not scriptable"]))
    text += "".join("- %s: %s\n" % r for r in rows["not scriptable"])
    text += ("\n## Plug-ins skipped\n\nHeavy or missing plug-ins (Muscle, MASH, XGen, Bifrost, mayaUsd, HumanIK, live "
             "links) (%d).\n\n" % len(rows["plug-in"]))
    text += "".join("- %s: %s\n" % r for r in rows["plug-in"])
    text += "\n## Not attempted yet\n\nScriptable but still untested (%d).\n\n" % len(rows[None])
    text += "".join("- %s: %s\n" % r if r[1] else "- %s\n" % r[0] for r in rows[None])
    open(rep, "w").write(text)
    print({k or "later": len(v) for k, v in rows.items()})


if __name__ == "__main__" and "--notes" in sys.argv:
    notes()
