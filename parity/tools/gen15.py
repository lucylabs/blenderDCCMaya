"""Generate batch-15 parity scenarios (2400+) into parity/scenarios/.

Untested Maya menu items (master/page/data.json minus every scenario's menu paths), largest untested menus first,
that a script can exercise: nCloth (create, passive collider, remove, delete history, display input / current
mesh, rest shape, output space), nConstraint (component, transform, point to surface ... weld borders, members),
nHair curve edits (Lock / Straighten / Smooth / Curl / Bend / Scale Curvature) and Create Hair, Fluids
(containers, emitters, ocean, pond, extend, resolution, collide), Toon fill shaders and Reverse Surfaces, Deform >
Shrink Wrap target / inner object / surfaces and Wire > Add Holder, Blend Shape > Swap, Hypershade delete / select
by type, duplicate and create items, UV camera-based projection, Select > Cluster Curve / To Face Path / component
masks, Display > Hide / Show of dynamics types, Fields / Solvers, nParticles goal / springs / emitters, Effects,
Mesh Display bake sets and shared instances, Shape Editor combination targets, Surfaces attach / tangents,
Visualize snapshots and bookmarks, Graph Editor curve colours, Modify > Evaluate Nodes, Playback, File > Archive
Scene, Stereo Camera. A menu item runs its runtime command (maya.mel) or the command the menu item runs, with
Maya's menu defaults; rows whose runtime command acts on UI state (a headless no-op) are marked ``unverified`` for
a GUI recording (gui_record.py). Pure window / tool openers are listed in report_batch15.md ("Not scriptable")."""
import os
import sys

OUT = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
GUI = "the runtime command acts on UI state (%s): record in GUI Maya (gui_record.py)"
SPECS = []   # (slug, desc, menu, body, mel, extra)


def add(slug, desc, menu, body, mel=True, **extra):
    SPECS.append((slug, desc, menu, body, mel, extra))


TOPT = 'out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))\n'

# --- nCloth -----------------------------------------------------------------------------------------------------------
CL = ('pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]\ncmds.move(0, 2, 0, pl)\ncmds.select(pl)\nmel.eval("nClothCreate")\n'
      'cs = cmds.ls(type="nCloth")[0]\n')
CLQ = 'out_c = cmds.ls(type="nCloth")\nout_nu = cmds.ls(type="nucleus")\n' + TOPT
SHQ = 'out_sh = sorted((s, cmds.getAttr(s + ".intermediateObject")) for s in cmds.listRelatives(pl, shapes=True))\n'
add("ncl_create", "nCloth > Create nCloth (nClothCreate) on a 4x4 plane: nCloth1, nucleus1, the output mesh.",
    ["nCloth/Create nCloth"], CL + CLQ + SHQ + 'out_space = cmds.getAttr(cs + ".localSpaceOutput")\n')
add("ncl_passive_collider", "nCloth > Create Passive Collider (nClothMakeCollide) on a cube next to a cloth.",
    ["nCloth/Create Passive Collider"], CL + 'b = cmds.polyCube(n="box")[0]\ncmds.select(b)\nmel.eval("nClothMakeCollide")\n'
    'out_r = cmds.ls(type="nRigid")\n' + CLQ)
add("ncl_remove", "nCloth > Remove nCloth (nClothRemove) of the selected cloth: the nCloth node goes, the mesh stays.",
    ["nCloth/Remove nCloth"], CL + 'cmds.select(pl)\nmel.eval("nClothRemove")\n' + CLQ + SHQ)
add("ncl_delete_history", "nCloth > Delete History (nClothDeleteHistory) of the selected cloth.",
    ["nCloth/Delete History"], CL + 'cmds.select(pl)\nmel.eval("nClothDeleteHistory")\n' + CLQ + SHQ)
add("ncl_display_input", "nCloth > Display Input Mesh (nClothDisplayInputMesh): the input shape shown, the output hidden.",
    ["nCloth/Display Input Mesh"], CL + 'cmds.select(pl)\nmel.eval("nClothDisplayInputMesh")\n' + SHQ +
    'out_v = sorted((s, cmds.getAttr(s + ".visibility")) for s in cmds.listRelatives(pl, shapes=True))\n')
add("ncl_display_current", "nCloth > Display Current Mesh (nClothDisplayCurrentMesh) after Display Input Mesh.",
    ["nCloth/Display Current Mesh"], CL + 'cmds.select(pl)\nmel.eval("nClothDisplayInputMesh")\nmel.eval("nClothDisplayCurrentMesh")\n' + SHQ +
    'out_v = sorted((s, cmds.getAttr(s + ".visibility")) for s in cmds.listRelatives(pl, shapes=True))\n')
RSQ = 'out_rest = cmds.listConnections(cs + ".restShapeMesh", source=True, destination=False, shapes=True)\n'
add("ncl_rest_to_start", "nCloth > Rest Shape > Set Rest To Start Shape (nClothRestToInputStart).",
    ["nCloth/Rest Shape/Set Rest To Start Shape"], CL + 'cmds.select(pl)\nmel.eval("nClothRestToInputStart")\n' + RSQ + TOPT)
add("ncl_rest_to_input", "nCloth > Rest Shape > Connect Input Mesh to Rest Shape (nClothRestToInput).",
    ["nCloth/Rest Shape/Connect Input Mesh to Rest Shape"], CL + 'cmds.select(pl)\nmel.eval("nClothRestToInput")\n' + RSQ + TOPT)
add("ncl_rest_to_mesh", "nCloth > Rest Shape > Connect Selected Mesh to Rest Shape (nClothRestToMesh): a second plane, then the cloth.",
    ["nCloth/Rest Shape/Connect Selected Mesh to Rest Shape"], CL + 'r = cmds.polyPlane(n="restMesh", w=2, h=2, sx=4, sy=4)[0]\n'
    'cmds.select(r, pl)\nmel.eval("nClothRestToMesh")\n' + RSQ + TOPT)
add("ncl_local_to_world", "nCloth > Convert nCloth Output Space > Local Space -> World Space (nClothLocalToWorld).",
    ["nCloth/Convert nCloth Output Space/Local Space -> World Space"], CL + 'cmds.select(pl)\nmel.eval("nClothLocalToWorld")\n'
    'out_space = cmds.getAttr(cs + ".localSpaceOutput")\n' + TOPT)
add("ncl_world_to_local", "nCloth > Convert nCloth Output Space > World Space -> Local Space (nClothWorldToLocal).",
    ["nCloth/Convert nCloth Output Space/World Space -> Local Space"], CL + 'cmds.select(pl)\nmel.eval("nClothLocalToWorld")\ncmds.select(pl)\nmel.eval("nClothWorldToLocal")\n'
    'out_space = cmds.getAttr(cs + ".localSpaceOutput")\n' + TOPT)

# --- nConstraint ------------------------------------------------------------------------------------------------------
EVAL = GUI % "doEnableNodeItems, a no-op in headless mayapy (2011_mo_evaluate_fluids too)"
NCQ = ('out_dc = cmds.ls(type="dynamicConstraint")\nout_m = [cmds.getAttr(n + ".constraintMethod") for n in out_dc]\n'
       'out_cr = [cmds.getAttr(n + ".connectionMethod") for n in out_dc]\n' + TOPT)
for rt, item, sel in (("nConstraintComponent", "Component", 'cmds.select(pl + ".vtx[0:4]")\n'),
                      ("nConstraintTransform", "Transform Constraint", 'cmds.select(pl + ".vtx[0:4]")\n'),
                      ("nConstraintComponentToComponent", "Component to Component", 'cmds.select(pl + ".vtx[0:4]", pl + ".vtx[20:24]")\n'),
                      ("nConstraintForceField", "Force Field", 'cmds.select(pl + ".vtx[12]")\n'),
                      ("nConstraintPointToSurface", "Point to Surface", 'b = cmds.polyCube(n="box")[0]\ncmds.select(pl + ".vtx[0:4]", b)\n'),
                      ("nConstraintSlideOnSurface", "Slide on Surface", 'b = cmds.polyCube(n="box")[0]\ncmds.select(pl + ".vtx[0:4]", b)\n'),
                      ("nConstraintTearableSurface", "Tearable Surface", 'cmds.select(pl)\n'),
                      ("nConstraintDisableCollision", "Disable Collision", 'cmds.select(pl + ".vtx[0:4]")\n'),
                      ("nConstraintAttractToMatch", "Attract to Matching Mesh", 'r = cmds.polyPlane(n="match", w=2, h=2, sx=4, sy=4)[0]\ncmds.select(pl, r)\n')):
    add("ncn_" + item.lower().replace(" ", "_"), "nConstraint > %s (%s) on a cloth plane." % (item, rt), ["nConstraint/" + item],
        CL + sel + 'mel.eval("%s")\n' % rt + NCQ)
CL2 = CL + ('p2 = cmds.polyPlane(n="cloth2", w=2, h=2, sx=4, sy=4)[0]\ncmds.move(2, 2, 0, p2)\ncmds.select(p2)\nmel.eval("nClothCreate")\n')
add("ncn_weld_adjacent_borders", "nConstraint > Weld Adjacent Borders (nConstraintWeldBorders) of two side-by-side cloths.",
    ["nConstraint/Weld Adjacent Borders"], CL2 + 'cmds.select(pl, p2)\nmel.eval("nConstraintWeldBorders")\n' + NCQ)
