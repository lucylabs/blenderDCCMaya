"""Generate batch-14 parity scenarios (2200+) into parity/scenarios/.

Untested Maya menu items (master/page/data.json minus every scenario's menu paths) that a script can exercise: File >
Create Reference / Import / Export and the Reference Editor (scene files written by the scenario itself under
parity/files/b14: Maya writes .ma, the kit the same path with .blend), Create / Modify > Asset, Display (polygon,
NURBS, joint / IK handle sizes, object display, Hide / Show of deformer types), Graph Editor / Dope Sheet key removal and
mute, Playback ranges, Hypershade switch / glow / render pass nodes and Delete / Select All by Type, Shape Editor,
Texturing, plus "ov14_" non-default option variants of Edit > Duplicate / Group / Parent and Modify > Freeze / Reset /
Center Pivot / Match Transformations / Add Attribute / Search and Replace Names, and Layer Editor / Channel Box / Render
Settings items (not in the master list: their editor menus aren't dumped). A menu item runs its runtime command
(maya.mel) or the command the menu item runs, with Maya's menu defaults; rows whose runtime command acts on UI state
(a headless no-op) are marked ``unverified`` for a GUI recording (gui_record.py)."""
import os

OUT = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
GUI = "the runtime command acts on UI state (%s): record in GUI Maya (gui_record.py)"
SPECS = []   # (slug, desc, menu, body, mel, extra)


def add(slug, desc, menu, body, mel=False, **extra):
    SPECS.append((slug, desc, menu, body, mel, extra))


CUBE = 'b = cmds.polyCube(n="box")[0]\nshp = cmds.listRelatives(b, shapes=True)[0]\n'
TOPT = 'out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))\n'

# --- File > Reference / Import / Export, Reference Editor ----------------------------------------------------------------
FD = ('import os\nD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b14")\n'
      'os.makedirs(D, exist_ok=True)\n')
# a source scene: box at x, ball at y 2; saved as files/b14/<name>.ma (the kit: .blend), then a new scene
SRC = ('cmds.file(new=True, force=True)\nb = cmds.polyCube(n="box")[0]\ncmds.move(%s, 0, 0, b)\ns = cmds.polySphere(n="ball")[0]\n'
       'cmds.move(0, 2, 0, s)\n%scmds.file(rename=os.path.join(D, "%s.ma"))\n%s = cmds.file(save=True, type="mayaAscii", force=True)\n')
NEW = 'cmds.file(new=True, force=True)\n'


def src(name, x=1, var="p", extra=""):
    return SRC % (x, extra, name, var)


REF = 'cmds.file(p, reference=True, namespace="prop")\nrn = cmds.referenceQuery(p, referenceNode=True)\n'
RQ = 'out_loaded = cmds.referenceQuery(rn, isLoaded=True)\nout_refs = len(cmds.file(q=True, reference=True))\n'
add("fi_create_reference", "File > Create Reference (file -reference -namespace prop) of a saved scene: namespaced nodes, reference node.",
    ["File/Create Reference...", "Reference Editor/File/Create Reference..."], FD + src("r_create") + NEW + REF + TOPT + RQ +
    'out_rn = rn\nout_ns = cmds.referenceQuery(rn, namespace=True)\nout_file = os.path.splitext(os.path.basename(cmds.referenceQuery(rn, filename=True)))[0]\n'
    'out_isref = cmds.referenceQuery("prop:box", isNodeReferenced=True)\nout_tr = cmds.getAttr("prop:box.translate")\n')
add("ref_unload", "Reference Editor > Reference > Unload Reference (file -unloadReference): the referenced nodes go.",
    ["Reference Editor/Reference/Unload Reference"], FD + src("r_unload") + NEW + REF + 'cmds.file(unloadReference=rn)\n' + TOPT + RQ)
add("ref_reload", "Reference Editor > Reference > Reload Reference (file -loadReference) after unloading, an edit made before kept.",
    ["Reference Editor/Reference/Reload Reference"], FD + src("r_reload") + NEW + REF + 'cmds.setAttr("prop:box.translateX", 5)\n'
    'cmds.file(unloadReference=rn)\ncmds.file(loadReference=rn)\n' + TOPT + RQ + 'out_tx = cmds.getAttr("prop:box.translateX")\n')
add("ref_remove", "Reference Editor > Reference > Remove Reference (file -removeReference): nodes and namespace go.",
    ["Reference Editor/Reference/Remove Reference"], FD + src("r_remove") + NEW + REF + 'cmds.polyCone(n="cone")\n'
    'cmds.file(p, removeReference=True)\n' + TOPT + 'out_refs = cmds.file(q=True, reference=True)\n'
    'out_ns = cmds.namespace(exists="prop")\n')
add("ref_import_objects", "Reference Editor > File > Import Objects from Reference (file -importReference): the nodes become local.",
    ["Reference Editor/File/Import Objects from Reference"], FD + src("r_import") + NEW + REF + 'cmds.setAttr("prop:ball.translateY", 4)\n'
    'cmds.file(p, importReference=True)\n' + TOPT + 'out_refs = cmds.file(q=True, reference=True)\n'
    'out_isref = cmds.referenceQuery("prop:box", isNodeReferenced=True)\nout_ty = cmds.getAttr("prop:ball.translateY")\n')
add("ref_duplicate", "Reference Editor > Reference > Duplicate Reference (the same file referenced again): namespace prop1, propRN1.",
    ["Reference Editor/Reference/Duplicate Reference"], FD + src("r_dup") + NEW + REF + 'cmds.file(p, reference=True, namespace="prop")\n'
    + TOPT + 'out_rns = sorted(n for n in cmds.ls(type="reference") if n != "sharedReferenceNode")\n'
    'out_ns = sorted(cmds.referenceQuery(n, namespace=True) for n in out_rns)\n')
add("ref_replace", "Reference Editor > Reference > Replace Reference (file -loadReference rn <other file>): the edit applied again.",
    ["Reference Editor/Reference/Replace Reference"], FD + src("r_repl_b", x=4, var="p2", extra='cmds.polyCone(n="cone")\n')
    + src("r_repl_a") + NEW + REF + 'cmds.setAttr("prop:ball.translateY", 7)\ncmds.file(p2, loadReference=rn)\n' + TOPT + RQ +
    'out_file = os.path.splitext(os.path.basename(cmds.referenceQuery(rn, filename=True)))[0]\n'
    'out_tx = cmds.getAttr("prop:box.translateX")\nout_ty = cmds.getAttr("prop:ball.translateY")\n')
LOCKTRY = ('try:\n    cmds.setAttr("prop:box.translateX", 3)\n    out_err = False\nexcept RuntimeError:\n    out_err = True\n'
           'out_tx = cmds.getAttr("prop:box.translateX")\n')
add("ref_lock", "Reference Editor > Reference > Lock Reference (unload, reference node .locked on, load): setAttr then fails.",
    ["Reference Editor/Reference/Lock Reference"], FD + src("r_lock") + NEW + REF + 'cmds.file(unloadReference=rn)\n'
    'cmds.setAttr(rn + ".locked", 1)\ncmds.file(loadReference=rn)\nout_locked = cmds.getAttr(rn + ".locked")\n' + LOCKTRY)
add("ref_unlock", "Reference Editor > Reference > Unlock Reference (unload, .locked off, load) of a locked reference: setAttr works.",
    ["Reference Editor/Reference/Unlock Reference"], FD + src("r_unlock") + NEW + REF + 'cmds.file(unloadReference=rn)\n'
    'cmds.setAttr(rn + ".locked", 1)\ncmds.file(loadReference=rn)\ncmds.file(unloadReference=rn)\ncmds.setAttr(rn + ".locked", 0)\n'
    'cmds.file(loadReference=rn)\nout_locked = cmds.getAttr(rn + ".locked")\n' + LOCKTRY)
add("ref_select_file_contents", "Reference Editor > File > Select File Contents (select referenceQuery -nodes): the referenced transforms.",
    ["Reference Editor/File/Select File Contents"], FD + src("r_select") + NEW + REF + 'cmds.polyCone(n="cone")\ncmds.select(clear=True)\n'
    'cmds.select(cmds.referenceQuery(rn, nodes=True))\nout_sel = sorted(cmds.ls(sl=True, type="transform"))\n'
    'cmds.select(out_sel)\n')
add("ref_clean_up", "Reference Editor > File > Clean Up Reference (file -cleanReference on the unloaded reference): the edit goes.",
    ["Reference Editor/File/Clean Up Reference"], FD + src("r_clean") + NEW + REF + 'cmds.setAttr("prop:box.translateX", 5)\n'
    'cmds.file(unloadReference=rn)\ncmds.file(cleanReference=rn)\ncmds.file(loadReference=rn)\nout_tx = cmds.getAttr("prop:box.translateX")\n' + RQ)
add("ref_list_edits", "Reference Editor > File > List Reference Edits (referenceQuery -editNodes / -editAttrs, setAttr edits).",
    ["Reference Editor/File/List Reference Edits..."], FD + src("r_list") + NEW + REF + 'cmds.setAttr("prop:box.translateX", 5)\n'
    'cmds.setAttr("prop:ball.translateY", 3)\nout_nodes = sorted(cmds.referenceQuery(rn, editNodes=True, editCommand="setAttr"))\n'
    'out_attrs = sorted(cmds.referenceQuery(rn, editAttrs=True, editCommand="setAttr"))\n')