add("ncn_exclude_collide_pairs", "nConstraint > Exclude Collide Pairs (nConstraintCollisionExclusion) of two cloths.",
    ["nConstraint/Exclude Collide Pairs"], CL2 + 'cmds.select(pl, p2)\nmel.eval("nConstraintCollisionExclusion")\n' + NCQ)
NC1 = CL + 'cmds.select(pl + ".vtx[0:4]")\nmel.eval("nConstraintComponent")\ndc = cmds.ls(type="dynamicConstraint")[0]\n'
MEMQ = 'cmds.select("dynamicConstraint1")\nmel.eval("nConstraintSelectMembers")\nout_mem = cmds.ls(sl=True, flatten=True)\n'
add("ncn_add_members", "nConstraint > Add Members (nConstraintAddMembers) of two more vertices.",
    ["nConstraint/Add Members"], NC1 + 'cmds.select("dynamicConstraint1", pl + ".vtx[10:11]")\nmel.eval("nConstraintAddMembers")\n' + MEMQ)
add("ncn_remove_members", "nConstraint > Remove Members (nConstraintRemoveMembers) of one vertex.",
    ["nConstraint/Remove Members"], NC1 + 'cmds.select("dynamicConstraint1", pl + ".vtx[0]")\nmel.eval("nConstraintRemoveMembers")\n' + MEMQ)
add("ncn_select_members", "nConstraint > Select Members (nConstraintSelectMembers) of the constraint.",
    ["nConstraint/Select Members"], NC1 + 'cmds.select("dynamicConstraint1")\nmel.eval("nConstraintSelectMembers")\nout_sel = cmds.ls(sl=True, flatten=True)\n')
add("ncn_remove_dynamic_constraint", "nConstraint > Remove Dynamic Constraint (dynamicConstraintRemove) of the selected constraint.",
    ["nConstraint/Remove Dynamic Constraint"], NC1 + 'cmds.select("dynamicConstraint1")\nmel.eval("dynamicConstraintRemove")\n' + NCQ)
add("ed_delete_all_dynamic_constraints", "Edit > Delete All by Type > Dynamic Constraints (DeleteAllDynamicConstraints).",
    ["Edit/Delete All by Type/Dynamic Constraints"], NC1 + 'mel.eval("DeleteAllDynamicConstraints")\n' + NCQ)
add("se_all_dynamic_constraints", "Select > All by Type > Dynamic Constraints (SelectAllDynamicConstraints).",
    ["Select/All by Type/Dynamic Constraints"], NC1 + 'cmds.select(clear=True)\nmel.eval("SelectAllDynamicConstraints")\nout_sel = cmds.ls(sl=True)\n')
add("mo_evaluate_dynamic_constraints", "Modify > Evaluate Nodes > Dynamic Constraints off, then on (doEnableNodeItems dynamicConstraint).",
    ["Modify/Evaluate Nodes/Dynamic Constraints"], NC1 + 'mel.eval("doEnableNodeItems false dynamicConstraint")\n'
    'out_off = cmds.getAttr(dc + ".enable")\nmel.eval("doEnableNodeItems true dynamicConstraint")\nout_on = cmds.getAttr(dc + ".enable")\n',
    unverified=EVAL)
for typ, item, setup in (("nCloth", "nCloths", CL + 'n = cs\n'),
                         ("nParticle", "nParticles", 'n = cmds.listRelatives(cmds.nParticle(p=[(0, 0, 0), (1, 1, 1)])[0], shapes=True)[0]\n'),
                         ("nRigid", "nRigids", 'b = cmds.polyCube(n="box")[0]\ncmds.select(b)\nmel.eval("nClothMakeCollide")\nn = cmds.ls(type="nRigid")[0]\n')):
    add("mo_evaluate_" + item.lower(), "Modify > Evaluate Nodes > %s off, then on (doEnableNodeItems false / true %s)." % (item, typ),
        ["Modify/Evaluate Nodes/" + item], setup + 'mel.eval("doEnableNodeItems false %s")\nout_off = cmds.getAttr(n + ".isDynamic")\n'
        'mel.eval("doEnableNodeItems true %s")\nout_on = cmds.getAttr(n + ".isDynamic")\n' % (typ, typ), unverified=EVAL)
for rt, item, setup in (("NCloths", "nCloths", CL), ("NParticles", "nParticles", 'cmds.nParticle(p=[(0, 0, 0), (1, 1, 1)])\n'),
                        ("NRigids", "nRigids", 'b = cmds.polyCube(n="box")[0]\ncmds.select(b)\nmel.eval("nClothMakeCollide")\n'),
                        ("DynamicConstraints", "Dynamic Constraints", NC1)):
    for verb in ("Hide", "Show"):
        add("dp_%s_%s" % (verb.lower(), rt.lower()), "Display > %s > %s (%s%s): the visibility of those objects." % (verb, item, verb, rt),
            ["Display/%s/%s" % (verb, item)], setup + ('mel.eval("Hide%s")\n' % rt if verb == "Show" else "") +
            'mel.eval("%s%s")\nout_v = sorted((t, cmds.getAttr(t + ".visibility")) for t in cmds.ls(transforms=True) if t not in ("persp", "top", "front", "side"))\n' % (verb, rt),
            unverified=GUI % "hideShow, a no-op in headless mayapy")

# --- nHair curve edits / Create Hair ----------------------------------------------------------------------------------
HC = ('c = cmds.curve(n="strand", d=3, p=[(0, 0, 0), (0.5, 1, 0), (-0.5, 2, 0.3), (0.4, 3, -0.2), (0, 4, 0)])\ncmds.select(c)\n')
CVQ = 'out_cv = [[round(v, 4) for v in p] for p in cmds.getAttr(c + ".cv[*]")]\n'
add("nh_create_hair", "nHair > Create Hair (CreateHair, default options) on a 2x2 plane.", ["nHair/Create Hair"],
    'pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]\ncmds.select(pl)\nmel.eval("CreateHair")\n'
    'out_hs = cmds.ls(type="hairSystem")\nout_f = len(cmds.ls(type="follicle"))\nout_nu = cmds.ls(type="nucleus")\n')
add("nh_unlock_length", "nHair > Modify Curves > Unlock Length (UnlockCurveLength) after Lock Length on a curve.",
    ["nHair/Modify Curves/Unlock Length", "nHair/Modify Curves/Lock Length"], HC + 'mel.eval("LockCurveLength")\nmel.eval("UnlockCurveLength")\n' + TOPT +
    'out_attrs = sorted(a for a in (cmds.listAttr(c, userDefined=True) or []))\n')
for rt, item in (("StraightenCurves", "Straighten"), ("SmoothHairCurves", "Smooth"), ("CurlCurves", "Curl"), ("BendCurves", "Bend"),
                 ("ScaleCurvature", "Scale Curvature")):
    add("nh_" + item.lower().replace(" ", "_"), "nHair > Modify Curves > %s (%s, default options) of a selected NURBS curve." % (item, rt),
        ["nHair/Modify Curves/" + item], HC + 'mel.eval("%s")\n' % rt + CVQ + TOPT, tol={"pos": 1e-3})

# --- Fluids -----------------------------------------------------------------------------------------------------------
FLQ = ('out_fl = cmds.ls(type="fluidShape")\nout_em = cmds.ls(type="fluidEmitter")\n'
       'out_res = [cmds.getAttr(f + ".resolution")[0] for f in out_fl]\nout_size = [cmds.getAttr(f + ".dimensions")[0] for f in out_fl]\n' + TOPT)
add("fl_3d_container", "Fluids > 3D Container (Create3DContainer, default options).", ["Fluids/3D Container"],
    'mel.eval("Create3DContainer")\n' + FLQ)
add("fl_2d_container", "Fluids > 2D Container (Create2DContainer, default options).", ["Fluids/2D Container"],
    'mel.eval("Create2DContainer")\n' + FLQ)
add("fl_emitter", "Fluids > Add/Edit Contents > Emitter (FluidEmitter) in a selected 3D container.", ["Fluids/Add/Edit Contents/Emitter"],
    'mel.eval("Create3DContainer")\ncmds.select(cmds.listRelatives(cmds.ls(type="fluidShape")[0], parent=True))\nmel.eval("FluidEmitter")\n' + FLQ)
add("fl_emit_from_object", "Fluids > Add/Edit Contents > Emit from Object (EmitFluidFromObject): a sphere, then the container.",
    ["Fluids/Add/Edit Contents/Emit from Object"], 'mel.eval("Create3DContainer")\nf = cmds.listRelatives(cmds.ls(type="fluidShape")[0], parent=True)[0]\n'
    's = cmds.polySphere(n="ball", r=0.5)[0]\ncmds.select(s, f)\nmel.eval("EmitFluidFromObject")\n' + FLQ)
add("fl_ocean", "Fluids > Ocean (CreateOcean, default options).", ["Fluids/Ocean"],
    'mel.eval("CreateOcean")\nout_os = cmds.ls(type="oceanShader")\n' + TOPT)
add("fl_pond", "Fluids > Pond (CreatePond, default options).", ["Fluids/Pond"], 'mel.eval("CreatePond")\n' + FLQ)
add("fl_extend_fluid", "Fluids > Extend Fluid (ExtendFluid, default options) of a selected 3D container.", ["Fluids/Extend Fluid"],
    'mel.eval("Create3DContainer")\ncmds.select(cmds.listRelatives(cmds.ls(type="fluidShape")[0], parent=True))\nmel.eval("ExtendFluid")\n' + FLQ)
add("fl_edit_resolution", "Fluids > Edit Fluid Resolution (EditFluidResolution, default options) of a selected 3D container.",
    ["Fluids/Edit Fluid Resolution"], 'mel.eval("Create3DContainer")\ncmds.select(cmds.listRelatives(cmds.ls(type="fluidShape")[0], parent=True))\n'
    'mel.eval("EditFluidResolution")\n' + FLQ)
add("fl_make_collide", "Fluids > Make Collide (MakeFluidCollide): a container, then a cube.", ["Fluids/Make Collide"],
    'mel.eval("Create3DContainer")\nf = cmds.listRelatives(cmds.ls(type="fluidShape")[0], parent=True)[0]\nb = cmds.polyCube(n="box")[0]\n'
    'cmds.select(f, b)\nmel.eval("MakeFluidCollide")\nout_g = cmds.ls(type="geoConnector")\n' + FLQ)

# --- Toon -------------------------------------------------------------------------------------------------------------
TQ = ('sg = cmds.listConnections(cmds.listRelatives(s, shapes=True)[0], type="shadingEngine")\nout_sg = sg\n'
      'm = cmds.listConnections(sg[0] + ".surfaceShader")\nout_m = m\nout_type = cmds.nodeType(m[0])\n')
for rt, item in (("AssignToonShaderSolid", "Solid Color"), ("AssignToonShaderLightAngle", "Light Angle Two Tone"),
                 ("AssignToonShaderShadedBrightness", "Shaded Brightness Two Tone"),
                 ("AssignToonShaderThreeToneBrightness", "Shaded Brightness Three Tone"), ("AssignToonShaderDarkProfile", "Dark Profile"),
                 ("AssignToonShaderRimLight", "Rim Light"), ("AssignToonShaderCircleHighlight", "Circle Highlight")):
    add("tn_fill_" + rt[16:].lower(), "Toon > Assign Fill Shader > %s (%s) on a selected sphere." % (item, rt),
        ["Toon/Assign Fill Shader/" + item], 's = cmds.polySphere(n="ball")[0]\ncmds.select(s)\nmel.eval("%s")\n' % rt + TQ, dump=["materials"])
add("tn_reverse_surfaces", "Toon > Reverse Surfaces (ReverseToonObjects) of a selected sphere: the normals reversed.",
    ["Toon/Reverse Surfaces"], 's = cmds.polySphere(n="ball", sx=6, sy=4)[0]\ncmds.select(s)\nmel.eval("ReverseToonObjects")\n', dump=["normals"])
for cam in ("persp", "front", "side", "top"):
    add("tn_bg_color_" + cam, "Toon > Set Camera Background Color > %s (the camera's backgroundColor)." % cam,
        ["Toon/Set Camera Background Color/" + cam], 'cmds.setAttr("%sShape.backgroundColor", 0.2, 0.4, 0.6, type="double3")\n'
        'out_bg = cmds.getAttr("%sShape.backgroundColor")\n' % (cam, cam), mel=False)

# --- Deform: Shrink Wrap edits, Wire holder, Blend Shape swap ---------------------------------------------------------
SW = ('s = cmds.polySphere(r=1, sx=12, sy=8, n="target")[0]\np = cmds.polyPlane(w=3, h=3, sx=4, sy=4, n="wrapped")[0]\n'
      'cmds.move(0, 1.5, 0, p)\ncmds.select(p, s)\nmel.eval("CreateShrinkWrap")\nsw = cmds.ls(type="shrinkWrap")[0]\n'
      'b = cmds.polyCube(n="box", w=3, h=0.5, d=3)[0]\n')
SWU = GUI % "doShrinkWrapArgList finds no shrinkwrap for any selection order in headless mayapy"
SWQ = ('out_tg = cmds.listConnections(sw + ".targetGeom", source=True, destination=False)\n'
       'out_in = cmds.listConnections(sw + ".innerGeom", source=True, destination=False)\n'
       'out_ts = cmds.listConnections(sw + ".targetSurfaces", source=True, destination=False) if cmds.attributeQuery("targetSurfaces", node=sw, exists=True) else None\n')
SWC = 'out_src = sorted(set(cmds.listConnections(sw, source=True, destination=False) or []))\n'
add("df_shrinkwrap_set_target", "Deform > ShrinkWrap > Set Target (SetShrinkWrapTarget): the wrapped plane, then a cube.",
    ["Deform/ShrinkWrap/Set Target"], SW + 'cmds.select(p, b)\nmel.eval("SetShrinkWrapTarget")\n' + SWQ, tol={"pos": 1e-3})
add("df_shrinkwrap_remove_target", "Deform > ShrinkWrap > Remove Target (RemoveShrinkWrapTarget): the wrapped plane, then its target.",
    ["Deform/ShrinkWrap/Remove Target"], SW + 'cmds.select(p, s)\nmel.eval("RemoveShrinkWrapTarget")\n' + SWQ, tol={"pos": 1e-3}, unverified=SWU)
add("df_shrinkwrap_set_inner", "Deform > ShrinkWrap > Set Inner Object (SetShrinkWrapInnerObject): the wrapped plane, then a cube.",
    ["Deform/ShrinkWrap/Set Inner Object"], SW + 'cmds.select(p, b)\nmel.eval("SetShrinkWrapInnerObject")\n' + SWQ, tol={"pos": 1e-3})
add("df_shrinkwrap_remove_inner", "Deform > ShrinkWrap > Remove Inner Object (RemoveShrinkWrapInnerObject) after Set Inner Object.",
    ["Deform/ShrinkWrap/Remove Inner Object"], SW + 'cmds.select(p, b)\nmel.eval("SetShrinkWrapInnerObject")\ncmds.select(p, b)\n'
    'mel.eval("RemoveShrinkWrapInnerObject")\n' + SWQ, tol={"pos": 1e-3}, unverified=SWU)
add("df_shrinkwrap_add_surfaces", "Deform > ShrinkWrap > Add surfaces (AddShrinkWrapSurfaces): the wrapped plane, then a cube.",
    ["Deform/ShrinkWrap/Add surfaces"], SW + 'cmds.select(b, s)\nmel.eval("AddShrinkWrapSurfaces")\n' + SWQ + SWC, tol={"pos": 1e-3})
add("df_shrinkwrap_remove_surfaces", "Deform > ShrinkWrap > Remove surfaces (RemoveShrinkWrapSurfaces) after Add surfaces.",
    ["Deform/ShrinkWrap/Remove surfaces"], SW + 'cmds.select(b, s)\nmel.eval("AddShrinkWrapSurfaces")\ncmds.select(b, s)\n'
    'mel.eval("RemoveShrinkWrapSurfaces")\n' + SWQ + SWC, tol={"pos": 1e-3})
add("df_wire_add_holder", "Deform > Wire > Add Holder (AddHolder): the wire curve, then a holder curve.", ["Deform/Wire/Add Holder"],
    'p = cmds.polyPlane(n="sheet", w=4, h=4, sx=8, sy=8)[0]\nc = cmds.curve(n="wireCrv", d=1, p=[(-2, 0, 0), (0, 0, 0), (2, 0, 0)])\n'
    'w = cmds.wire(p, w=c)[0]\nh = cmds.curve(n="holderCrv", d=1, p=[(-2, 0, 1), (0, 0, 1), (2, 0, 1)])\ncmds.select(c, h)\nmel.eval("AddHolder")\n'
    'out_h = cmds.listConnections(w + ".baseWire", source=True, destination=False)\nout_w = cmds.wire(w, q=True, wire=True)\n' + TOPT)
add("df_blend_shape_swap", "Deform > Blend Shape > Swap (SwapBlendShape) of two blend shape deformers on one mesh.",
    ["Deform/Blend Shape/Swap"], 'b = cmds.polyCube(n="base")[0]\nt1 = cmds.polyCube(n="t1")[0]\nt2 = cmds.polyCube(n="t2")[0]\n'
    'cmds.move(1, 0, 0, t1 + ".vtx[0]", r=True)\ncmds.move(0, 1, 0, t2 + ".vtx[1]", r=True)\n'
    'bs1 = cmds.blendShape(t1, b, n="bsA")[0]\nbs2 = cmds.blendShape(t2, b, n="bsB")[0]\ncmds.select(bs1, bs2)\nmel.eval("SwapBlendShape")\n'
    'out_h = [n for n in cmds.listHistory(b) if cmds.nodeType(n) == "blendShape"]\n',
    limit="a Blender mesh has one shape-key stack: the kit can't hold two blendShape deformers on one mesh (bsA, bsB)")

# --- Hypershade -------------------------------------------------------------------------------------------------------
HS = ('a = cmds.polyCube(n="box")[0]\nm = cmds.shadingNode("lambert", asShader=True, n="matA")\n'
      'sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="matASG")\ncmds.connectAttr(m + ".outColor", sg + ".surfaceShader")\n'
      'cmds.sets(a, e=True, forceElement=sg)\nt = cmds.shadingNode("checker", asTexture=True, n="chk")\ncmds.connectAttr(t + ".outColor", m + ".color")\n'
      'u = cmds.shadingNode("multiplyDivide", asUtility=True, n="md")\nu2 = cmds.shadingNode("reverse", asUtility=True, n="rev")\n')