add("ref_unload_related", "Reference Editor > Reference > Unload Related References (the reference of the selected object).",
    ["Reference Editor/Reference/Unload Related References"], FD + src("r_unrel") + NEW + REF + 'cmds.select("prop:ball")\n'
    'cmds.file(unloadReference=cmds.referenceQuery(cmds.ls(sl=True)[0], referenceNode=True))\n' + TOPT + RQ)
add("ref_load_related", "Reference Editor > Reference > Load Related References after unloading: the nodes are back.",
    ["Reference Editor/Reference/Load Related References"], FD + src("r_ldrel") + NEW + REF + 'cmds.select("prop:ball")\n'
    'r = cmds.referenceQuery(cmds.ls(sl=True)[0], referenceNode=True)\ncmds.file(unloadReference=r)\ncmds.file(loadReference=r)\n' + TOPT + RQ)
add("fi_export_all_import", "File > Export All (file -exportAll mayaAscii), then File > Import (file -import) into a new scene with a cone.",
    ["File/Export All...", "File/Import..."], FD + 'b = cmds.polyCube(n="box")[0]\ncmds.move(1, 2, 3, b)\ncmds.polySphere(n="ball")\n'
    'p = cmds.file(os.path.join(D, "x_all.ma"), exportAll=True, type="mayaAscii", force=True)\n' + NEW + 'cmds.polyCone(n="cone")\n'
    'cmds.file(p, i=True)\n' + TOPT + 'out_tr = cmds.getAttr("box.translate")\n')
add("fi_export_selection", "File > Export Selection (file -exportSelected mayaAscii) of the sphere, imported into a new scene.",
    ["File/Export Selection..."], FD + 'b = cmds.polyCube(n="box")[0]\ns = cmds.polySphere(n="ball")[0]\ncmds.move(0, 3, 0, s)\ncmds.select(s)\n'
    'p = cmds.file(os.path.join(D, "x_sel.ma"), exportSelected=True, type="mayaAscii", force=True)\n' + NEW +
    'cmds.file(p, i=True)\n' + TOPT + 'out_ty = cmds.getAttr("ball.translateY")\n')
add("fi_import_namespace", "File > Import (file -import -namespace imp) of an exported cube next to a cube of the same name.",
    ["File/Import..."], FD + 'b = cmds.polyCube(n="box")[0]\ncmds.move(2, 0, 0, b)\n'
    'p = cmds.file(os.path.join(D, "x_ns.ma"), exportAll=True, type="mayaAscii", force=True)\n' + NEW + 'cmds.polyCube(n="box")\n'
    'cmds.file(p, i=True, namespace="imp")\n' + TOPT + 'out_tx = cmds.getAttr("imp:box.translateX")\n')
add("fi_increment_and_save", "File > Increment and Save (IncrementAndSave) of a scene saved as fi_inc.ma: the new scene name.",
    ["File/Increment and Save"], FD + 'cmds.polyCube(n="box")\ncmds.file(rename=os.path.join(D, "fi_inc.ma"))\n'
    'cmds.file(save=True, type="mayaAscii", force=True)\nmel.eval("IncrementAndSave")\n'
    'out_name = os.path.splitext(cmds.file(q=True, shortName=True, sceneName=True))[0]\nout_mod = cmds.file(q=True, modified=True)\n', mel=True)

# --- Create / Modify > Asset ------------------------------------------------------------------------------------------------
AS = ('a = cmds.polyCube(n="box")[0]\nc = cmds.polySphere(n="ball")[0]\ncmds.polyCone(n="cone")\n')
ASQ = 'out_nodes = sorted(cmds.container(ct, q=True, nodeList=True) or [])\n'
add("cr_create_asset", "Create > Asset > Create Asset (container -addNode, the selected objects).", ["Create/Asset/Create Asset"],
    AS + 'cmds.select(a, c)\nct = cmds.container(addNode=cmds.ls(sl=True))\nout_ct = ct\nout_type = cmds.nodeType(ct)\n' + ASQ)
add("cr_create_asset_transform", "Create > Asset > Create Asset with Transform (container -type dagContainer -addNode).",
    ["Create/Asset/Create Asset with Transform"], AS + 'cmds.select(a)\nct = cmds.container(type="dagContainer", addNode=cmds.ls(sl=True))\n'
    'out_ct = ct\nout_type = cmds.nodeType(ct)\n' + ASQ)
ASC = AS + 'ct = cmds.container(n="asset1", addNode=[a])\n'
add("mo_add_to_asset", "Modify > Asset > Add to Asset (container -edit -addNode) of the sphere.", ["Modify/Asset/Add to Asset"],
    ASC + 'cmds.container(ct, edit=True, addNode=[c])\n' + ASQ + 'out_find = cmds.container(q=True, findContainer=[c])\n')
add("mo_remove_from_asset", "Modify > Asset > Remove from Asset (container -edit -removeNode) of the cube.", ["Modify/Asset/Remove from Asset"],
    ASC + 'cmds.container(ct, edit=True, addNode=[c])\ncmds.container(ct, edit=True, removeNode=[a])\n' + ASQ)
add("mo_publish_attributes", "Modify > Asset > Publish Attributes (container -publishAndBind box.translateX boxTx).",
    ["Modify/Asset/Publish Attributes"], ASC + 'cmds.container(ct, edit=True, publishAndBind=[a + ".translateX", "boxTx"])\n'
    'out_bind = cmds.container(ct, q=True, bindAttr=True)\nout_pub = cmds.container(ct, q=True, publishName=True)\n')
add("mo_unpublish_attributes", "Modify > Asset > Unpublish Attributes (container -unbindAndUnpublish) of a published attribute.",
    ["Modify/Asset/Unpublish Attributes"], ASC + 'cmds.container(ct, edit=True, publishAndBind=[a + ".translateX", "boxTx"])\n'
    'cmds.container(ct, edit=True, publishAndBind=[a + ".translateY", "boxTy"])\ncmds.container(ct, edit=True, unbindAndUnpublish=a + ".translateX")\n'
    'out_bind = cmds.container(ct, q=True, bindAttr=True)\n')
add("mo_select_asset_contents", "Modify > Asset > Select Asset Contents (select the asset's members).", ["Modify/Asset/Select Asset Contents"],
    ASC + 'cmds.container(ct, edit=True, addNode=[c])\ncmds.select(clear=True)\ncmds.select(cmds.container(ct, q=True, nodeList=True))\n'
    'out_sel = sorted(cmds.ls(sl=True))\n')
add("ed_delete_all_assets", "Edit > Delete All by Type > Assets (DeleteAllContainers): the assets go, their members stay.",
    ["Edit/Delete All by Type/Assets"], ASC + 'cmds.container(n="asset2", addNode=[c])\nmel.eval("DeleteAllContainers")\n'
    'out_ct = cmds.ls(type="container")\n' + TOPT, mel=True)
add("ed_delete_selected_assets", "Edit > Delete by Type > Assets (DeleteSelectedContainers) of one selected asset.",
    ["Edit/Delete by Type/Assets"], ASC + 'cmds.container(n="asset2", addNode=[c])\ncmds.select("asset2")\nmel.eval("DeleteSelectedContainers")\n'
    'out_ct = cmds.ls(type="container")\n' + TOPT, mel=True)
add("mo_set_current_asset_none", "Modify > Asset > Advanced Assets > Set Current Asset > None (container -edit -current 0).",
    ["Modify/Asset/Advanced Assets/Set Current Asset/None"], ASC + 'cmds.container(ct, edit=True, current=True)\n'
    'out_before = cmds.container(q=True, current=True)\nmel.eval("ClearCurrentContainer")\nout_after = cmds.container(q=True, current=True)\n', mel=True)

# --- Display ---------------------------------------------------------------------------------------------------------------
PDA = ("displayEdges", "displayTriangles", "displayNonPlanar", "displayItemNumbers", "displayUVs", "uvSize")
PD = CUBE + 'cmds.select(b)\ncmds.polyOptions(%s=True)\nout_a = {k: cmds.getAttr(shp + "." + k) for k in %r}\n'
# (the runtime commands' setPolygonDisplaySettings isn't sourced in mayapy: polyOptions with the item's flag)
for flag, item in (("hardEdge", "Hard Edges"), ("displayTriangle", "Face Triangles"), ("displayWarp", "Non-planar Faces")):
    add("dp_poly_" + item.lower().replace(" ", "_").replace("-", "_"), "Display > Polygons > %s (polyOptions -%s) on a selected cube: the mesh display attributes." % (item, flag),
        ["Display/Polygons/" + item], PD % (flag, PDA))
add("dp_poly_uv_size", "Display > Polygons > UV Size (polyOptions -sizeUV 6) on a selected cube.", ["Display/Polygons/UV Size..."],
    CUBE + 'cmds.select(b)\ncmds.polyOptions(sizeUV=6)\nout_v = cmds.polyOptions(b, q=True, sizeUV=True)\n')