HSU = GUI % "hyperShadePanelMenuCommand isn't in headless mayapy"
HSQ = ('out_mat = sorted(cmds.ls(materials=True))\nout_tex = sorted(cmds.ls(textures=True))\n'
       'out_util = sorted(n for n in cmds.ls(type=["multiplyDivide", "reverse", "place2dTexture"]))\n')
add("hs_delete", "Hypershade > Edit > Delete (delete the selected material).", ["Hypershade/Edit/Delete"],
    HS + 'cmds.select(m)\ncmds.delete()\n' + HSQ, mel=False)
add("hs_delete_all_utilities", "Hypershade > Edit > Delete All by Type > Utilities (HypershadeDeleteAllUtilities).",
    ["Hypershade/Edit/Delete All by Type/Utilities"], HS + 'mel.eval("HypershadeDeleteAllUtilities")\n' + HSQ, unverified=HSU)
add("hs_select_utilities", "Hypershade > Edit > Select All by Type > Utilities (HypershadeSelectUtilities).",
    ["Hypershade/Edit/Select All by Type/Utilities"], HS + 'cmds.select(clear=True)\nmel.eval("HypershadeSelectUtilities")\nout_sel = sorted(cmds.ls(sl=True))\n', unverified=HSU)
BK = 'b = cmds.polySphere(n="ball")[0]\ncmds.select(b)\nmel.eval("AssignNewSet")\n'
add("hs_delete_all_bake_sets", "Hypershade > Edit > Delete All by Type > Bake Sets (HypershadeDeleteAllBakeSets).",
    ["Hypershade/Edit/Delete All by Type/Bake Sets"], BK + 'mel.eval("HypershadeDeleteAllBakeSets")\nout_bs = cmds.ls(type="bakeSet")\n', unverified=HSU)
add("hs_select_bake_sets", "Hypershade > Edit > Select All by Type > Bake Sets (HypershadeSelectBakeSets).",
    ["Hypershade/Edit/Select All by Type/Bake Sets"], BK + 'cmds.select(clear=True)\nmel.eval("HypershadeSelectBakeSets")\nout_sel = sorted(cmds.ls(sl=True))\n', unverified=HSU)
add("hs_delete_duplicate_networks", "Hypershade > Edit > Delete Duplicate Shading Networks (HypershadeDeleteDuplicateShadingNetworks) of two identical lamberts.",
    ["Hypershade/Edit/Delete Duplicate Shading Networks"],
    'out_x = []\nfor i, nm in enumerate(("boxA", "boxB")):\n    o = cmds.polyCube(n=nm)[0]\n    cmds.move(i * 2, 0, 0, o)\n'
    '    m = cmds.shadingNode("lambert", asShader=True, n="mat%d" % i)\n    cmds.setAttr(m + ".color", 1, 0, 0, type="double3")\n'
    '    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="mat%dSG" % i)\n    cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")\n'
    '    cmds.sets(o, e=True, forceElement=sg)\nmel.eval("HypershadeDeleteDuplicateShadingNetworks")\nout_mat = sorted(cmds.ls(materials=True))\n'
    'out_sg = sorted(cmds.listConnections(cmds.listRelatives(o, shapes=True)[0], type="shadingEngine")[0] for o in ("boxA", "boxB"))\n', dump=["materials"])
add("hs_duplicate_with_connections", "Hypershade > Edit > Duplicate > With Connections to Network (duplicate -inputConnections) of a textured lambert.",
    ["Hypershade/Edit/Duplicate/With Connections to Network"], HS + 'd = cmds.duplicate(m, inputConnections=True)[0]\nout_d = d\n'
    'out_in = cmds.listConnections(d + ".color", source=True, destination=False)\n' + HSQ, mel=False)
for typ, item, kind in (("hairPhysicalShader", "Materials/Hair Physical Shader", "asShader"), ("fluidTexture2D", "2D Textures/Fluid Texture 2D", "asTexture"),
                        ("fluidTexture3D", "3D Textures/Fluid Texture 3D", "asTexture"), ("heightField", "General Utilities/Height Field", "asUtility"),
                        ("fluidShape", "Volumetric Materials/Fluid Shape", "asShader"), ("imagePlane", "Image Plane", "asUtility")):
    add("hs_" + typ.lower(), "Hypershade > Create > %s (shadingNode %s -%s)." % (item, typ, kind), ["Hypershade/Create/" + item],
        ('cmds.loadPlugin("hairPhysicalShader", quiet=True)\n' if typ == "hairPhysicalShader" else "") + 'n = cmds.shadingNode("%s", %s=True)\nout_n = n\nout_type = cmds.nodeType(n)\nout_p = cmds.listRelatives(n, parent=True)\n' % (typ, kind) + TOPT, mel=False)

# --- UV / Select ------------------------------------------------------------------------------------------------------
add("uv_camera_based", "UV Editor > Create > Camera-based (UVCameraBasedProjection) of a selected cube from the persp camera.",
    ["UV Editor/Create/Camera-based"], 'b = cmds.polyCube(n="box")[0]\ncmds.setAttr("persp.translate", 5, 4, 6)\ncmds.setAttr("persp.rotate", -30, 40, 0)\n'
    'cmds.select(b + ".f[*]")\nmel.eval("UVCameraBasedProjection")\nout_h = [cmds.nodeType(n) for n in cmds.listHistory(b)]\n', skip=[])
GRID = 'g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]\n'
for menu in ("Select/Convert Selection/To Face Path", "UV Editor/Select/Convert Selection/To Face Path"):
    add(("se_" if menu.startswith("Select") else "uv_") + "to_face_path", "%s (SelectFacePath) of one edge of a 4x4 grid." % menu.replace("/", " > "),
        [menu], GRID + 'cmds.select(g + ".e[16]")\nmel.eval("SelectFacePath")\nout_sel = cmds.ls(sl=True, flatten=True)\n')
add("se_cluster_curve", "Select > Cluster Curve (ClusterCurve) of a selected 4-CV curve: one cluster per CV.", ["Select/Cluster Curve"],
    'c = cmds.curve(n="crv", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])\ncmds.select(c)\nmel.eval("ClusterCurve")\n'
    'out_cl = sorted(cmds.ls(type="cluster"))\n' + TOPT)
add("se_all_strokes", "Select > All by Type > Strokes (SelectAllStrokes) in a scene without strokes: nothing selected.",
    ["Select/All by Type/Strokes"], 'b = cmds.polyCube(n="box")[0]\ncmds.select(b)\nmel.eval("SelectAllStrokes")\nout_sel = cmds.ls(sl=True)\n')
add("ed_delete_all_strokes", "Edit > Delete All by Type > Strokes (DeleteAllStrokes) in a scene without strokes: nothing goes.",
    ["Edit/Delete All by Type/Strokes"], 'b = cmds.polyCube(n="box")[0]\nmel.eval("DeleteAllStrokes")\n' + TOPT)
SM = 'cmds.polyCube(n="box")\ncmds.sphere(n="ns")\ncmds.select("ns")\n'
for rt, item, flags in (("SelectVertexFaceMask", "Vertex Face", ("polymeshVtxFace", "polymeshVertex")),
                        ("SelectCVsMask", "Control Vertex", ("controlVertex", "polymeshVertex")),
                        ("SelectCurvePointsMask", "Curve Point", ("curveParameterPoint", "surfaceParameterPoint")),
                        ("SelectEditPointsMask", "Edit Point", ("editPoint", "controlVertex")),
                        ("SelectHullsMask", "Hull", ("hull", "controlVertex")),
                        ("SelectIsoparmsMask", "Isoparm", ("isoparm", "controlVertex")),
                        ("SelectSurfacePointsMask", "Surface Point", ("surfaceParameterPoint", "controlVertex"))):
    add("se_mask_" + item.lower().replace(" ", "_"), "Select > Components > %s (%s): the component selection mask." % (item, rt),
        ["Select/Components/" + item], SM + 'mel.eval("%s")\nout_m = [cmds.selectType(q=True, **{k: True}) for k in %r]\nout_mode = cmds.selectMode(q=True, component=True)\n'
        % (rt, flags), unverified=GUI % "setSelectMode / selectType")

# --- Fields / Solvers, nParticles, Effects ----------------------------------------------------------------------------
PT = 'pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]\n'
add("fs_volume_curve", "Fields/Solvers > Volume Curve (CreateCurveField) along a selected curve.", ["Fields/Solvers/Volume Curve"],
    'c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (1, 2, 0), (2, 0, 0), (3, 2, 0)])\ncmds.select(c)\nmel.eval("CreateCurveField")\n'
    'out_f = cmds.ls(type="volumeAxisField")\n' + TOPT)
add("fs_use_selected_as_source", "Fields/Solvers > Use Selected as Source of Field (AttachSelectedAsSourceField): a field, then a sphere.",
    ["Fields/Solvers/Use Selected as Source"], 's = cmds.polySphere(n="ball")[0]\nf = cmds.radial(n="rad")[0]\ncmds.select(f, s)\n'
    'mel.eval("AttachSelectedAsSourceField")\nout_p = cmds.listRelatives(f, parent=True)\nout_c = cmds.listConnections(f, source=True, destination=False)\n' + TOPT)
add("fs_connect_to_time", "Fields/Solvers > Connect to Time (ConnectToTime) of a selected particle object.", ["Fields/Solvers/Connect to Time"],
    PT + 'ps = cmds.listRelatives(pt, shapes=True)[0]\ncmds.disconnectAttr("time1.outTime", ps + ".currentTime")\ncmds.select(pt)\n'
    'mel.eval("ConnectToTime")\nout_c = cmds.listConnections(ps + ".currentTime", source=True, destination=False)\n')
add("fs_initial_state_all", "Fields/Solvers > Initial State > Set for All Dynamic (SaveInitialStateAll) after moving a particle at frame 5.",
    ["Fields/Solvers/Initial State/Set for All Dynamic"], PT + 'cmds.currentTime(5)\ncmds.particle(pt, e=True, order=1, attribute="position", vectorValue=(2, 3, 4))\nmel.eval("SaveInitialStateAll")\n'
    'cmds.currentTime(1)\nout_n = cmds.particle(pt, q=True, count=True)\nout_p1 = [round(v, 4) for v in cmds.particle(pt, q=True, order=1, attribute="position")]\n')
add("fs_barrier_constraint", "Fields/Solvers > Create Barrier Constraint (CreateBarrierConstraint) of a rigid cube.",
    ["Fields/Solvers/Create Barrier Constraint"], 'b = cmds.polyCube(n="box")[0]\ncmds.move(0, 3, 0, b)\ncmds.rigidBody(b, active=True)\ncmds.select(b)\n'
    'mel.eval("CreateBarrierConstraint")\nout_rc = cmds.ls(type="rigidConstraint")\nout_ct = [cmds.getAttr(n + ".constraintType") for n in out_rc]\n' + TOPT)
add("fs_nail_constraint", "Fields/Solvers > Create Nail Constraint (CreateNailConstraint) of a rigid cube.",
    ["Fields/Solvers/Create Nail Constraint"], 'b = cmds.polyCube(n="box")[0]\ncmds.move(0, 3, 0, b)\ncmds.rigidBody(b, active=True)\ncmds.select(b)\n'
    'mel.eval("CreateNailConstraint")\nout_rc = cmds.ls(type="rigidConstraint")\nout_ct = [cmds.getAttr(n + ".constraintType") for n in out_rc]\n' + TOPT)
add("fs_rigid_body_collision", "Fields/Solvers > Set Rigid Body Collision (SetRigidBodyCollision) of two rigid cubes after Interpenetration.",
    ["Fields/Solvers/Set Rigid Body Collision"], 'a = cmds.polyCube(n="boxA")[0]\nb = cmds.polyCube(n="boxB")[0]\ncmds.move(0.5, 0, 0, b)\n'
    'cmds.rigidBody(a, active=True)\ncmds.rigidBody(b, active=True)\ncmds.select(a, b)\nmel.eval("SetRigidBodyInterpenetration")\ncmds.select(a, b)\n'
    'mel.eval("SetRigidBodyCollision")\n' + TOPT + 'out_rb = sorted(cmds.ls(type="rigidBody"))\n')
add("np_goal", "nParticles > Goal (Goal, default weight 0.5): a particle object, then a sphere.", ["nParticles/Goal"],
    PT + 's = cmds.polySphere(n="ball")[0]\ncmds.select(pt, s)\nmel.eval("Goal")\nout_g = cmds.goal(pt, q=True, goal=True)\n'
    'out_w = cmds.particle(pt, q=True, attribute="goalWeight[0]") if False else cmds.getAttr(cmds.listRelatives(pt, shapes=True)[0] + ".goalWeight[0]")\n')
add("np_create_springs", "nParticles > Create Springs (CreateSpring, default options) of a selected particle object.", ["nParticles/Create Springs"],
    PT + 'cmds.select(pt)\nmel.eval("CreateSpring")\nout_s = cmds.ls(type="spring")\n' + TOPT)
add("np_create_emitter", "nParticles > Create Emitter (NCreateEmitter, default options): an omni emitter, nParticle and nucleus.",
    ["nParticles/Create Emitter"], 'mel.eval("NCreateEmitter")\nout_e = cmds.ls(type="pointEmitter")\nout_np = cmds.ls(type="nParticle")\n'
    'out_nu = cmds.ls(type="nucleus")\nout_rate = [cmds.getAttr(e + ".rate") for e in out_e]\n' + TOPT)
add("np_per_point_emission", "nParticles > Per-Point Emission Rates (PerPointEmissionRates) of an emitter from a selected sphere.",
    ["nParticles/Per-Point Emission Rates"], 's = cmds.polySphere(n="ball", sx=6, sy=4)[0]\ncmds.select(s)\n'
    'e = cmds.emitter(s, type="omni", n="em")[0]\npt = cmds.particle(n="pts")[0]\ncmds.connectDynamic(pt, em=e)\ncmds.select(e)\n'
    'mel.eval("PerPointEmissionRates")\nout_a = sorted(a for a in cmds.listAttr(cmds.listRelatives(pt, shapes=True)[0], userDefined=True) or [] if "rate" in a.lower())\n')
add("np_use_selected_emitter", "nParticles > Use Selected Emitter (UseSelectedEmitter): a particle object, then an emitter.",
    ["nParticles/Use Selected Emitter"], PT + 'e = cmds.emitter(n="em", pos=(0, 0, 0))[0]\ncmds.select(pt, e)\nmel.eval("UseSelectedEmitter")\n'
    'out_c = cmds.listConnections(cmds.listRelatives(pt, shapes=True)[0], type="pointEmitter")\n')
for rt, item, setup in (("Smoke", "Smoke", 's = cmds.polySphere(n="ball")[0]\ncmds.select(s)\n'),
                        ("Lightning", "Lightning", 'a = cmds.polySphere(n="ballA")[0]\nb = cmds.polySphere(n="ballB")[0]\ncmds.move(4, 0, 0, b)\ncmds.select(a, b)\n'),
                        ("CurveFlow", "Flow/Create Curve Flow", 's = cmds.polySphere(n="ball", r=0.3)[0]\nc = cmds.curve(n="path", d=3, p=[(0, 0, 0), (2, 2, 0), (4, 0, 0), (6, 2, 0)])\ncmds.select(s, c)\n'),
                        ("SurfaceFlow", "Flow/Create Surface Flow", 's = cmds.nurbsPlane(n="sheet", w=4)[0]\ncmds.select(s)\n')):
    add("ef_" + rt.lower(), "Effects > %s (%s, default options)." % (item.replace("/", " > "), rt), ["Effects/" + item],
        setup + 'mel.eval("%s")\n' % rt + TOPT + 'out_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(type=["particle", "pointEmitter", "field", "nurbsCurve", "flowAffect"])))\n')

# --- Mesh Display, Shape Editor, Surfaces, Visualize, Graph Editor, Playback, File, Stereo ------------------------------
add("md_assign_new_set", "Mesh Display > Assign New Set (AssignNewSet: a vertex bake set) to a selected sphere.", ["Mesh Display/Assign New Set"],
    BK + 'out_bs = cmds.ls(type="bakeSet")\nout_type = [cmds.nodeType(n) for n in out_bs]\nout_mem = sorted(cmds.sets(out_bs[0], q=True) or [])\n')
add("md_select_shared_instances", "Mesh Display > Per Instance Sharing > Select Shared Instances (SelectSharedColorInstances) of an instanced cube.",
    ["Mesh Display/Per Instance Sharing/Select Shared Instances"], 'b = cmds.polyCube(n="box")[0]\ni = cmds.instance(b, n="boxInst")[0]\ncmds.move(2, 0, 0, i)\n'
    'cmds.select(b)\nmel.eval("SelectSharedColorInstances")\nout_sel = cmds.ls(sl=True)\n')
BS = ('b = cmds.polyCube(n="base")[0]\nt1 = cmds.polyCube(n="t1")[0]\nt2 = cmds.polyCube(n="t2")[0]\ncmds.move(1, 0, 0, t1 + ".vtx[0]", r=True)\n'
      'cmds.move(0, 1, 0, t2 + ".vtx[1]", r=True)\nbs = cmds.blendShape(t1, t2, b, n="bs")[0]\n')
add("sh_add_combination_target", "Shape Editor > Create > Add Combination Target (combinationShape of targets 0 and 1).",
    ["Shape Editor/Create/Add Combination Target"], BS + 'cs = cmds.combinationShape(blendShape=bs, driverTargetIndex=[0, 1])\n'
    'out_al = cmds.aliasAttr(bs, q=True)\nout_n = cmds.blendShape(bs, q=True, weightCount=True)\n', mel=False)
add("sh_add_selection_combination", "Shape Editor > Create > Add Selection as Combination Target (a third target driven by targets 0 and 1).",
    ["Shape Editor/Create/Add Selection as Combination Target"], BS + 't3 = cmds.polyCube(n="t3")[0]\ncmds.move(0, 0, 1, t3 + ".vtx[2]", r=True)\n'
    'cmds.blendShape(bs, e=True, t=(b, 2, t3, 1.0))\ncmds.combinationShape(blendShape=bs, combinationTargetIndex=2, driverTargetIndex=[0, 1])\n'
    'out_al = cmds.aliasAttr(bs, q=True)\ncmds.setAttr(bs + ".w[0]", 1)\ncmds.setAttr(bs + ".w[1]", 1)\nout_w2 = cmds.getAttr(bs + ".w[2]")\n', mel=False)