add("dp_poly_uv_ids", "Display > Polygons > Component IDs > UVs (polyOptions -displayItemNumbers 0 0 0 1) on a selected cube.",
    ["Display/Polygons/Component IDs/UVs"], CUBE + 'cmds.select(b)\ncmds.polyOptions(displayItemNumbers=(0, 0, 0, 1))\n'
    'out_v = cmds.getAttr(shp + ".displayItemNumbers")\n')
SPH = 's = cmds.sphere(n="ns")[0]\nns = cmds.listRelatives(s, shapes=True)[0]\ncmds.select(s)\n'
add("dp_nurbs_custom_smoothness", "Display > NURBS > Custom Smoothness (CustomNURBSSmoothness, defaults) on a selected NURBS sphere.",
    ["Display/NURBS/Custom Smoothness"], SPH + 'mel.eval("CustomNURBSSmoothness")\n'
    'out_s = [cmds.displaySmoothness(s, q=True, **{k: True}) for k in ("divisionsU", "divisionsV", "pointsWire", "pointsShaded")]\n', mel=True)
add("dp_nurbs_custom", "Display > NURBS > Custom (displaySmoothness -divisionsU 2 -divisionsV 2 -pointsWire 8 -pointsShaded 2).",
    ["Display/NURBS/Custom"], SPH + 'cmds.displaySmoothness(divisionsU=2, divisionsV=2, pointsWire=8, pointsShaded=2)\n'
    'out_s = [cmds.displaySmoothness(s, q=True, **{k: True}) for k in ("divisionsU", "divisionsV", "pointsWire", "pointsShaded")]\n')
add("dp_nurbs_normals", "Display > NURBS > Normals (Shaded Mode) (toggle -normal -state on) on a selected NURBS sphere.",
    ["Display/NURBS/Normals (Shaded Mode)"], SPH + 'cmds.toggle(s, normal=True, state=True)\nout_v = cmds.toggle(s, q=True, normal=True)\n')
add("dp_nurbs_patch_centers", "Display > NURBS > Patch Centers (toggle -surfaceFace -state on) on a selected NURBS sphere.",
    ["Display/NURBS/Patch Centers"], SPH + 'cmds.toggle(s, surfaceFace=True, state=True)\nout_v = cmds.toggle(s, q=True, surfaceFace=True)\n')
JN = ('cmds.select(clear=True)\nj1 = cmds.joint(p=(0, 0, 0), n="j1")\nj2 = cmds.joint(p=(0, 3, 0), n="j2")\nj3 = cmds.joint(p=(0, 6, 0), n="j3")\n')
add("dp_joint_size", "Display > Animation > IK/FK Joint Size (jointDisplayScale 2.5).", ["Display/Animation/IK/FK Joint Size..."],
    JN + 'cmds.jointDisplayScale(2.5)\nout_v = cmds.jointDisplayScale(q=True)\ncmds.jointDisplayScale(1)\n')
add("dp_ik_handle_size", "Display > Animation > IK Handle Size (ikHandleDisplayScale 3).", ["Display/Animation/IK Handle Size..."],
    JN + 'h = cmds.ikHandle(sj=j1, ee=j3)[0]\ncmds.ikHandleDisplayScale(3)\nout_v = cmds.ikHandleDisplayScale(q=True)\ncmds.ikHandleDisplayScale(1)\n')
add("dp_highlight_affected", "Display > Animation > Highlight Affected (displayPref -displayAffected off, then on).",
    ["Display/Animation/Highlight Affected"], 'cmds.displayPref(displayAffected=False)\nout_off = cmds.displayPref(q=True, displayAffected=True)\n'
    'cmds.displayPref(displayAffected=True)\nout_on = cmds.displayPref(q=True, displayAffected=True)\n')
for rt, item, st in (("HideObjectGeometry", "No Geometry", "off"), ("ShowObjectGeometry", "Geometry", "on")):
    add("dp_objdisplay_" + item.lower().replace(" ", "_"), "Display > Object Display > %s (toggle -state %s -geometry) on a selected cube." % (item, st),
        ["Display/Object Display/" + item], CUBE + 'cmds.select(b)\nmel.eval("HideObjectGeometry")\n' +
        ('mel.eval("ShowObjectGeometry")\n' if st == "on" else '') + 'out_v = cmds.toggle(b, q=True, geometry=True)\n', mel=True)
for rt, item, v in (("IgnoreHardwareShader", "Ignore Hardware Shader", 1), ("UseHardwareShader", "Use Hardware Shader", 0)):
    add("dp_objdisplay_" + rt.lower(), "Display > Object Display > %s (the shape's ignoreHwShader %d) on a cube." % (item, v),
        ["Display/Object Display/" + item], CUBE + 'cmds.setAttr(shp + ".ignoreHwShader", 1)\n' +
        ('cmds.setAttr(shp + ".ignoreHwShader", 0)\n' if v == 0 else '') + 'out_v = cmds.getAttr(shp + ".ignoreHwShader")\n')
add("dp_fast_interaction", "Display > Object Display > Fast Interaction (ToggleFastInteraction), twice.", ["Display/Object Display/Fast Interaction"],
    'b0 = cmds.displayLevelOfDetail(q=True, levelOfDetail=True)\nmel.eval("ToggleFastInteraction")\nout_on = cmds.displayLevelOfDetail(q=True, levelOfDetail=True)\n'
    'mel.eval("ToggleFastInteraction")\nout_back = cmds.displayLevelOfDetail(q=True, levelOfDetail=True)\nout_b0 = b0\n', mel=True)
# Display > Hide / Show by deformer type (hideShow: a headless no-op)
HS = (("SculptObjects", "Hide Deformers/Sculpt Objects", "Show Deformers/Sculpt Objects",
       's = cmds.polySphere(n="ball")[0]\nsc = cmds.sculpt(s, n="sc1")\ntr = [sc[1], sc[2]]\n'),
      ("WrapInfluences", "Hide Deformers/Wrap Influences", "Show Deformers/Wrap Influences",
       'a = cmds.polyCube(n="box", sx=2, sy=2, sz=2)[0]\nw = cmds.polyCube(n="drv", w=2, h=2, d=2)[0]\ncmds.select(a, w)\n'
       'mel.eval("CreateWrap")\ntr = [w]\n'),
      ("SmoothSkinInfluences", "Hide Deformers/Smooth Skin Influences", "Show Deformers/Smooth Skin Influences",
       JN + 'm = cmds.polyCylinder(n="arm", h=6, sy=6)[0]\ncmds.move(0, 3, 0, m)\ncmds.skinCluster(j1, j2, m)\ntr = [j1, j2]\n'),
      ("TexturePlacements", "Texture Placements", "Texture Placements",
       'n = cmds.shadingNode("place3dTexture", asUtility=True, n="p3d")\ntr = [n]\n'),
      ("Planes", "Construction Planes", "Construction Planes", 'n = cmds.plane(n="cpl")\ntr = [n]\n'),
      ("Controllers", "Hide Controllers", "Show Controllers",
       'c1 = cmds.circle(n="ctl")[0]\ncmds.controller(c1)\ntr = [c1]\n'))
for rt, hide, show, body in HS:
    for verb, item in (("Hide", hide), ("Show", show)):
        top = "Hide" if verb == "Hide" else "Show"
        add("dp_%s_%s" % (verb.lower(), rt.lower()), "Display > %s > %s (%s%s): the visibility of those objects." % (top, item, verb, rt),
            ["Display/%s/%s" % (top, item)], body + ('mel.eval("Hide%s")\n' % rt if verb == "Show" else "") +
            'mel.eval("%s%s")\nout_v = [cmds.getAttr(t + ".visibility") for t in tr]\n' % (verb, rt), mel=True,
            unverified=GUI % "hideShow, a no-op in headless mayapy")

# --- Graph Editor / Dope Sheet: Remove Key, Mute Key ------------------------------------------------------------------------
GK = ('b = cmds.polyCube(n="box")[0]\nfor t, v in ((1, 0), (5, 3), (10, 1), (15, 4), (20, 6)):\n    cmds.setKeyframe(b, at="tx", t=t, v=v)\n'
      '    cmds.setKeyframe(b, at="ty", t=t, v=v * 2)\ncmds.currentTime(10)\n')
GKQ = 'out_k = cmds.keyframe(b + ".tx", q=True, timeChange=True)\nout_ky = cmds.keyframe(b + ".ty", q=True, timeChange=True)\n'


def both(item):
    return ["Graph Editor/Keys/" + item, "Dope Sheet/Keys/" + item]


add("ge_remove_key_before", "Graph Editor / Dope Sheet > Keys > Remove Key > Before Current Frame (cutKey -clear, keys before frame 10).",
    both("Remove Key/Before Current Frame"), GK + 'cmds.cutKey(b, attribute="tx", time=(-100000, 9.999), clear=True)\n' + GKQ)
add("ge_remove_key_after", "Graph Editor / Dope Sheet > Keys > Remove Key > After Current Frame (cutKey -clear, keys after frame 10).",
    both("Remove Key/After Current Frame"), GK + 'cmds.cutKey(b, attribute="tx", time=(10.001, 100000), clear=True)\n' + GKQ)
add("ge_remove_key_outside", "Graph Editor / Dope Sheet > Keys > Remove Key > Outside Selected Range (keys outside 5-15 removed).",
    both("Remove Key/Outside Selected Range"), GK + 'cmds.cutKey(b, attribute="tx", time=(-100000, 4.999), clear=True)\n'
    'cmds.cutKey(b, attribute="tx", time=(15.001, 100000), clear=True)\n' + GKQ)
add("ge_remove_key_unsnapped", "Graph Editor / Dope Sheet > Keys > Remove Key > Unsnapped (selectKey -unsnappedKeys, cutKey -clear).",
    both("Remove Key/Unsnapped"), GK + 'cmds.keyframe(b, attribute="tx", time=(5, 5), timeChange=5.5, absolute=True)\n'
    'cmds.selectKey(clear=True)\ncmds.selectKey(b, attribute="tx", unsnappedKeys=True)\ncmds.cutKey(animation="keys", clear=True)\n' + GKQ)
add("ge_mute_key", "Graph Editor / Dope Sheet > Keys > Mute Key (mute box.translateX): the channel holds its value at frame 10.",
    both("Mute Key"), GK + 'cmds.currentTime(5)\ncmds.mute(b + ".translateX")\ncmds.currentTime(20)\nout_tx = cmds.getAttr(b + ".translateX")\n'
    'out_m = cmds.mute(b + ".translateX", q=True)\n')
add("ge_unmute_key", "Graph Editor / Dope Sheet > Keys > Unmute Key (mute -disable) after Mute Key: the curve plays again.",
    both("Unmute Key"), GK + 'cmds.currentTime(5)\ncmds.mute(b + ".translateX")\ncmds.mute(b + ".translateX", disable=True, force=True)\n'
    'cmds.currentTime(20)\nout_tx = cmds.getAttr(b + ".translateX")\nout_m = cmds.mute(b + ".translateX", q=True)\n')

# --- Playback ---------------------------------------------------------------------------------------------------------------
add("pb_select_next_key", "Playback > Select Next Key (SelectNextKey) from frame 7: time and selected keys.", ["Playback/Select Next Key"],
    GK + 'cmds.currentTime(7)\nmel.eval("SelectNextKey")\nout_time = cmds.currentTime(q=True)\n', mel=True,
    unverified=GUI % "the time slider keys; headless mayapy goes to frame 0")
add("pb_select_previous_key", "Playback > Select Previous Key (SelectPreviousKey) from frame 7.", ["Playback/Select Previous Key"],
    GK + 'cmds.currentTime(7)\nmel.eval("SelectPreviousKey")\nout_time = cmds.currentTime(q=True)\n', mel=True,
    unverified=GUI % "the time slider keys; headless mayapy goes to frame 0")
add("pb_stepped_preview", "Playback > Enable Stepped Preview (PlaybackSteppedPreview), twice: playbackOptions -blockingAnim.",
    ["Playback/Enable Stepped Preview"], 'b0 = cmds.playbackOptions(q=True, blockingAnim=True)\nmel.eval("PlaybackSteppedPreview")\n'
    'out_on = cmds.playbackOptions(q=True, blockingAnim=True)\nmel.eval("PlaybackSteppedPreview")\nout_back = cmds.playbackOptions(q=True, blockingAnim=True)\n'
    'out_b0 = b0\n', mel=True)
add("pb_range_prefs", "Playback > Set Range to > Preferences (PlaybackRangePrefs) after a 5-40 range.", ["Playback/Set Range to/Preferences"],
    'cmds.playbackOptions(min=5, max=40)\nmel.eval("PlaybackRangePrefs")\nout_r = [cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True)]\n', mel=True)
add("pb_range_enabled_clips", "Playback > Set Range to > Enabled Clips (PlaybackRangeEnabledClips) with a Trax clip at 1-24.",
    ["Playback/Set Range to/Enabled Clips"], 'c = cmds.polyCube(n="box")[0]\nfor t, v in ((1, 0), (24, 10)):\n'
    '    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)\nch = cmds.character(c + ".translateX", n="char1")\n'
    'cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)\ncmds.playbackOptions(min=30, max=50)\n'
    'mel.eval("PlaybackRangeEnabledClips")\nout_r = [cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True)]\n', mel=True)

# --- Hypershade ---------------------------------------------------------------------------------------------------------------
for typ, item in (("singleShadingSwitch", "Single Switch"), ("doubleShadingSwitch", "Double Switch"),
                  ("tripleShadingSwitch", "Triple Switch"), ("quadShadingSwitch", "Quad Switch")):
    add("hs_" + typ.lower(), "Hypershade > Create > Switch Utilities > %s (shadingNode %s -asUtility)." % (item, typ),
        ["Hypershade/Create/Switch Utilities/" + item], 'n = cmds.shadingNode("%s", asUtility=True)\nout_n = n\nout_type = cmds.nodeType(n)\n'
        'out_ls = cmds.ls(type="%s")\n' % (typ, typ))
for typ, item, kind in (("opticalFX", "Glow/Optical FX", "asUtility"), ("renderPass", "Rendering/Render Pass", "asRendering"),
                        ("renderTarget", "Rendering/Render Target", "asRendering"), ("timeFunction", "Math Utilities/Conversion/Time Function", "asUtility"),
                        ("colorProfile", "Color Utilities/Color Profile", "asUtility")):
    add("hs_" + typ.lower(), "Hypershade > Create > %s (shadingNode %s -%s)." % (item, typ, kind),
        ["Hypershade/Create/" + item], 'n = cmds.shadingNode("%s", %s=True)\nout_n = n\nout_type = cmds.nodeType(n)\n' % (typ, kind))
HSN = ('b = cmds.polyCube(n="box")[0]\nm = cmds.shadingNode("lambert", asShader=True, n="mat")\nf1 = cmds.shadingNode("file", asTexture=True, n="tex1")\n'
       'f2 = cmds.shadingNode("checker", asTexture=True, n="tex2")\ncmds.connectAttr(f1 + ".outColor", m + ".color")\n'
       'l1 = cmds.pointLight(n="pl1")\nl2 = cmds.directionalLight(n="dl1")\ncam = cmds.camera(n="cam1")[0]\n')
add("hs_delete_all_textures", "Hypershade > Edit > Delete All by Type > Textures (delete ls -textures).", ["Hypershade/Edit/Delete All by Type/Textures"],
    HSN + 'cmds.delete(cmds.ls(textures=True))\nout_tex = cmds.ls(textures=True)\nout_mat = sorted(cmds.ls(materials=True))\n')
add("hs_delete_all_lights", "Hypershade > Edit > Delete All by Type > Lights (delete the light transforms).", ["Hypershade/Edit/Delete All by Type/Lights"],
    HSN + 'cmds.delete(cmds.listRelatives(cmds.ls(lights=True), parent=True))\nout_l = cmds.ls(lights=True)\n' + TOPT)
add("hs_delete_all_cameras", "Hypershade > Edit > Delete All by Type > Cameras and Image Planes (the non-startup cameras).",
    ["Hypershade/Edit/Delete All by Type/Cameras and Image Planes"], HSN +
    'cams = [c for c in cmds.ls(cameras=True) if not cmds.camera(c, q=True, startupCamera=True)]\n'
    'cmds.delete(cmds.listRelatives(cams, parent=True))\n' + TOPT)
for what, item, q in (("textures", "Textures", 'cmds.ls(textures=True)'), ("lights", "Lights", 'cmds.ls(lights=True)'),
                      ("cameras", "Cameras and Image Planes", '[c for c in cmds.ls(cameras=True) if not cmds.camera(c, q=True, startupCamera=True)]'),
                      ("materials", "Shading Groups and Materials", 'cmds.ls(materials=True) + cmds.ls(type="shadingEngine")')):
    add("hs_select_all_" + what, "Hypershade > Edit > Select All by Type > %s." % item, ["Hypershade/Edit/Select All by Type/" + item],
        HSN + 'cmds.select(clear=True)\ncmds.select(%s)\nout_sel = sorted(cmds.ls(sl=True))\n' % q)

# --- Shape Editor / Texturing / Lighting / Mesh ------------------------------------------------------------------------------
BS = ('base = cmds.polyCube(n="base")[0]\nt = cmds.duplicate(base, n="tgt")[0]\ncmds.move(0, 1, 0, t + ".vtx[2:3]", r=True)\n'
      'bs = cmds.blendShape(t, base, n="bs1")[0]\n')
add("sh_add_inbetween", "Shape Editor > Create > Add In-Between Target (blendShape -inBetween at 0.5) of target 0, weight 0.5.",
    ["Shape Editor/Create/Add In-Between Target"], BS + 'ib = cmds.duplicate(base, n="mid")[0]\ncmds.move(0.5, 0, 0, ib + ".vtx[2:3]", r=True)\n'
    'cmds.blendShape(bs, e=True, inBetween=True, target=(base, 0, ib, 0.5))\ncmds.setAttr(bs + ".weight[0]", 0.5)\n'
    'out_p = cmds.pointPosition(base + ".vtx[2]")\n', dump=["blendshape"])