NS = ('a = cmds.nurbsPlane(n="surfA", w=2, u=2, v=2)[0]\nb = cmds.nurbsPlane(n="surfB", w=2, u=2, v=2)[0]\ncmds.move(2.5, 0, 0, b)\n')
add("su_attach_without_moving", "Surfaces > Attach Without Moving (AttachSurfaceWithoutMoving) of two surface edge isoparms.",
    ["Surfaces/Attach Without Moving"], NS + 'cmds.select(a + ".u[1]", b + ".u[0]")\nmel.eval("AttachSurfaceWithoutMoving")\n' + TOPT, tol={"pos": 1e-3}, dump=["nurbs"])
for rt, item in (("BreakTangent", "Break Tangent"), ("SmoothTangent", "Smooth Tangent")):
    add("su_" + rt.lower(), "Surfaces > Surface Editing > %s (%s) at a selected inner isoparm." % (item, rt), ["Surfaces/Surface Editing/" + item],
        'a = cmds.nurbsPlane(n="surf", w=2, u=4, v=1)[0]\ncmds.select(a + ".u[0.5]")\nmel.eval("%s")\n' % rt + TOPT, tol={"pos": 1e-3}, dump=["nurbs"])
add("vi_update_snapshot", "Visualize > Update Snapshot (UpdateSnapshot) of an animation snapshot after a key changes.", ["Visualize/Update Snapshot"],
    'b = cmds.polyCube(n="box")[0]\ncmds.setKeyframe(b, at="tx", t=1, v=0)\ncmds.setKeyframe(b, at="tx", t=10, v=9)\n'
    'sn = cmds.snapshot(b, startTime=1, endTime=10, increment=3)\ncmds.setKeyframe(b, at="tx", t=10, v=4)\ncmds.select(sn[0])\nmel.eval("UpdateSnapshot")\n' + TOPT)
BM = ('cmds.loadPlugin("timeSliderBookmark", quiet=True)\ncmds.playbackOptions(min=1, max=100, animationStartTime=1, animationEndTime=100)\n'
      'for nm, s, e in (("bmA", 10, 20), ("bmB", 40, 60)):\n    n = cmds.createNode("timeSliderBookmark", n=nm)\n'
      '    cmds.setAttr(n + ".name", nm, type="string")\n    cmds.setAttr(n + ".timeRangeStart", s)\n    cmds.setAttr(n + ".timeRangeStop", e)\n'
      'cmds.select(clear=True)\n')
add("vi_bm_delete", "Visualize > Time Slider Bookmarks > Delete (DeleteCurrentBookmark) at frame 15.", ["Visualize/Time Slider Bookmarks/Delete"],
    BM + 'cmds.currentTime(15)\nmel.eval("DeleteCurrentBookmark")\nout_bm = sorted(cmds.ls(type="timeSliderBookmark"))\n',
    unverified=GUI % "deleteBookmarkAtCurrentTime reads the time slider, a no-op in headless mayapy")
add("vi_bm_delete_all", "Visualize > Time Slider Bookmarks > Delete All Bookmarks (DeleteAllBookmarks).", ["Visualize/Time Slider Bookmarks/Delete All Bookmarks"],
    BM + 'mel.eval("DeleteAllBookmarks")\nout_bm = sorted(cmds.ls(type="timeSliderBookmark"))\n')
add("ge_set_curve_colors", "Graph Editor > Edit > Set Curve Colors (the curve's useCurveColor on, curveColor).", ["Graph Editor/Edit/Set Curve Colors..."],
    'b = cmds.polyCube(n="box")[0]\ncmds.setKeyframe(b, at="tx", t=1, v=0)\ncmds.setKeyframe(b, at="tx", t=10, v=5)\ncv = cmds.listConnections(b + ".tx")[0]\n'
    'cmds.setAttr(cv + ".useCurveColor", 1)\ncmds.setAttr(cv + ".curveColor", 1, 0.5, 0, type="double3")\n'
    'out_u = cmds.getAttr(cv + ".useCurveColor")\nout_c = cmds.getAttr(cv + ".curveColor")\n', mel=False)
for rt, item in (("PlaybackForward", "Play"), ("PlaybackBackward", "Backward"), ("PlaybackStop", "Stop")):
    add("pb_" + item.lower(), "Playback > %s (%s), then the play state." % (item, rt), ["Playback/" + item],
        'mel.eval("%s")\nout_state = cmds.play(q=True, state=True)\nout_fwd = cmds.play(q=True, forward=True)\ncmds.play(state=False)\n' % rt,
        unverified=GUI % "play: headless mayapy doesn't play")
add("fi_archive_scene", "File > Archive Scene (ArchiveScene) of a saved scene: the zip file next to it.", ["File/Archive Scene"],
    'import os\nimport zipfile\nD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b15")\nos.makedirs(D, exist_ok=True)\n'
    'cmds.polyCube(n="box")\ncmds.file(rename=os.path.join(D, "arch.ma"))\ncmds.file(save=True, type="mayaAscii", force=True)\n'
    'z = os.path.join(D, "arch.ma.zip")\nif os.path.exists(z):\n    os.remove(z)\nmel.eval("ArchiveScene")\nout_zip = os.path.exists(z)\n'
    'out_names = sorted(os.path.basename(n) for n in zipfile.ZipFile(z).namelist() if not n.endswith("/")) if out_zip else []\n')
add("cr_stereo_camera", "Create > Cameras > Stereo Camera (stereoCameraRig.createStereoCameraRig): the rig and its three cameras.",
    ["Create/Cameras/Stereo Camera", "Stereo/Create/Stereo Camera"],
    'cmds.loadPlugin("stereoCamera", quiet=True)\nfrom maya.app.stereo import stereoCameraRig\nr = stereoCameraRig.createStereoCameraRig()\n'
    'out_r = r\nout_cams = sorted(cmds.listRelatives(r[0], allDescendents=True, type="camera") or [])\n' + TOPT, mel=False)

# --- batch 15b: hair system items, ocean locators / boats, Prelight --------------------------------------------------
HR = ('pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]\ncmds.select(pl)\nmel.eval("CreateHair")\nhs = cmds.ls(type="hairSystem")[0]\n'
      'fol = sorted(cmds.listRelatives(cmds.ls(type="follicle"), parent=True))\n')
GRPQ = ('out_v = sorted((c, cmds.getAttr(c + ".visibility")) for c in cmds.listRelatives(fol[0], children=True, type="transform") or [])\n'
        'out_o = sorted(set(cmds.getAttr(c + ".visibility") for c in cmds.ls("hairSystem1OutputCurves", dag=True, type="transform")))\n')
add("nh_delete_entire_hair_system", "nHair > Delete Entire Hair System (DeleteEntireHairSystem) of a selected hair system.",
    ["nHair/Delete Entire Hair System"], HR + 'cmds.select(cmds.listRelatives(hs, parent=True))\nmel.eval("DeleteEntireHairSystem")\n'
    'out_hs = cmds.ls(type="hairSystem")\nout_f = len(cmds.ls(type="follicle"))\n' + TOPT)
add("nh_delete_hair", "nHair > Delete Hair (DeleteHair) of two selected follicles.", ["nHair/Delete Hair"],
    HR + 'cmds.select(fol[:2])\nmel.eval("DeleteHair")\nout_f = len(cmds.ls(type="follicle"))\nout_hs = cmds.ls(type="hairSystem")\n')
for rt, item in (("DisplayHairCurves", "All Curves"), ("DisplayCurrentHairCurves", "Current Position"), ("DisplayHairCurvesStart", "Start Position"),
                 ("DisplayHairCurvesRestPosition", "Rest Position"), ("DisplayHairCurvesCurrentAndStart", "Current and Start"),
                 ("DisplayHairCurvesCurrentAndRest", "Current and Rest")):
    add("nh_display_" + item.lower().replace(" ", "_"), "nHair > Display > %s (%s) of a selected hair system: the curve groups shown." % (item, rt),
        ["nHair/Display/" + item], HR + 'cmds.select(cmds.listRelatives(hs, parent=True))\nmel.eval("%s")\n' % rt + GRPQ)
for rt, item in (("SetHairStartPositionFromCurrent", "Set Start Position/From Current"), ("SetHairStartPositionFromRest", "Set Start Position/From Rest"),
                 ("SetHairRestPositionFromStart", "Set Rest Position/From Start"), ("SetHairRestPositionFromCurrent", "Set Rest Position/From Current")):
    add("nh_" + item.lower().replace(" ", "_").replace("/", "_"), "nHair > %s (%s) of a selected hair system: the follicle's curves." % (item.replace("/", " > "), rt),
        ["nHair/" + item], HR + 'cmds.select(fol)\nmel.eval("%s")\n' % rt +
        'f = cmds.listRelatives(fol[0], shapes=True)[0]\nout_c = sorted(cmds.listRelatives(fol[0], children=True, type="transform") or [])\nout_sp = cmds.listConnections(f + ".startPosition", source=True, destination=False)\n'
        'out_rp = cmds.listConnections(f + ".restPosition", source=True, destination=False)\nout_rest = cmds.getAttr(f + ".restPose")\n')