add("sh_export_import_shapes", "Shape Editor > File > Export Shapes / Import Shapes (blendShape -export, -ip) after removing the target.",
    ["Shape Editor/File/Export Shapes", "Shape Editor/File/Import Shapes"], FD + BS + 'cmds.delete(t)\nP = os.path.join(D, "sh_exp.shp")\n'
    'cmds.blendShape(bs, e=True, export=P)\ncmds.delete(bs)\nbs2 = cmds.blendShape(base, n="bs2")[0]\ncmds.blendShape(bs2, e=True, ip=P)\n'
    'cmds.setAttr(bs2 + ".weight[0]", 1)\nout_alias = cmds.aliasAttr(bs2, q=True)\nout_p = cmds.pointPosition(base + ".vtx[2]")\n', dump=["blendshape"])
TRO = CUBE + 'cmds.select(b)\nmel.eval("CreateTextureReferenceObject")\n'
add("tx_select_texture_reference", "Texturing > Select Texture Reference Object (SelectTextureReferenceObject) of a selected cube.",
    ["Texturing/Select Texture Reference Object"], TRO + 'cmds.select(b)\nmel.eval("SelectTextureReferenceObject")\nout_sel = cmds.ls(sl=True)\n' + TOPT, mel=True)
add("tx_delete_texture_reference", "Texturing > Delete Texture Reference Object (DeleteTextureReferenceObject) of a selected cube.",
    ["Texturing/Delete Texture Reference Object"], TRO + 'cmds.select(b)\nmel.eval("DeleteTextureReferenceObject")\n' + TOPT +
    'out_c = cmds.listConnections(shp + ".referenceObject")\n', mel=True)
add("li_assign_existing_openpbr", "Lighting/Shading > Assign Existing Material > openPBR_shader1 (sets -forceElement its shading group).",
    ["Lighting/Shading/Assign Existing Material/Hypershade/openPBR_shader1"], CUBE + 'cmds.select(b)\n'
    'sg = cmds.listConnections("openPBR_shader1", type="shadingEngine")[0]\ncmds.sets(forceElement=sg)\nout_sg = sg\n'
    'out_m = cmds.listConnections(cmds.listConnections(shp, type="shadingEngine")[0] + ".surfaceShader")\n', dump=["materials"])

# --- Option variants: Edit > Duplicate / Group / Parent, Modify ---------------------------------------------------------------
def ov(slug, desc, menu, body, **extra):
    add("ov14_" + slug, desc, menu, body, **extra)


GRP = 'g = cmds.group(empty=True, n="grp")\na = cmds.polyCube(n="box")[0]\nc = cmds.polySphere(n="ball")[0]\ncmds.parent(a, c, g)\ncmds.move(1, 0, 0, a)\ncmds.move(0, 2, 0, c)\n'
ov("dup_rename_children", "Edit > Duplicate Special (duplicate -renameChildren) of a group: the children get new names.", ["Edit/Duplicate Special"],
   GRP + 'cmds.move(3, 0, 0, g)\nout_d = cmds.duplicate(g, renameChildren=True)\n' + TOPT)
ov("dup_instance", "Edit > Duplicate Special (Geometry type Instance: instance) of a cube, moved: the shapes are shared.", ["Edit/Duplicate Special"],
   CUBE + 'd = cmds.instance(b)[0]\ncmds.move(3, 0, 0, d)\nout_d = d\nout_p = cmds.listRelatives(shp, allParents=True)\n')
ov("dup_upstream_keys", "Edit > Duplicate Special (duplicate -upstreamNodes) of a keyed cube: its own animation curves.", ["Edit/Duplicate Special"],
   CUBE + 'cmds.setKeyframe(b, at="tx", t=1, v=0)\ncmds.setKeyframe(b, at="tx", t=10, v=5)\nd = cmds.duplicate(b, upstreamNodes=True)[0]\n'
   'cmds.keyframe(d + ".tx", e=True, t=(10, 10), valueChange=8)\ncmds.currentTime(10)\nout_tx = [cmds.getAttr(b + ".tx"), cmds.getAttr(d + ".tx")]\n')
ov("dup_child_rr", "Edit > Duplicate (duplicate -returnRootsOnly) of a child cube: the copy stays under the parent.", ["Edit/Duplicate"],
   GRP + 'out_d = cmds.duplicate(a, returnRootsOnly=True)\nout_par = cmds.listRelatives(out_d[0], parent=True)\n' + TOPT)
ov("dup_three_copies", "Edit > Duplicate Special (Number of copies 3, Translate 2 0 0: duplicate + move -r three times).", ["Edit/Duplicate Special"],
   CUBE + 'cur = b\nfor i in range(3):\n    cur = cmds.duplicate(cur)[0]\n    cmds.move(2, 0, 0, cur, r=True)\n' + TOPT +
   'out_x = [cmds.getAttr(n + ".tx") for n in out_t]\n')
ov("group_relative", "Edit > Group (group -relative) of a moved child: it keeps its local values.", ["Edit/Group"],
   GRP + 'cmds.move(0, 0, 5, g)\ng2 = cmds.group(a, relative=True, n="g2")\nout_p = cmds.listRelatives(g2, parent=True)\n'
   'out_tr = cmds.getAttr(a + ".translate")\nout_rp = cmds.xform(g2, q=True, ws=True, rp=True)\n')
ov("group_parent_named", "Edit > Group (group -parent grp -name sub) of the sphere.", ["Edit/Group"],
   GRP + 'g2 = cmds.group(c, parent=g, name="sub")\nout_ch = cmds.listRelatives(g, children=True)\nout_rp = cmds.xform(g2, q=True, ws=True, rp=True)\n')
ov("group_two_world_center", "Edit > Group (group -world) of two children, pivot then centred (xform -cp).", ["Edit/Group", "Modify/Center Pivot"],
   GRP + 'g2 = cmds.group(a, c, world=True, n="g2")\ncmds.xform(g2, centerPivots=True)\nout_rp = cmds.xform(g2, q=True, ws=True, rp=True)\n' + TOPT)
ov("parent_absolute_rotated", "Edit > Parent (parent, keep world transform) of a cube under a rotated, scaled group.", ["Edit/Parent"],
   CUBE + 'cmds.move(2, 1, 0, b)\ng = cmds.group(empty=True, n="grp")\ncmds.rotate(0, 45, 0, g)\ncmds.scale(2, 2, 2, g)\ncmds.move(1, 0, 0, g)\n'
   'cmds.parent(b, g)\nout_tr = cmds.getAttr(b + ".translate")\nout_ro = cmds.getAttr(b + ".rotate")\nout_s = cmds.getAttr(b + ".scale")\n')
ov("parent_relative_rotated", "Edit > Parent (parent -relative) of a moved cube under a rotated group: local values kept.", ["Edit/Parent"],
   CUBE + 'cmds.move(2, 1, 0, b)\ng = cmds.group(empty=True, n="grp")\ncmds.rotate(0, 45, 0, g)\ncmds.parent(b, g, relative=True)\n'
   'out_ws = cmds.xform(b, q=True, ws=True, t=True)\n')
ov("unparent_relative", "Edit > Unparent (parent -world -relative) of a child of a moved group.", ["Edit/Unparent"],
   GRP + 'cmds.move(0, 0, 4, g)\ncmds.parent(a, world=True, relative=True)\nout_ws = cmds.xform(a, q=True, ws=True, t=True)\n')
ov("freeze_rotate_parent", "Modify > Freeze Transformations (makeIdentity -apply -rotate) of a rotated group: the children compensated.",
   ["Modify/Freeze Transformations"], GRP + 'cmds.rotate(0, 30, 0, g)\ncmds.makeIdentity(g, apply=True, rotate=True)\n'
   'out_r = [cmds.getAttr(n + ".rotate") for n in (g, a, c)]\nout_ws = cmds.xform(a, q=True, ws=True, t=True)\n')
ov("freeze_translate_scale", "Modify > Freeze Transformations (makeIdentity -apply -translate -scale, rotate kept).", ["Modify/Freeze Transformations"],
   CUBE + 'cmds.move(1, 2, 3, b)\ncmds.rotate(10, 20, 30, b)\ncmds.scale(2, 1, 3, b)\ncmds.makeIdentity(b, apply=True, translate=True, scale=True)\n'
   'out_tr = cmds.getAttr(b + ".translate")\nout_ro = cmds.getAttr(b + ".rotate")\nout_s = cmds.getAttr(b + ".scale")\n')
ov("freeze_preserve_normals", "Modify > Freeze Transformations (makeIdentity -apply -scale -preserveNormals) of a mirrored cube.",
   ["Modify/Freeze Transformations"], CUBE + 'cmds.scale(-1, 1, 1, b)\ncmds.makeIdentity(b, apply=True, scale=True, preserveNormals=True)\n'
   'out_s = cmds.getAttr(b + ".scale")\nout_op = cmds.getAttr(shp + ".opposite")\n', dump=["normals"])
ov("reset_translate_only", "Modify > Reset Transformations (makeIdentity -translate, no apply): rotation and scale stay.",
   ["Modify/Reset Transformations"], CUBE + 'cmds.move(1, 2, 3, b)\ncmds.rotate(10, 20, 30, b)\ncmds.scale(2, 1, 3, b)\n'
   'cmds.makeIdentity(b, translate=True)\nout_tr = cmds.getAttr(b + ".translate")\nout_ro = cmds.getAttr(b + ".rotate")\n')