for rt, item in (("ConvertHairSelectionToFollicles", "To Follicles"), ("ConvertHairSelectionToStartCurves", "To Start Curves"),
                 ("ConvertHairSelectionToRestCurves", "To Rest Curves"), ("ConvertHairSelectionToHairSystems", "To Hair Systems")):
    add("nh_convert_" + item.lower()[3:].replace(" ", "_"), "nHair > Convert Selection > %s (%s) of the selected hair system." % (item, rt),
        ["nHair/Convert Selection/" + item], HR + 'cmds.select(cmds.listRelatives(hs, parent=True))\nmel.eval("%s")\n' % rt +
        'sel = cmds.ls(sl=True)\nout_n = len(sel)\nout_types = sorted(set(cmds.nodeType(cmds.listRelatives(n, shapes=True)[0] if cmds.listRelatives(n, shapes=True) else n) for n in sel))\n')
add("nh_randomize_follicles", "nHair > Randomize Follicles (RandomizeFollicles, default options) of the selected follicles.", ["nHair/Randomize Follicles"],
    HR + 'cmds.select(fol)\nmel.eval("RandomizeFollicles")\nf = cmds.listRelatives(fol[0], shapes=True)[0]\n'
    'out_uv = [round(cmds.getAttr(f + ".parameterU"), 4), round(cmds.getAttr(f + ".parameterV"), 4)]\n')
OC = 'mel.eval("CreateOcean")\nos_ = cmds.ls(type="oceanShader")[0]\nop = [t for t in cmds.ls(transforms=True) if t.startswith("oceanPlane")][0]\n'
OCQ = TOPT + 'out_loc = sorted(cmds.ls(type="locator"))\nout_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(dag=True, shapes=True) if not n.endswith(("Shape", "ShapeOrig")) or True) - {"camera"})\n'
for rt, item, sel in (("AddOceanSurfaceLocator", "Add Dynamic Locator/Surface", 'cmds.select(op)\n'),
                      ("AddOceanDynamicLocator", "Add Dynamic Locator/Dynamic Simple", 'cmds.select(op)\n'),
                      ("AddBoatLocator", "Add Dynamic Locator/Dynamic Boat", 'cmds.select(op)\n'),
                      ("AddOceanPreviewPlane", "Add Preview Plane", 'cmds.select(op)\n'),
                      ("FloatSelectedObjects", "Create Boat/Float Selected Object(s)", 'b = cmds.polyCube(n="boat")[0]\ncmds.select(b, op)\n'),
                      ("MakeBoats", "Create Boat/Make Boat", 'b = cmds.polyCube(n="boat")[0]\ncmds.select(b, op)\n'),
                      ("MakeMotorBoats", "Create Boat/Make Motor Boat", 'b = cmds.polyCube(n="boat")[0]\ncmds.select(b, op)\n'),
                      ("CreateOceanWake", "Create Wake", 'cmds.select(op)\n')):
    add("fl_" + rt.lower(), "Fluids > %s (%s) on an ocean." % (item.replace("/", " > "), rt), ["Fluids/" + item], OC + sel + 'mel.eval("%s")\n' % rt + OCQ)
add("md_prelight", "Mesh Display > Prelight (Maya) (PrelightPolygon, default options) of a sphere lit by a directional light.", ["Mesh Display/Prelight (Maya)"],
    's = cmds.polySphere(n="ball", sx=8, sy=6)[0]\nl = cmds.directionalLight(n="sun")\ncmds.setAttr("sun.rotate", -45, 30, 0) if cmds.objExists("sun") else None\n'
    'cmds.select(s)\nmel.eval("PrelightPolygon")\nout_cs = cmds.polyColorSet(s, q=True, allColorSets=True)\n'
    'out_c = [round(v, 3) for v in cmds.polyColorPerVertex(s + ".vtx[0]", q=True, rgb=True)] if out_cs else None\n')


# --- batch 15c: Modify > Convert, Modify > Asset publishing ----------------------------------------------------------
add("mo_convert_fluid_to_polygons", "Modify > Convert > Fluid to Polygons (FluidsToPolygons) of a selected 3D container after emitting 5 frames.",
    ["Modify/Convert/Fluid to Polygons"], 'mel.eval("Create3DContainerEmitter")\nf = cmds.listRelatives(cmds.ls(type="fluidShape")[0], parent=True)[0]\n'
    'for t in range(1, 6):\n    cmds.currentTime(t)\ncmds.select(f)\nmel.eval("FluidsToPolygons")\n' + TOPT + 'out_m = sorted(cmds.ls(type="mesh"))\n', skip=["uvs", "points"])
add("mo_convert_nparticle_to_polygons", "Modify > Convert > nParticle to Polygons (NParticleToPolygons) of a selected 3-point nParticle.",
    ["Modify/Convert/nParticle to Polygons"], 'n = cmds.nParticle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)])[0]\ncmds.select(n)\nmel.eval("NParticleToPolygons")\n'
    + TOPT + 'out_m = sorted(cmds.ls(type="mesh"))\n', skip=["uvs", "points"])
AS = ('a = cmds.polyCube(n="box")[0]\nc = cmds.polySphere(n="ball")[0]\nct = cmds.container(n="asset1", addNode=[a, c])\n')
ASQ = ('out_root = cmds.container(ct, q=True, publishAsRoot=True)\nout_par = cmds.container(ct, q=True, publishAsParent=True)\n'
       'out_chi = cmds.container(ct, q=True, publishAsChild=True)\nout_pn = cmds.container(ct, q=True, publishName=True)\n')
add("mo_publish_selection_transform", "Modify > Asset > Advanced Assets > Node Publishing > Publish as Selection Transform (PublishRootTransform) of the cube.",
    ["Modify/Asset/Advanced Assets/Node Publishing/Publish as Selection Transform"], AS + 'cmds.select(a)\nmel.eval("PublishRootTransform")\n' + ASQ)
add("mo_publish_parent_anchor", "Modify > Asset > Advanced Assets > Node Publishing > Publish Parent Anchor (PublishParentAnchor) of the cube.",
    ["Modify/Asset/Advanced Assets/Node Publishing/Publish Parent Anchor"], AS + 'cmds.select(a)\nmel.eval("PublishParentAnchor")\n' + ASQ)
add("mo_publish_child_anchor", "Modify > Asset > Advanced Assets > Node Publishing > Publish Child Anchor (PublishChildAnchor) of the sphere.",
    ["Modify/Asset/Advanced Assets/Node Publishing/Publish Child Anchor"], AS + 'cmds.select(c)\nmel.eval("PublishChildAnchor")\n' + ASQ)
add("mo_unpublish_parent_anchor", "Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Parent Anchor (UnpublishParentAnchor) after publishing it.",
    ["Modify/Asset/Advanced Assets/Node Unpublishing/Unpublish Parent Anchor"], AS + 'cmds.select(a)\nmel.eval("PublishParentAnchor")\ncmds.select(a)\n'
    'mel.eval("UnpublishParentAnchor")\n' + ASQ)
add("mo_unpublish_child_anchor", "Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Child Anchor (UnpublishChildAnchor) after publishing it.",
    ["Modify/Asset/Advanced Assets/Node Unpublishing/Unpublish Child Anchor"], AS + 'cmds.select(c)\nmel.eval("PublishChildAnchor")\ncmds.select(c)\n'
    'mel.eval("UnpublishChildAnchor")\n' + ASQ)
add("mo_publish_node", "Modify > Asset > Publish Node (PublishNode) of the sphere.", ["Modify/Asset/Publish Node"],
    AS + 'cmds.select(c)\nmel.eval("PublishNode")\n' + ASQ)
add("mo_publish_connections", "Modify > Asset > Publish Connections (PublishConnections) of the selected cube.", ["Modify/Asset/Publish Connections"],
    AS + 'l = cmds.spaceLocator(n="drv")[0]\ncmds.connectAttr(l + ".tx", a + ".tx")\ncmds.select(ct)\nmel.eval("PublishConnections")\nout_bind = cmds.container(ct, q=True, bindAttr=True)\n' + ASQ)


# headless mayapy can't record these (filled in after the first recording)
DROP = {"se_mask_edit_point", "se_mask_isoparm", "df_wire_add_holder", "fs_use_selected_as_source", "np_per_point_emission",
        "ef_smoke", "ef_curveflow", "md_select_shared_instances", "sh_add_combination_target", "fl_extend_fluid", "fl_edit_resolution",
        "su_breaktangent", "su_smoothtangent", "su_attach_without_moving", "md_prelight",
        "nh_display_all_curves", "nh_display_current_position", "nh_display_start_position", "nh_display_rest_position",
        "nh_display_current_and_start", "nh_display_current_and_rest", "mo_publish_node"}


def main():
    start = 2400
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


if __name__ == "__main__" and "--notes" not in sys.argv:
    main()


# --- report_batch15.md notes: untested items that are pure window / tool openers (or editor display state) ---------------
PLUGIN = (("Deform/Muscle/", "Maya Muscle plug-in"), ("MASH/", "MASH plug-in"), ("Generate/X", "XGen"),
          ("Generate/Create Description", "XGen"), ("Generate/Import Collections", "XGen"), ("Generate/Export Collections", "XGen"),
          ("Generate/Export Selection as Archive", "XGen"), ("Generate/Batch Convert", "XGen"), ("Generate/Convert XGen", "XGen"),
          ("Generate/Convert to Interactive Groom", "XGen"), ("Generate/Import Preset", "XGen"), ("Generate/Export as Preset", "XGen"),
          ("Generate/Create Interactive Groom", "XGen interactive groom"), ("Generate/Interactive Groom", "XGen interactive groom"),
          ("Generate/Cache/", "XGen cache"), ("Generate/Convert Interactive Groom", "XGen interactive groom"), ("Generate/Display HUD", "XGen"),
          ("Modify/Convert/Convert XGen", "XGen"), ("Display/Heads Up Display/XGen", "XGen"), ("Create/Bifrost", "Bifrost"),
          ("Create/Universal Scene Description", "mayaUsd (not installed)"), ("Select/USD Selection Mode/", "mayaUsd (not installed)"),
          ("Hypershade/Create/Lights/Ufe Light", "mayaUsd (not installed)"), ("Hypershade/Create/Materials/Usd Preview", "mayaUsd (not installed)"),
          ("Hypershade/Create/General Utilities/Xgm", "XGen"), ("Create/MaterialX", "MaterialX plug-in"), ("Deform/ML Deformer", "ML Deformer plug-in"),
          ("File/Send To Unity", "Unity live link"), ("File/Send To Unreal", "Unreal live link"), ("File/Adobe", "After Effects live link"),
          ("File/Game Exporter", "Game Exporter plug-in"), ("Create/Adobe", "Illustrator import"), ("Create/SVG", "SVG plug-in"),
          ("Generate/Character Generator", "web service"), ("Generate/ReCap", "ReCap plug-in"), ("Create/Open Flow Studio", "web service"),
          ("Skeleton/HumanIK", "HumanIK window"), ("Skeleton/Quick Rig", "Quick Rig window"), ("Control/Create Control Rig", "HumanIK"),
          ("Control/Character Mapper", "HumanIK"), ("Key/Character Mapper", "HumanIK"), ("Control/Redirect", "HumanIK"), ("Key/Redirect", "HumanIK"))
WINDOW_MENUS = ("Windows", "Help", "Script Editor", "Connection Editor", "Component Editor", "UV Toolkit")
EDITOR_UI = ("/View/", "/Tabs/", "/Window/", "/Options/", "/Show/", "/List/", "/Help/", "/Theme/", "/Bookmarks/", "/Image/",
             "/Edit/Undo", "/Edit/Redo", "/Edit/Preferences", "/Edit/Transformation Tools/", "/Select/Pre-Select",
             "/Select/Prefer Selected", "/Select/Snap time", "/Layout/", "/Textures/")
EDITORS = ("Graph Editor", "Dope Sheet", "Trax Editor", "UV Editor", "Hypershade", "Reference Editor", "Shape Editor")


def classify(path):
    """("not scriptable" | "plug-in" | None, reason) for an untested menu item."""
    for pre, why in PLUGIN:
        if path.startswith(pre):
            return "plug-in", why
    top = path.split("/")[0]
    leaf = path.rsplit("/", 1)[-1]
    if top in WINDOW_MENUS:
        return "not scriptable", {"Windows": "opens an editor window", "Help": "opens help / web pages",
                                  "Script Editor": "Script Editor UI", "UV Toolkit": "UV Toolkit panel layout"}.get(
            top, "editor display option")
    if top in EDITORS and any(k in path for k in EDITOR_UI):
        return "not scriptable", "editor display / view state (no scene result)"
    if "Paint " in path or "Paint" == leaf[:5] or leaf.endswith((" Tool", " Brush")) or "/Sculpting Tools/" in path or \
            "/Tools/" in path or "Membership Tool" in leaf or "Interactive Grooming Tools" in path:
        return "not scriptable", "interactive tool (a context, no scriptable result)"
    if leaf.endswith(("...", "Editor", "Editor...")) or "Linking Editor" in path or leaf in (
            "Attribute Editor", "Material Attributes", "Rigid Body Solver Attributes", "Blue Pencil", "Bookmark Manager",
            "Edit", "Recent Files", "Recent Increments", "Recent Projects", "Recently Replaced Files", "Exit", "Render Using",
            "Render Settings", "Playblast", "Hide Modeling Toolkit", "Quad Draw", "Cut", "Copy", "Paste", "Repeat",
            "Recent Commands List", "UV Editor", "UV Set Editor", "Show Batch Render", "Batch Render", "Render Sequence",
            "Render Current Frame", "Redo Previous Render", "IPR Render Current Frame", "Redo Previous IPR Render",
            "Test Resolution", "Interactive Playback", "Interactive Creation", "Exit On Completion", "Show Bookmarks",
            "Unframe", "Auto Frame", "Auto Frame Time", "Auto Update", "Hide Zero Columns", "Auto-connect"):
        return "not scriptable", "opens a window / dialog or acts on the UI (no scene result)"
    if path.startswith(("Render/Test Resolution/", "Lighting/Shading/Light Linking", "Lighting/Shading/Assign Existing Material/",
                        "Lighting/Shading/Assign New Material/", "Lighting/Shading/Assign Favorite Material/",
                        "Control/Set Current Character Set/", "Key/Set Current Character Set/", "Display/Rendering/Stroke Display Quality/",
                        "Generate/Interactive Grooming Tools/", "Playback/Cached Playback/", "Display/Hide/Light Manipulators",
                        "Display/Show/Light Manipulators", "Display/Hide/Camera Manipulators", "Display/Show/Camera Manipulators",
                        "Display/Polygons/Limit to Selected", "Display/Object Display/Fast Interaction", "Display/Frame ",
                        "Display/Rendering/Camera/Light Manipulator/", "Audio/Waveform Display/", "Mesh Tools/Hide",
                        "Create/Polygon Primitives/", "Create/NURBS Primitives/", "Modify/Transformation Tools/",
                        "Hypershade/Graph/", "Hypershade/Create/Create Options/", "Graph Editor/Curves/Pin Channel",
                        "Graph Editor/Curves/Unpin Channel", "Graph Editor/Curves/Isolate Curve", "Graph Editor/Curves/Clamp Curves",
                        "Graph Editor/Curves/Offset Curves", "Shape Editor/Edit/Deselect All", "UV Editor/Edit/Reset UV Editor UI",
                        "nParticles/Create Options/", "Display/Heads Up Display/", "Playback/Set Range to/Preferences",
                        "Render/Run Render Diagnostics", "Render/Cancel Batch Render", "Fluids/Get Example",
                        "Hypershade/Edit/Revert Selected Swatches", "UV Editor/UV Sets/Auto-Load Textures")) or \
            leaf.startswith("No ") or "/No " in path:
        return "not scriptable", "viewport / UI state or a submenu of a window (no scene result)"
    return None, ""


def notes():
    """Rewrite the "Not scriptable" / "Plug-ins skipped" / "Not attempted" sections at the end of report_batch15.md."""
    import json
    sys.path.insert(0, "/DATA/lucylabs/experiments/BlenderDCC/master")
    import build_master
    data = json.load(open("/DATA/lucylabs/experiments/BlenderDCC/master/page/data.json"))
    covered = set()
    for f in os.listdir(OUT):
        if f.endswith(".py"):
            covered.update(build_master.scenario_paths(f[:-3]))
    rows = {"not scriptable": [], "plug-in": [], None: []}
    for it in data["items"]:
        if it["kind"] != "menu" or it["parity"] != "untested" or it["id"] in covered:
            continue
        kind, why = classify(it["id"])
        rows[kind].append((it["id"], why))
    rep = os.path.join(os.path.dirname(OUT), "report_batch15.md")
    text = open(rep).read().split("\n## Not scriptable")[0].rstrip() + "\n"
    text += ("\n## Not scriptable\n\nUntested menu items that only open a window / editor / tool or change UI state "
             "(no scriptable scene result): record nothing (%d).\n\n" % len(rows["not scriptable"]))
    text += "".join("- %s: %s\n" % r for r in rows["not scriptable"])
    text += ("\n## Plug-ins skipped\n\nHeavy or missing plug-ins (Muscle, MASH, XGen, Bifrost, mayaUsd, HumanIK, live "
             "links) (%d).\n\n" % len(rows["plug-in"]))
    text += "".join("- %s: %s\n" % r for r in rows["plug-in"])
    text += ("\n## Not attempted yet\n\nScriptable but left for a later round (%d): %s.\n\n" % (len(rows[None]), NOT_YET))
    text += "".join("- %s\n" % r[0] for r in rows[None])
    open(rep, "w").write(text)
    print({k or "later": len(v) for k, v in rows.items()})


NOT_YET = ("Paint Effects strokes / toon outlines (the kit has none), nHair display / paint, nCloth / nConstraint "
           "texture-vertex map conversions, caches (geometry / nCache / GPU / Alembic reference), headless-mayapy "
           "failures (Extend Fluid / Edit Fluid Resolution script errors, isoparm picks for Attach Without Moving / "
           "Break / Smooth Tangent, Wire Add Holder, Use Selected as Source, Curve Flow, Per-Point Emission, Smoke "
           "sprites, Prelight, per-instance colour sets, Publish Node prompt), and items whose runtime command wasn't "
           "found")


if __name__ == "__main__" and "--notes" in sys.argv:
    notes()