ov("reset_child_group", "Modify > Reset Transformations (makeIdentity, no apply) of a moved, rotated group with children.",
   ["Modify/Reset Transformations"], GRP + 'cmds.move(4, 0, 0, g)\ncmds.rotate(0, 90, 0, g)\ncmds.makeIdentity(g)\n'
   'out_ws = cmds.xform(a, q=True, ws=True, t=True)\n')
ov("center_pivot_multi", "Modify > Center Pivot (xform -centerPivots) of two selected objects with moved pivots: each its own centre.",
   ["Modify/Center Pivot"], 'a = cmds.polyCube(n="box")[0]\nc = cmds.polySphere(n="ball")[0]\ncmds.move(3, 0, 0, c)\n'
   'cmds.xform(a, ws=True, pivots=(2, 2, 2))\ncmds.xform(c, ws=True, pivots=(0, 0, 0))\ncmds.select(a, c)\ncmds.xform(centerPivots=True)\n'
   'out_rp = [cmds.xform(n, q=True, ws=True, rp=True) for n in (a, c)]\n')
ov("center_pivot_curve", "Modify > Center Pivot (xform -cp) of a NURBS curve whose CVs sit off the origin.", ["Modify/Center Pivot"],
   'cv = cmds.curve(d=1, p=[(2, 0, 0), (4, 0, 0), (4, 2, 0)], n="crv")\ncmds.xform(cv, centerPivots=True)\nout_rp = cmds.xform(cv, q=True, ws=True, rp=True)\n')
ov("center_pivot_rotated", "Modify > Center Pivot (xform -cp) of a rotated cube whose vertices were moved.", ["Modify/Center Pivot"],
   CUBE + 'cmds.rotate(0, 0, 45, b)\ncmds.move(2, 0, 0, b + ".vtx[0:7]", r=True, os=True)\ncmds.xform(b, centerPivots=True)\n'
   'out_rp = cmds.xform(b, q=True, ws=True, rp=True)\nout_lrp = cmds.xform(b, q=True, os=True, rp=True)\n')
ov("match_all_child", "Modify > Match Transformations > Match All Transforms (matchTransform) of a cube to a child locator of a rotated group.",
   ["Modify/Match Transformations/Match All Transforms"], CUBE + 'g = cmds.group(empty=True, n="grp")\ncmds.rotate(0, 45, 0, g)\n'
   'cmds.move(1, 0, 0, g)\nl = cmds.spaceLocator(n="loc")[0]\ncmds.parent(l, g)\ncmds.move(2, 1, 0, l, os=True)\ncmds.scale(1, 2, 1, l)\n'
   'cmds.matchTransform(b, l)\nout_ws = cmds.xform(b, q=True, ws=True, t=True)\nout_ro = cmds.xform(b, q=True, ws=True, ro=True)\nout_s = cmds.getAttr(b + ".scale")\n')
ov("match_two_targets", "Modify > Match Transformations > Match Translation (matchTransform -position) to two locators: their average.",
   ["Modify/Match Transformations/Match Translation"], CUBE + 'l1 = cmds.spaceLocator(n="l1")[0]\nl2 = cmds.spaceLocator(n="l2")[0]\n'
   'cmds.move(2, 0, 0, l1)\ncmds.move(0, 4, 2, l2)\ncmds.matchTransform(b, l1, l2, position=True)\nout_ws = cmds.xform(b, q=True, ws=True, t=True)\n')
ov("add_attr_nonkeyable_cb", "Modify > Add Attribute (addAttr float, Displayable: channelBox on, not keyable).", ["Modify/Add Attribute..."],
   CUBE + 'cmds.addAttr(b, ln="gain", at="double", dv=2)\ncmds.setAttr(b + ".gain", channelBox=True)\nout_k = cmds.getAttr(b + ".gain", keyable=True)\n'
   'out_cb = cmds.getAttr(b + ".gain", channelBox=True)\nout_v = cmds.getAttr(b + ".gain")\nout_ud = cmds.listAttr(b, userDefined=True)\n')
ov("add_attr_nice_soft", "Modify > Add Attribute (addAttr -niceName -softMinValue -softMaxValue, keyable).", ["Modify/Add Attribute..."],
   CUBE + 'cmds.addAttr(b, ln="blendAmt", nn="Blend Amount", at="double", smn=0, smx=5, dv=1, k=True)\n'
   'out_nn = cmds.attributeQuery("blendAmt", node=b, niceName=True)\nout_smx = cmds.attributeQuery("blendAmt", node=b, softMax=True)\n'
   'cmds.setAttr(b + ".blendAmt", 8)\nout_v = cmds.getAttr(b + ".blendAmt")\n')
ov("add_attr_color", "Modify > Add Attribute (addAttr float3 -usedAsColor with three children).", ["Modify/Add Attribute..."],
   CUBE + 'cmds.addAttr(b, ln="tint", at="float3", usedAsColor=True)\nfor ch in "RGB":\n    cmds.addAttr(b, ln="tint" + ch, at="float", parent="tint")\n'
   'cmds.setAttr(b + ".tint", 1, 0.5, 0.25, type="float3")\nout_v = cmds.getAttr(b + ".tint")\nout_c = cmds.attributeQuery("tint", node=b, usedAsColor=True)\n')
ov("add_attr_shape", "Modify > Add Attribute (addAttr long on the shape node, keyable).", ["Modify/Add Attribute..."],
   CUBE + 'cmds.addAttr(shp, ln="level", at="long", min=0, max=4, dv=2, k=True)\nout_v = cmds.getAttr(shp + ".level")\n'
   'out_ud = cmds.listAttr(shp, userDefined=True)\nout_tr = cmds.listAttr(b, userDefined=True)\n')
ov("search_replace_selected", "Modify > Search and Replace Names (searchReplaceNames pCube box selected) of two selected cubes.",
   ["Modify/Search and Replace Names..."], 'for _ in range(3):\n    cmds.polyCube()\ncmds.select("pCube1", "pCube3")\n'
   'mel.eval(\'searchReplaceNames "pCube" "box" "selected"\')\n' + TOPT + 'out_s = sorted(cmds.ls(type="mesh"))\n', mel=True)
ov("search_replace_hierarchy", "Modify > Search and Replace Names (searchReplaceNames _L _R hierarchy) of a selected group.",
   ["Modify/Search and Replace Names..."], 'g = cmds.group(empty=True, n="arm_L")\na = cmds.polyCube(n="hand_L")[0]\ncmds.parent(a, g)\n'
   'cmds.polyCube(n="leg_L")\ncmds.select(g)\nmel.eval(\'searchReplaceNames "_L" "_R" "hierarchy"\')\n' + TOPT, mel=True)

# --- Layer Editor / Channel Box / Render Settings (editor menus not in the master list) ---------------------------------------
LY = 'a = cmds.polyCube(n="box")[0]\nc = cmds.polySphere(n="ball")[0]\nk = cmds.polyCone(n="cone")[0]\n'
LQ = 'out_m = sorted(cmds.editDisplayLayerMembers("L1", q=True, fullNames=False) or [])\n'
add("le_create_empty_layer", "Layer Editor > Layers > Create Empty Layer (createDisplayLayer -empty -name L1).", ["Layer Editor/Layers/Create Empty Layer"],
    LY + 'cmds.select(a)\nout_l = cmds.createDisplayLayer(empty=True, name="L1")\n' + LQ + 'out_layers = sorted(cmds.ls(type="displayLayer"))\n')
add("le_add_selected", "Layer Editor > Layers > Add Selected Objects (editDisplayLayerMembers L1 <selection>).", ["Layer Editor/Layers/Add Selected Objects"],
    LY + 'cmds.createDisplayLayer(empty=True, name="L1")\ncmds.select(a, c)\ncmds.editDisplayLayerMembers("L1", cmds.ls(sl=True), noRecurse=True)\n' + LQ)
add("le_remove_selected", "Layer Editor > Layers > Remove Selected Objects (editDisplayLayerMembers defaultLayer <selection>).",
    ["Layer Editor/Layers/Remove Selected Objects"], LY + 'cmds.createDisplayLayer(a, c, k, name="L1", noRecurse=True)\ncmds.select(c)\n'
    'cmds.editDisplayLayerMembers("defaultLayer", cmds.ls(sl=True), noRecurse=True)\n' + LQ)
add("le_select_objects", "Layer Editor > Layers > Select Objects in Layer (select the layer's members).", ["Layer Editor/Layers/Select Objects in Layer"],
    LY + 'cmds.createDisplayLayer(a, k, name="L1", noRecurse=True)\ncmds.select(clear=True)\ncmds.select(cmds.editDisplayLayerMembers("L1", q=True))\n'
    'out_sel = sorted(cmds.ls(sl=True))\n')
add("le_delete_layer", "Layer Editor > Layers > Delete Selected Layers (delete L1): members back on the default layer, visible.",
    ["Layer Editor/Layers/Delete Selected Layers"], LY + 'cmds.createDisplayLayer(a, c, name="L1", noRecurse=True)\ncmds.setAttr("L1.visibility", 0)\n'
    'cmds.delete("L1")\nout_layers = sorted(cmds.ls(type="displayLayer"))\nout_dl = sorted(cmds.editDisplayLayerMembers("defaultLayer", q=True) or [])\n', dump=["layers"])
add("le_layer_color", "Layer Editor > layer Color (setAttr L1.color 13): the members' drawing override colour index.", ["Layer Editor/Layer/Color"],
    LY + 'cmds.createDisplayLayer(a, name="L1", noRecurse=True)\ncmds.setAttr("L1.color", 13)\nout_c = cmds.getAttr("L1.color")\n'
    'out_oc = cmds.getAttr(a + ".overrideColor")\n', dump=["layers"])
add("le_layer_reference", "Layer Editor > layer Reference (L1.displayType 2) and then visibility off.", ["Layer Editor/Layer/Reference"],
    LY + 'cmds.createDisplayLayer(a, c, name="L1", noRecurse=True)\ncmds.setAttr("L1.displayType", 2)\ncmds.setAttr("L1.visibility", 0)\n'
    'out_dt = cmds.getAttr(a + ".overrideDisplayType")\nout_ov = cmds.getAttr(a + ".overrideVisibility")\n', dump=["layers"])
AL = 'a = cmds.polyCube(n="box")[0]\nc = cmds.polySphere(n="ball")[0]\ncmds.select(a)\nL = cmds.animLayer("AL1", addSelectedObjects=True)\n'
add("al_lock", "Layer Editor > Animation layer Lock (animLayer -edit -lock on).", ["Layer Editor/Animation Layers/Lock Layer"],
    AL + 'cmds.animLayer(L, e=True, lock=True)\nout_l = cmds.animLayer(L, q=True, lock=True)\n')
add("al_solo", "Layer Editor > Animation layer Solo (animLayer -edit -solo on).", ["Layer Editor/Animation Layers/Solo Layer"],
    AL + 'cmds.animLayer(L, e=True, solo=True)\nout_s = cmds.animLayer(L, q=True, solo=True)\n')
add("al_add_selected", "Layer Editor > Animation Layers > Add Selected Objects (animLayer -edit -addSelectedObjects) of the sphere.",
    ["Layer Editor/Animation Layers/Add Selected Objects"], AL + 'cmds.select(c)\ncmds.animLayer(L, e=True, addSelectedObjects=True)\n'
    'out_a = sorted(cmds.animLayer(L, q=True, attribute=True))\n')
add("al_remove_selected", "Layer Editor > Animation Layers > Remove Selected Objects (animLayer -edit -removeAttribute of the cube's channels).",
    ["Layer Editor/Animation Layers/Remove Selected Objects"], AL + 'cmds.select(c)\ncmds.animLayer(L, e=True, addSelectedObjects=True)\n'
    'for at in cmds.animLayer(L, q=True, attribute=True):\n    if at.startswith(a + "."):\n        cmds.animLayer(L, e=True, removeAttribute=at)\n'
    'out_a = sorted(cmds.animLayer(L, q=True, attribute=True))\n')
add("al_create_empty", "Layer Editor > Animation Layers > Create Empty Layer (animLayer) twice: names and parents.",
    ["Layer Editor/Animation Layers/Create Empty Layer"], 'l1 = cmds.animLayer()\nl2 = cmds.animLayer()\nout_l = [l1, l2]\n'
    'out_p = [cmds.animLayer(n, q=True, parent=True) for n in (l1, l2)]\nout_root = cmds.animLayer(q=True, root=True)\n')
CBX = CUBE + 'cmds.select(b)\n'
add("cb_lock_selected", "Channel Box > Edit > Lock Selected (setAttr -lock on translateX / Y): setAttr then fails.", ["Channel Box/Edit/Lock Selected"],
    CBX + 'for at in ("tx", "ty"):\n    cmds.setAttr(b + "." + at, lock=True)\ntry:\n    cmds.setAttr(b + ".tx", 4)\n    out_err = False\n'
    'except RuntimeError:\n    out_err = True\nout_l = [cmds.getAttr(b + "." + at, lock=True) for at in ("tx", "ty", "tz")]\n')
add("cb_hide_selected", "Channel Box > Edit > Hide Selected (setAttr -keyable off -channelBox off on rotateX).", ["Channel Box/Edit/Hide Selected"],
    CBX + 'cmds.setAttr(b + ".rx", keyable=False, channelBox=False)\nout_k = cmds.listAttr(b, keyable=True)\nout_cb = cmds.listAttr(b, channelBox=True)\n')
add("cb_make_nonkeyable", "Channel Box > Edit > Make Selected Nonkeyable (setAttr -keyable off -channelBox on scaleZ).", ["Channel Box/Edit/Make Selected Nonkeyable"],
    CBX + 'cmds.setAttr(b + ".sz", keyable=False, channelBox=True)\nout_k = cmds.getAttr(b + ".sz", keyable=True)\nout_cb = cmds.getAttr(b + ".sz", channelBox=True)\n')
add("cb_break_connections", "Channel Box > Edit > Break Connections (the keyed translateX's anim curve deleted).", ["Channel Box/Edit/Break Connections"],
    CBX + 'cmds.setKeyframe(b, at="tx", t=1, v=0)\ncmds.setKeyframe(b, at="tx", t=10, v=5)\ncmds.currentTime(10)\n'
    'cv = cmds.listConnections(b + ".tx", source=True, destination=False)\ncmds.delete(cv)\ncmds.currentTime(1)\nout_tx = cmds.getAttr(b + ".tx")\n'
    'out_c = cmds.listConnections(b + ".tx", source=True, destination=False)\n')
add("cb_mute_selected", "Channel Box > Edit > Mute Selected (mute box.ty) of a keyed channel.", ["Channel Box/Edit/Mute Selected"],
    CBX + 'cmds.setKeyframe(b, at="ty", t=1, v=0)\ncmds.setKeyframe(b, at="ty", t=10, v=5)\ncmds.currentTime(1)\ncmds.mute(b + ".ty")\n'
    'cmds.currentTime(10)\nout_ty = cmds.getAttr(b + ".ty")\nout_m = cmds.mute(b + ".ty", q=True)\n')
RS = 'cmds.polyCube(n="box")\n'
add("rs_resolution_hd720", "Render Settings > Image Size preset HD 720 (defaultResolution width 1280, height 720, aspect).",
    ["Render Settings/Common/Image Size"], RS + 'cmds.setAttr("defaultResolution.width", 1280)\ncmds.setAttr("defaultResolution.height", 720)\n'
    'cmds.setAttr("defaultResolution.deviceAspectRatio", 1280.0 / 720.0)\n'
    'out_r = [cmds.getAttr("defaultResolution." + k) for k in ("width", "height")]\nout_a = round(cmds.getAttr("defaultResolution.deviceAspectRatio"), 4)\n')
add("rs_frame_range", "Render Settings > Frame Range (defaultRenderGlobals animation on, start 5, end 50, by frame 2).",
    ["Render Settings/Common/Frame Range"], RS + 'cmds.setAttr("defaultRenderGlobals.animation", 1)\ncmds.setAttr("defaultRenderGlobals.startFrame", 5)\n'
    'cmds.setAttr("defaultRenderGlobals.endFrame", 50)\ncmds.setAttr("defaultRenderGlobals.byFrameStep", 2)\n'
    'out_r = [cmds.getAttr("defaultRenderGlobals." + k) for k in ("animation", "startFrame", "endFrame", "byFrameStep")]\n')
add("rs_image_format_png", "Render Settings > Image format PNG (defaultRenderGlobals.imageFormat 32) and frame padding 4.",
    ["Render Settings/Common/Image Format"], RS + 'cmds.setAttr("defaultRenderGlobals.imageFormat", 32)\ncmds.setAttr("defaultRenderGlobals.extensionPadding", 4)\n'
    'out_r = [cmds.getAttr("defaultRenderGlobals." + k) for k in ("imageFormat", "extensionPadding")]\n')
add("rl_create_from_selected", "Render Setup (legacy) > Create Layer from Selected (createRenderLayer -makeCurrent) of two objects.",
    ["Render Layer Editor/Layers/Create Layer from Selected"], LY + 'cmds.select(a, c)\nrl = cmds.createRenderLayer(name="RL1", makeCurrent=True)\n'
    'out_rl = rl\nout_cur = cmds.editRenderLayerGlobals(q=True, currentRenderLayer=True)\nout_m = sorted(cmds.editRenderLayerMembers(rl, q=True, fullNames=False) or [])\n')
add("rl_remove_members", "Render Layer Editor > Remove Selected Objects (editRenderLayerMembers -remove) of the sphere.",
    ["Render Layer Editor/Layers/Remove Selected Objects"], LY + 'rl = cmds.createRenderLayer(a, c, name="RL1")\n'
    'cmds.editRenderLayerMembers(rl, c, remove=True)\nout_m = sorted(cmds.editRenderLayerMembers(rl, q=True, fullNames=False) or [])\n')


# --- batch 14b: more untested items -------------------------------------------------------------------------------------
HUD14 = ["animationDetailsVisibility", "capsLockVisibility", "evaluationVisibility", "hikDetailsVisibility",
         "materialLoadingDetailsVisibility", "particleCountVisibility", "symmetryVisibility", "viewportRendererVisibility",
         "cacheVisibility", "currentContainerVisibility", "xgenHUDVisibility"]
for rt, item in (("ToggleAnimationDetails", "Animation Details"), ("ToggleCapsLockDisplay", "Caps Lock"),
                 ("ToggleEvaluationManagerVisibility", "Evaluation"), ("ToggleHikDetails", "HIK Details"),
                 ("ToggleMaterialLoadingDetailsVisibility", "Material Loading Details"), ("ToggleParticleCount", "Particle Count"),
                 ("ToggleSymmetryDisplay", "Symmetry"), ("ToggleViewportRenderer", "Viewport Renderer")):
    add("dp_hud_" + item.lower().replace(" ", "_"), "Display > Heads Up Display > %s (%s), twice: the HUD option variables that change." % (item, rt),
        ["Display/Heads Up Display/" + item], 'V = %r\nb0 = {k: cmds.optionVar(q=k) for k in V}\nmel.eval("%s")\nb1 = {k: cmds.optionVar(q=k) for k in V}\n'
        'mel.eval("%s")\nb2 = {k: cmds.optionVar(q=k) for k in V}\nout_on = sorted(k for k in V if b1[k] != b0[k])\nout_back = sorted(k for k in V if b2[k] != b0[k])\n'
        % (HUD14, rt, rt), mel=True, unverified=GUI % "heads-up display")
add("dp_hud_origin_axis", "Display > Heads Up Display > Origin Axis (ToggleOriginAxis: toggleAxis -origin), twice.",
    ["Display/Heads Up Display/Origin Axis"], 'b0 = cmds.toggleAxis(q=True, origin=True)\nmel.eval("ToggleOriginAxis")\n'
    'out_on = cmds.toggleAxis(q=True, origin=True)\nmel.eval("ToggleOriginAxis")\nout_back = cmds.toggleAxis(q=True, origin=True)\nout_b0 = b0\n', mel=True)
for rt, item, body in (("Fluids", "Fluids", 'mel.eval("create3DFluid 5 5 5 5 5 5")\ntr = cmds.listRelatives(cmds.ls(type="fluidShape"), parent=True)\n'),
                       ("Follicles", "Follicles", 'n = cmds.createNode("follicle")\ntr = cmds.listRelatives(n, parent=True)\n')):
    for verb in ("Hide", "Show"):
        add("dp_%s_%s" % (verb.lower(), rt.lower()), "Display > %s > %s (%s%s): the visibility of those objects." % (verb, item, verb, rt),
            ["Display/%s/%s" % (verb, item)], body + ('mel.eval("Hide%s")\n' % rt if verb == "Show" else "") +
            'mel.eval("%s%s")\nout_v = [cmds.getAttr(t + ".visibility") for t in tr]\n' % (verb, rt), mel=True,
            unverified=GUI % "hideShow, a no-op in headless mayapy")
for typ, item, kind in (("globalstitch", "Global Stitch", "globalStitch"), ("nucleus", "nucleuses", "nucleus")):
    add("mo_evaluate_" + typ, "Modify > Evaluate Nodes > %s off, then on (doEnableNodeItems false / true %s): node state." % (item, typ),
        ["Modify/Evaluate Nodes/" + item], 'n = cmds.createNode("%s")\nmel.eval("doEnableNodeItems false %s")\n'
        'out_off = cmds.getAttr(n + ".nodeState")\nmel.eval("doEnableNodeItems true %s")\nout_on = cmds.getAttr(n + ".nodeState")\n'
        'out_type = cmds.nodeType(n)\n' % (kind, typ, typ), mel=True)
add("ky_enable_ik_solver", "Key > IK/FK Keys > Enable IK Solver (ikSystem -solve off, then on) with an IK chain.",
    ["Key/IK/FK Keys/Enable IK Solver"], JN.replace("p=(0, 3, 0)", "p=(1, 3, 0)") + 'h = cmds.ikHandle(sj=j1, ee=j3)[0]\n'
    'cmds.ikSystem(e=True, sol=False)\ncmds.move(2, 4, 0, h)\n'
    'out_off = cmds.ikSystem(q=True, sol=True)\ncmds.ikSystem(e=True, sol=True)\nout_on = cmds.ikSystem(q=True, sol=True)\n')
for typ, item, kind in (("sampler", "Math Utilities/Rounding/Sampler", "asUtility"), ("projection", "2D Textures/2D Projection", "asTexture"),
                        ("stencil", "2D Textures/2D Stencil", "asTexture")):
    add("hs_" + typ, "Hypershade > Create > %s (shadingNode %s -%s)." % (item, typ, kind),
        ["Hypershade/Create/" + item], 'n = cmds.shadingNode("%s", %s=True)\nout_n = n\nout_type = cmds.nodeType(n)\n' % (typ, kind))
GK2 = GK.replace("cmds.currentTime(10)", "cmds.currentTime(7)")
add("ge_add_inbetween", "Graph Editor / Dope Sheet > Keys > Add Inbetween at frame 7 (keyframe -relative -timeChange 1 of the keys after).",
    both("Add Inbetween"), GK2 + 'cmds.keyframe(b, edit=True, relative=True, timeChange=1, time=(7.001, 100000))\n' + GKQ)
add("ge_remove_inbetween", "Graph Editor / Dope Sheet > Keys > Remove Inbetween at frame 7 (keyframe -relative -timeChange -1 of the keys after).",
    both("Remove Inbetween"), GK2 + 'cmds.keyframe(b, edit=True, relative=True, timeChange=-1, time=(7.001, 100000))\n' + GKQ)
for rt, item in (("SelectEdgeLoopSp", "To Edge Loop"), ("SelectEdgeRingSp", "To Edge Ring")):
    add("uv_convert_" + item.lower().replace(" ", "_"), "UV Editor > Select > Convert Selection > %s (%s) of one edge of a grid." % (item, rt),
        ["UV Editor/Select/Convert Selection/" + item], 'g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]\ncmds.select(g + ".e[16]")\n'
        'mel.eval("%s")\nout_sel = cmds.ls(sl=True, flatten=True)\n' % rt, mel=True)
add("uv_convert_connected_faces", "UV Editor > Select > Convert Selection > To Connected Faces (polySelect -extendToShell) of one face.",
    ["UV Editor/Select/Convert Selection/To Connected Faces"], 'g = cmds.polyPlane(n="grid", w=4, h=4, sx=2, sy=2)[0]\ncmds.polyCube(n="box")\n'
    'cmds.select(clear=True)\ncmds.polySelect(g, extendToShell=1)\nout_sel = cmds.ls(sl=True, flatten=True)\n')
add("tx_create_pose", "Trax Editor > Create > Pose (pose -name pose1) of a character, then the cube moved and the pose applied.",
    ["Trax Editor/Create/Pose"], 'c = cmds.polyCube(n="box")[0]\ncmds.move(1, 2, 0, c)\nch = cmds.character(c + ".translateX", c + ".translateY", n="char1")\n'
    'out_p = cmds.pose(ch, name="pose1")\ncmds.move(5, 5, 0, c)\ncmds.pose(ch, apply=True, name="pose1")\n'
    'out_all = cmds.pose(ch, q=True, allPoses=True)\nout_t = cmds.getAttr(c + ".translate")\n')


# a referenced shape's creation node keeps the file's name in the kit (its mesh is the library's, read-only)
REF_LIMIT = ("the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the "
             "file's name (polyCube1), Maya's is prop:polyCube1")
REF_LIMITED = {"fi_create_reference", "ref_reload", "ref_duplicate", "ref_replace", "ref_lock", "ref_unlock",
               "ref_select_file_contents", "ref_list_edits", "ref_load_related", "ref_clean_up"}

# headless mayapy can't record these (filled in after the first recording)
DROP = {"fi_increment_and_save", "dp_ik_handle_size", "dp_fast_interaction", "pb_range_prefs", "pb_range_enabled_clips",
        "li_assign_existing_openpbr", "mo_evaluate_globalstitch", "mo_evaluate_nucleus"}


def main():
    start = 2200
    for i, (slug, desc, menu, body, mel, extra) in enumerate(SPECS):
        n = start + i
        if slug in DROP:
            continue
        name = "%d_%s.py" % (n, slug)
        parity = {"tol": extra.get("tol", {}), "skip": extra.get("skip", ["uvs"]), "menu": menu}
        for key in ("dump", "unverified", "limit"):
            if extra.get(key):
                parity[key] = extra[key]
        if slug in REF_LIMITED:
            parity["limit"] = REF_LIMIT
        head = '"""%s"""\nPARITY = %r\n\nimport maya.cmds as cmds\n' % (desc, parity)
        if mel:
            head += "import maya.mel as mel\n"
        with open(os.path.join(OUT, name), "w") as f:
            f.write(head + "\n" + body)
    print(len(SPECS), "scenarios", start, "-", start + len(SPECS) - 1)


if __name__ == "__main__":
    main()
