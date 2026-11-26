# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya option windows of the uifix lane (option boxes of commands the menus left greyed); same spec as
operators/option_windows_spec.py. Titles, labels, order, defaults and choices follow GUI Maya 2027.3 (parity/ui
recordings).

Each window belongs to a menu path (``paths``) whose item runs ``allset.uifix_c_run`` (operators/uifix_c_ops.py):
the plain click runs the window's command with the saved option values over Maya's defaults, like Maya's menu item
with its option variables. The commands are the kit's maya.cmds look-alike (command_line/cmds_shim), the same code
the parity scenarios check; every field shown drives a flag of the command, and the Maya fields the kit can't honour
are listed greyed ("Not in Blender", ``missing``).
"""

import bpy

from .option_windows import F
from .option_windows import Window as _Window
from .option_windows_modify import FString

ACTION = "allset.uifix_c_run"


def _cmds():
    from ..command_line import cmds_shim
    return cmds_shim


def Window(key, title, button, path, fields, run, missing=(), **kw):
    """A window of the menu item ``path`` (its plain click and option box run ``allset.uifix_c_run``); key, title and
    command button first like ``option_windows.Window`` (tools/i18n_strings.py reads them)."""
    def done(context, v):
        run(context, v)         # a look-alike command returns Maya's names; the window only needs it to have run
        return {'FINISHED'}
    return _Window("c_" + key, title, button, (ACTION, {"item": path}), fields, done, paths=(path,), missing=missing,
                  **kw)


def selection(kind=None):
    """The selected objects in the look-alike's (Maya's) order, of one Blender type when ``kind`` is given."""
    return [o for o in _cmds()._selection() if kind is None or o.type == kind]


def _need(obs, text):
    if not obs:
        raise RuntimeError(text)
    return obs


def _names(obs):
    return [o.name for o in obs]


def _object_mode():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


class _Selected:
    """Select ``obs`` (Blender selection) while a look-alike command reads the selection, then restore it."""

    def __init__(self, obs):
        self.obs = list(obs)

    def __enter__(self):
        vl = bpy.context.view_layer
        self.was = [o for o in vl.objects if o.select_get()]
        self.active = vl.objects.active
        for o in self.was:
            o.select_set(False)
        for o in self.obs:
            o.select_set(True)
        if self.obs:
            vl.objects.active = self.obs[-1]

    def __exit__(self, *exc):
        vl = bpy.context.view_layer
        for o in vl.objects:
            o.select_set(o in self.was)
        vl.objects.active = self.active


def view_direction(context):
    """The active view's direction in Maya axes (Maya's "Active view" / "Current view direction"); the 3D View the
    command came from, else the largest one; looking down (top) without a 3D View."""
    from mathutils import Vector
    r3d = getattr(context, "region_data", None)
    if r3d is None:
        best = None
        for area in (context.screen.areas if context.screen else ()):
            if area.type == 'VIEW_3D' and (best is None or area.width * area.height > best.width * best.height):
                best = area
        r3d = best.spaces.active.region_3d if best is not None else None
    v = (r3d.view_rotation @ Vector((0.0, 0.0, -1.0))) if r3d is not None else Vector((0.0, 0.0, -1.0))
    return tuple(_cmds().to_maya(tuple(v)))


# --- Surfaces -----------------------------------------------------------------------------------------------------

_SIDE = {"End": 0, "Start": 1, "Both": 2}
_UVB = {"U": 0, "V": 1, "Both": 2}
_TOL = "Use tolerance: Global / Local, Tolerance (the kit's result is exact)"
_TOLS = "Use tolerance: Global / Local, Positional tolerance, Tangent tolerance (the kit's result is exact)"
_RANGE = "Curve range: Partial (the whole curve is used)"


def _run_extend_surface(context, v):
    srfs = _need(selection('SURFACE'), "Select NURBS surfaces to extend.")
    return _cmds().extendSurface(*_names(srfs), extensionType=1 if v["extension_type"] == "Extrapolate" else 0,
                                 distance=v["distance"], extendSide=_SIDE[v["extend_side"]],
                                 extendDirection=_UVB[v["extend_direction"]], replaceOriginal=not v["keep_original"],
                                 constructionHistory=True)


def _run_offset_surface(context, v):
    srfs = _need(selection('SURFACE'), "Select NURBS surfaces to offset.")
    return _cmds().offsetSurface(*_names(srfs), distance=v["distance"], constructionHistory=True)


def _run_bevel(context, v):
    crvs = _need(selection('CURVE'), "Select curves to bevel.")
    return _cmds().bevel(*_names(crvs), width=v["width"], depth=v["depth"], extrudeDepth=v["extrude_height"],
                         constructionHistory=True)


def _run_intersect(context, v):
    srfs = selection('SURFACE')
    if len(srfs) < 2:
        raise RuntimeError("Select two NURBS surfaces to intersect.")
    return _cmds().intersect(*_names(srfs[:2]), firstSurface=v["create_for"] == "First surface",
                             constructionHistory=True)


def _run_untrim(context, v):
    srfs = _need(selection('SURFACE'), "Select trimmed NURBS surfaces.")
    return _cmds().untrim(*_names(srfs), constructionHistory=True)


def _run_project_curve(context, v):
    sel = selection()
    srfs = [o for o in sel if o.type == 'SURFACE']
    crvs = [o for o in sel if o.type == 'CURVE']
    if not srfs or not crvs:
        raise RuntimeError("Select curves and a NURBS surface to project them on.")
    kw = {"useNormal": True} if v["project_along"] == "Surface normal" else {"direction": view_direction(context)}
    out = []
    for c in crvs:
        out += _cmds().projectCurve(c.name, srfs[-1].name, constructionHistory=True, **kw)
    return out


def _run_global_stitch(context, v):
    srfs = selection('SURFACE')
    if len(srfs) < 2:
        raise RuntimeError("Select two or more NURBS surfaces to stitch.")
    return _cmds().globalStitch(*_names(srfs), maxSeparation=v["max_separation"], constructionHistory=True)


def _run_circular_fillet(context, v):
    srfs = selection('SURFACE')
    if len(srfs) < 2:
        raise RuntimeError("Select two NURBS surfaces to fillet.")
    return _cmds().circularFillet(*_names(srfs[:2]), primaryRadius=v["radius"], secondaryRadius=v["radius"],
                                  constructionHistory=True)


def _ends(ob):
    pts = ob.data.splines[0].points if ob.data.splines[0].type in ('NURBS', 'POLY') else ob.data.splines[0].bezier_points
    mw = ob.matrix_world
    return [mw @ p.co.to_3d() for p in (pts[0], pts[-1])]


def birail2_roles(curves):
    """(profile 1, profile 2, rail 1, rail 2) of four curves in pick order: Maya's Birail 2 Tool takes the two
    profiles first, then the two rails. Profile 1 is the profile nearer the rails' starts, rail 1 the rail at profile
    1's first end."""
    def near(p, c):
        return min((p - q).length for q in _ends(c))
    profs, rails = list(curves[:2]), list(curves[2:])
    start = _ends(rails[0])[0]
    profs.sort(key=lambda p: min((e - start).length for e in _ends(p)))
    p0 = _ends(profs[0])[0]
    rails.sort(key=lambda r: near(p0, r))
    return profs[0], profs[1], rails[0], rails[1]


def _run_birail2(context, v):
    _object_mode()
    from . import pick_order
    crvs = [o for o in pick_order.ordered(context) if o.type == 'CURVE']
    if len(crvs) != 4:
        raise RuntimeError("Select two profile curves and two rail curves.")
    p1, p2, r1, r2 = birail2_roles(crvs)
    return _cmds().doubleProfileBirailSurface(p1.name, p2.name, r1.name, r2.name, constructionHistory=True,
                                              polygon=0, transformMode=int(v["transform_control"] == "Proportional"),
                                              blendFactor=v["blend"])


# --- Curves -------------------------------------------------------------------------------------------------------

def _cos_curves():
    """The selected curves on surface (a curve object the kit keeps under its surface)."""
    from ..command_line import cmds_srf_ops
    out = []
    for o in selection('CURVE'):
        if cmds_srf_ops._cos_surface(o) is not None:
            out.append(o)
    return out


def _run_extend_cos(context, v):
    crvs = _need(_cos_curves(), "Select curves on surface to extend.")
    out = []
    for c in crvs:
        out += _cmds().extendCurve(c.name, curveOnSurface=True, distance=v["distance"],
                                   extensionType=("Linear", "Circular", "Extrapolate").index(v["extension_type"]),
                                   start=_SIDE[v["extend_at"]], constructionHistory=True) or []
    return out


def _run_offset_cos(context, v):
    crvs = _need(_cos_curves(), "Select curves on surface to offset.")
    out = []
    for c in crvs:
        out += _cmds().offsetCurveOnSurface(c.name, distance=v["distance"], constructionHistory=True) or []
    return out


def _run_project_tangent(context, v):
    sel = selection()
    crvs = [o for o in sel if o.type == 'CURVE']
    srfs = [o for o in sel if o.type in ('SURFACE', 'CURVE') and o not in crvs[:1]]
    if not crvs or not srfs:
        raise RuntimeError("Select a curve, then the surface (or curve) whose tangent it takes.")
    return _cmds().projectTangent(crvs[0].name, srfs[-1].name, tangentDirection=("U", "V", "Normal").index(v["align"]) + 1,
                                  tangentScale=v["scale"], rotate=v["rotation"], reverseTangent=v["reverse"],
                                  constructionHistory=True)


# --- Edit Mesh ----------------------------------------------------------------------------------------------------

def _run_invisible_faces(context, v):
    return _cmds().polyHole(assignHole=v["mode"] == "Assign")


_PLANES = {"YZ plane": (1.0, 0.0, 0.0), "ZX plane": (0.0, 1.0, 0.0), "XY plane": (0.0, 0.0, 1.0)}


def _run_project_curve_mesh(context, v):
    _object_mode()
    sel = selection()
    meshes = [o for o in sel if o.type == 'MESH']
    crvs = [o for o in sel if o.type == 'CURVE']
    if not meshes or not crvs:
        raise RuntimeError("Select a curve and a mesh to project it on.")
    d = _PLANES.get(v["along"])
    if d is None:
        d = view_direction(context)
    out = []
    for c in crvs:
        out += _cmds().polyProjectCurve(meshes[-1].name, c.name, direction=d, constructionHistory=True)
    return out


# --- Create -------------------------------------------------------------------------------------------------------

def _run_construction_plane(context, v):
    _cmds().CreateConstructionPlane()
    ob = context.view_layer.objects.active
    name = (_cmds().ls(sl=True) or [None])[0]
    if name:
        for axis in "XY":
            _cmds().setAttr(f"{name}.scale{axis}", v["size"] / 2.0)
    return {'FINISHED'} if ob is not None or name else None


def _run_ambient(context, v):
    return _cmds().ambientLight(intensity=v["intensity"])


def _run_volume(context, v):
    c = _cmds()
    c.CreateVolumeLight()
    for shape in c.listRelatives(c.ls(sl=True) or [], shapes=True) or []:
        c.setAttr(shape + ".intensity", v["intensity"])
    return {'FINISHED'}


def _run_partition(context, v):
    return _cmds().partition(name=v["name"] or "partition1")


# --- Display > NURBS ----------------------------------------------------------------------------------------------

def _nurbs_targets(v):
    if v.get("affected") == "All":
        return [o for o in bpy.context.view_layer.objects if o.type in ('SURFACE', 'CURVE')]
    return [o for o in selection() if o.type in ('SURFACE', 'CURVE')]


def _smoothness(level):
    def run(context, v):
        from ..command_line import cmds_cov12_ops
        obs = _nurbs_targets(v)
        with _Selected(obs):
            getattr(_cmds(), "NURBSSmoothness" + level)()
        if level == "Hull":
            for ob in obs:
                cmds_cov12_ops._display_set(ob, "simplifyU", int(v["hull_u"]))
                cmds_cov12_ops._display_set(ob, "simplifyV", int(v["hull_v"]))
        return {'FINISHED'}
    return run


def _run_custom_smoothness(context, v):
    from ..command_line import cmds_cov12_ops
    obs = _nurbs_targets(v)
    if obs:
        _cmds().displaySmoothness(*_names(obs), divisionsU=int(v["div_u"]), divisionsV=int(v["div_v"]),
                                  pointsWire=int(v["curve_div"]), pointsShaded=int(v["shaded_div"]))
    hull = v["geometry"] == "Hull"
    for ob in obs:
        cmds_cov12_ops._display_set(ob, "simplifyMode", int(hull))
        cmds_cov12_ops._display_set(ob, "simplifyU", int(v["hull_u"]) if hull else 1)
        cmds_cov12_ops._display_set(ob, "simplifyV", int(v["hull_v"]) if hull else 1)
    return {'FINISHED'}


_AFFECTED = F("affected", "Objects affected:", "enum", "Active", items=("Active", "All"))


# --- Edit > Delete by Type ----------------------------------------------------------------------------------------

def _run_delete_expressions(context, v):
    obs = selection()
    if v["hierarchy"] == "Below":
        from .freeze import hierarchy
        obs = list(hierarchy(obs))
    with _Selected(obs):
        return _cmds().DeleteExpressions()


# --- Render -------------------------------------------------------------------------------------------------------

_CURVATURE = ("Highest quality", "High quality", "Medium quality", "Low quality", "No curvature check")


def _run_tessellation(context, v):
    obs = ([o for o in context.view_layer.objects if o.type == 'SURFACE'] if v["apply"] == "All surfaces"
           else selection('SURFACE'))
    _need(obs, "PerformTessellationSetup: select NURBS surfaces")
    c = _cmds()
    for ob in obs:
        shape = c.shape_of(ob) or ob.name
        c.setAttr(shape + ".uDivisionsFactor", float(v["u_factor"]))
        c.setAttr(shape + ".vDivisionsFactor", float(v["v_factor"]))
        c.setAttr(shape + ".curvatureTolerance", _CURVATURE.index(v["curvature"]))
        c.setAttr(shape + ".smoothEdge", bool(v["smooth_edge"]))
        c.setAttr(shape + ".edgeSwap", bool(v["edge_swap"]))
    with _Selected(obs):
        return c.PerformTessellationSetup()


# --- shared -------------------------------------------------------------------------------------------------------

def _runtime(name):
    def run(context, v):
        return getattr(_cmds(), name)()
    return run


# --- Skin ---------------------------------------------------------------------------------------------------------

def _run_interactive_bind(context, v):
    c = _cmds()
    if v["bind_to"] == "Object hierarchy":
        raise RuntimeError("InteractiveBindSkin: Bind to Object hierarchy: the kit binds to joints only.")
    sel = [str(s) for s in (c.ls(sl=True) or [])]
    from ..command_line import cmds_rig_common
    joints = [s for s in sel if cmds_rig_common.find_joint(s) is not None]
    meshes = [s for s in sel if s not in joints and bpy.data.objects.get(s.rsplit("|", 1)[-1]) is not None
              and bpy.data.objects[s.rsplit("|", 1)[-1]].type == 'MESH']
    if not joints or not meshes:
        raise RuntimeError("InteractiveBindSkin: select the joints, then the meshes to bind")
    for m in meshes:
        c.skinCluster(*joints, m, toSelectedBones=v["bind_to"] == "Selected joints",
                      bindMethod=int(v["bind_method"] == "Closest in hierarchy"),
                      skinMethod=("Classic Linear", "Dual Quaternion", "Weight Blended").index(v["skinning"]),
                      maximumInfluences=int(v["max_influences"]), obeyMaxInfluences=bool(v["maintain_max"]))
    c.select(joints[0], replace=True)
    return {'FINISHED'}


# --- Visualize ----------------------------------------------------------------------------------------------------

def _run_anim_sweep(context, v):
    from . import uifix_c_ops
    scene = context.scene
    if v["time_range"] == "Time Slider":
        start, end = ((scene.frame_preview_start, scene.frame_preview_end) if scene.use_preview_range
                      else (scene.frame_start, scene.frame_end))
    else:
        start, end = v["start"], v["end"]
    return uifix_c_ops.animated_sweep(context, float(start), float(end), float(v["by"]),
                                      uniform=v["param"] == "Uniform",
                                      degree=1 if v["degree"] == "Linear" else 3, close=v["surface"] == "Close")


# --- Modify > Asset -----------------------------------------------------------------------------------------------

_HIER = ("Shapes", "Below (including shapes)", "Above", "All (below and above)")
_HIER2 = ("Shapes", "Below (includes shapes)", "Above", "All (below and above)")


def _asset_nodes(v):
    obs = selection()
    names = _names(obs)
    if v["hierarchy"]:
        kind = v["hier_kind"]
        if kind.startswith(("Above", "All")):
            for o in obs:
                p = o.parent
                while p is not None:
                    if p.name not in names:
                        names.append(p.name)
                    p = p.parent
    return names


def _hier_flags(v):
    kind = v["hier_kind"]
    return {"includeHierarchyBelow": True} if v["hierarchy"] and kind.startswith(("Below", "All")) else {}


def _run_create_asset(context, v):
    nodes = _asset_nodes(v)
    kw = {"addNode": nodes} if nodes else {}
    kw.update(_hier_flags(v) if nodes else {})
    if v["name"]:
        kw["name"] = v["name"]
    return _cmds().container(**kw)


def _run_create_dag_asset(context, v):
    names = _names(selection())
    return _cmds().container(type="dagContainer", **({"addNode": names} if names else {}))


def _current_asset(cmd):
    """The asset the selected nodes go into: the asset selected last, else the current asset (Maya)."""
    c = _cmds()
    sel = [str(n) for n in (c.ls(sl=True) or [])]
    assets = c.ls(type="container") or []
    picked = [n for n in sel if n in assets]
    if picked:
        return picked[-1]
    cur = c.container(query=True, current=True)
    if not cur:
        raise RuntimeError(f"{cmd}: Select the objects, then the asset (or set a current asset).")
    return cur


def _run_add_to_asset(context, v):
    asset = _current_asset("AddToContainer")
    nodes = [n for n in _asset_nodes(v) if n != asset]
    _need(nodes, "AddToContainer: Select the objects to add.")
    return _cmds().container(asset, edit=True, addNode=nodes, **_hier_flags(v))


def _run_remove_from_asset(context, v):
    c = _cmds()
    sel = _names(selection())
    _need(sel, "RemoveFromContainer: Select the asset members to remove.")
    done = []
    for n in sel:
        asset = c.container(query=True, findContainer=[n])
        if asset:
            c.container(asset, edit=True, removeNode=[n], **_hier_flags(v))
            done.append(n)
    return {'FINISHED'} if done else "RemoveFromContainer: the selected objects are in no asset."


def _run_publish_anchor(key, cmd):
    """Publish Parent / Child Anchor with the window's "Publish as" name (the look-alike's PublishParentAnchor /
    PublishChildAnchor use Maya's default names parent / child)."""
    def run(context, v):
        from ..command_line import cmds_cov15_ops as pub
        label = v["name"] or ("parent" if key == "parents" else "child")
        for asset, node in pub._selected_members(cmd):
            pairs = [list(p) for p in pub._publish_rec(asset).get(key, ())]
            pub._set_publish(asset, key, [p for p in pairs if p[1] != node] + [[label, node]])
        return {'FINISHED'}
    return run


# --- the windows --------------------------------------------------------------------------------------------------

WINDOWS = [
    # Surfaces
    Window("extend_surface", "Extend Surface Options", "Extend", "Surfaces/Extend", [
        F("extension_type", "Extension type:", "enum", "Tangent", items=("Tangent", "Extrapolate")),
        F("distance", "Distance:", "float", 1.0, lo=0.0, hi=10.0),
        F("extend_side", "Extend side:", "enum", "End", items=("Start", "End", "Both")),
        F("extend_direction", "Extend direction:", "enum", "U", items=("U", "V", "Both")),
        F("keep_original", "", "bool", False, text="Keep original"),
    ], _run_extend_surface, missing=("Join to original: off (the extension is always joined)",)),
    Window("offset_surface", "Offset Surface Options", "Offset", "Surfaces/Offset", [
        F("distance", "Offset distance:", "float", 1.0, lo=-10.0, hi=10.0),
    ], _run_offset_surface, missing=("Method: CV fit (Surface fit only)",)),
    Window("bevel_surface", "Bevel Options", "Bevel", "Surfaces/Bevel", [
        F("width", "Bevel width:", "float", 0.1, lo=0.0, hi=10.0),
        F("depth", "Bevel depth:", "float", 0.1, lo=0.0, hi=10.0),
        F("extrude_height", "Extrude height:", "float", 1.0, lo=0.0, hi=10.0),
    ], _run_bevel, missing=("Attach surfaces: off (one attached surface)", "Bevel: Top side / Bottom side / Off (Both)",
                            "Bevel corners / Bevel cap edge", _TOL, _RANGE, "Output geometry: Polygons / Bezier")),
    Window("intersect_surfaces", "Intersect Surfaces Options", "Intersect", "Surfaces/Intersect", [
        F("create_for", "Create curves for:", "enum", "Both surfaces", items=("First surface", "Both surfaces")),
    ], _run_intersect, missing=("Curve type: 3D world (curves on surface only)", _TOL)),
    Window("untrim", "Untrim Options", "Untrim", "Surfaces/Untrim", [], _run_untrim,
      missing=("Keep original", "Untrim: Last (every trim is removed: All)")),
    Window("project_curve", "Project Curve on Surface Options", "Project", "Surfaces/Project Curve on Surface", [
        F("project_along", "Project along:", "enum", "Active view", items=("Active view", "Surface normal")),
    ], _run_project_curve, missing=(_TOL, _RANGE)),
    Window("global_stitch", "Global Stitch Options", "Global Stitch", "Surfaces/Stitch/Global Stitch", [
        F("max_separation", "Max separation:", "float", 0.1, lo=0.0, hi=10.0),
    ], _run_global_stitch, missing=("Stitch corners / Stitch edges / Stitch smoothness (edges meet halfway)",
                                    "Stitch partial edges", "Modification resistance", "Sampling density",
                                    "Keep originals")),
    Window("circular_fillet", "Circular Fillet Options", "Fillet", "Surfaces/Surface Fillet/Circular Fillet", [
        F("radius", "Radius:", "float", 1.0, lo=0.0, hi=10.0),
    ], _run_circular_fillet, missing=("Create curve on surface", "Reverse primary surface normal",
                                      "Reverse secondary surface normal", _TOLS)),
    Window("birail2", "Birail 2 Options", "Birail 2 Tool", "Surfaces/Birail/Birail 2 Tool", [
        F("transform_control", "Transform control:", "enum", "Proportional",
          items=("Non proportional", "Proportional")),
        F("blend", "Profile blend value:", "float", 0.5, lo=0.0, hi=1.0),
    ], _run_birail2, missing=("Continuity: First profile, Second profile (off)",
                              "Rebuild: First profile, Second profile, First rail, Second rail (off)",
                              "Output geometry: Polygons", "Tool behavior: Exit on completion, Auto completion (picks "
                              "from the selection: profiles = the curves whose ends touch the other two)")),
    # Curves
    Window("extend_cos", "Extend Curve on Surface Options", "Extend CoS", "Curves/Extend/Extend Curve On Surface", [
        F("extension_type", "Extension type:", "enum", "Extrapolate", items=("Linear", "Circular", "Extrapolate")),
        F("distance", "Parametric distance:", "float", 0.1, lo=0.0, hi=1.0),
        F("extend_at", "Extend curve at:", "enum", "End", items=("Start", "End", "Both")),
    ], _run_extend_cos, missing=("Extend method: UV point (Parametric distance only)",
                                 "Join to original: off", "Remove multiple knots", "Keep original")),
    Window("offset_cos", "Offset Curve On Surface Options", "Offset", "Curves/Offset/Offset Curve On Surface", [
        F("distance", "Offset distance:", "float", 1.0, lo=-10.0, hi=10.0),
    ], _run_offset_cos, missing=("Connect breaks: Circular / Off", "Loop cutting", "Max subdivision density", _TOL,
                                 _RANGE)),
    Window("project_tangent", "Project Tangent Options", "Project", "Curves/Project Tangent", [
        F("align", "Tangent align direction:", "enum", "U", items=("U", "V", "Normal")),
        F("reverse", "", "bool", False, text="Reverse direction"),
        F("scale", "Tangent scale:", "float", 1.0, lo=-10.0, hi=10.0),
        F("rotation", "Tangent rotation:", "float", 0.0, lo=-360.0, hi=360.0),
    ], _run_project_tangent, missing=("Construction: Curvature (Tangent only)", "Keep original")),
    # Edit Mesh
    Window("invisible_faces", "Assign Invisible Faces Options", "Create", "Edit Mesh/Assign Invisible Faces", [
        F("mode", "Invisible Face:", "enum", "Assign", items=("Unassign", "Assign")),
    ], _run_invisible_faces),
    Window("project_curve_mesh", "Project Curve on Mesh Options", "Project Curve And Close", "Edit Mesh/Project Curve on Mesh", [
        F("along", "Project Along:", "enum", "Current view direction",
          items=("Current view direction", "YZ plane", "ZX plane", "XY plane")),
    ], _run_project_curve_mesh, apply_text="Project Curve",
        missing=("Automatic sampling / Manual curve samples (a point at every edge crossing)",
                 "Project to edges only", "Tolerance")),
    # Create
    Window("construction_plane", "Construction Plane Options", "Apply and Close", "Create/Construction Plane", [
        F("size", "Size:", "float", 24.0, lo=0.0, hi=100.0),
    ], _run_construction_plane, missing=("Pole axis: YZ / XZ (YX only)",)),
    Window("ambient_light", "Create Ambient Light Options", "Create", "Create/Lights/Ambient Light", [
        F("intensity", "Intensity:", "float", 1.0, lo=0.0, hi=10.0),
    ], _run_ambient, missing=("Ambient shade", "Cast shadows / Shadow rays (Blender's point light)")),
    Window("volume_light", "Create Volume Light Options", "Create", "Create/Lights/Volume Light", [
        F("intensity", "Intensity:", "float", 1.0, lo=0.0, hi=10.0),
    ], _run_volume, missing=("Color", "Cast shadows")),
    Window("partition", "Partition Options", "Apply and Close", "Create/Sets/Partition", [
        FString("name", "Name:", "partition1"),
    ], _run_partition),
    # Display > NURBS
    Window("smooth_hull", "NURBS Smoothness (Hull) Options", "Apply and Close", "Display/NURBS/Hull", [
        _AFFECTED,
        F("hull_u", "Hull simplification U:", "int", 2, lo=1, hi=10),
        F("hull_v", "Hull simplification V:", "int", 2, lo=1, hi=10),
    ], _smoothness("Hull")),
    Window("smooth_rough", "NURBS Smoothness (Rough) Options", "Apply and Close", "Display/NURBS/Rough", [_AFFECTED],
      _smoothness("Rough")),
    Window("smooth_medium", "NURBS Smoothness (Medium) Options", "Apply and Close", "Display/NURBS/Medium", [_AFFECTED],
      _smoothness("Medium")),
    Window("smooth_fine", "NURBS Smoothness (Fine) Options", "Apply and Close", "Display/NURBS/Fine", [_AFFECTED],
      _smoothness("Fine")),
    Window("smooth_custom", "NURBS Smoothness (Custom) Options", "Apply and Close", "Display/NURBS/Custom Smoothness", [
        _AFFECTED,
        F("geometry", "Geometry:", "enum", "Full", items=("Full", "Hull")),
        F("div_u", "Surface div per span U:", "int", 0, lo=0, hi=64),
        F("div_v", "Surface div per span V:", "int", 0, lo=0, hi=64),
        F("curve_div", "Curve div per span:", "int", 4, lo=1, hi=64),
        F("shaded_div", "Surface div per span:", "int", 1, lo=1, hi=64),
        F("hull_u", "Hull simplification U:", "int", 1, lo=1, hi=10),
        F("hull_v", "Hull simplification V:", "int", 1, lo=1, hi=10),
    ], _run_custom_smoothness, missing=("Display render tessellation geometry",)),
    # Edit
    Window("delete_expressions", "Delete Expressions Options", "Delete", "Edit/Delete by Type/Non-particle Expressions", [
        F("hierarchy", "Hierarchy:", "enum", "Selected", items=("Selected", "Below")),
    ], _run_delete_expressions, missing=("Expressions: From Channel Box (all keyable)", "Control points", "Shapes")),
    # Render
    Window("nurbs_tessellation", "Set NURBS Tessellation Options", "Set and Close", "Render/Set NURBS Tessellation", [
        F("apply", "Apply tessellation", "enum", "Selected surfaces", items=("Selected surfaces", "All surfaces")),
        F("curvature", "Curvature tolerance", "enum", "Medium quality", items=_CURVATURE),
        F("u_factor", "U division factor", "float", 1.5, lo=0.0, hi=10.0),
        F("v_factor", "V division factor", "float", 1.5, lo=0.0, hi=10.0),
        F("smooth_edge", "", "bool", False, text="Use smooth edge"),
        F("edge_swap", "", "bool", False, text="Edge swap"),
    ], _run_tessellation, apply_text="Set",
        missing=("Tessellation mode: Manual (Automatic)", "Use frame range / Compute from (the current frame and "
                 "every renderable camera)", "Smooth edge ratio")),
    # Deform
    # Skin
    Window("interactive_bind", "Interactive Bind Skin Options", "Bind Skin", "Skin/Interactive Bind Skin", [
        F("bind_to", "Bind to:", "enum", "Joint hierarchy",
          items=("Joint hierarchy", "Selected joints", "Object hierarchy")),
        F("bind_method", "Bind method:", "enum", "Closest distance", items=("Closest distance", "Closest in hierarchy")),
        F("skinning", "Skinning method:", "enum", "Classic Linear",
          items=("Classic Linear", "Dual Quaternion", "Weight Blended")),
        F("max_influences", "Max influences:", "int", 4, lo=1, hi=30),
        F("maintain_max", "", "bool", True, text="Maintain max influences", heading="After bind:"),
    ], _run_interactive_bind,
        missing=("Include Method / Minimum Weight / Volume Type (weights by closest distance, not capsule volumes)",
                 "Include hidden selections on creation")),
    # Visualize
    Window("anim_sweep", "Animation Sweep Options", "Anim Sweep", "Visualize/Create Animated Sweep", [
        F("time_range", "Time range:", "enum", "Start/End", items=("Time Slider", "Start/End")),
        F("start", "Start time:", "float", 1.0),
        F("end", "End time:", "float", 10.0),
        F("by", "By time:", "float", 1.0, lo=0.001, hi=100.0),
        F("param", "Parameterization:", "enum", "Uniform", items=("Uniform", "Chord length")),
        F("degree", "Surface degree:", "enum", "Cubic", items=("Linear", "Cubic")),
        F("surface", "Surface:", "enum", "Open", items=("Open", "Close")),
    ], _run_anim_sweep, enabled=lambda vals, name: name not in ("start", "end") or vals["time_range"] == "Start/End",
        missing=("Output geometry: Polygons",)),
    # Create / Modify > Asset
    Window("create_asset", "Create Advanced Asset Options", "Apply and Close", "Create/Asset/Create Asset", [
        FString("name", "Name:", "asset1"),
        F("hierarchy", "", "bool", True, text="Include Hierarchy"),
        F("hier_kind", "", "enum", "Shapes", items=_HIER),
    ], _run_create_asset,
        missing=("Operation: Preview contents", "Include Connected", "Include Shaders",
                 "Selection Transform / Transform Attributes")),
    Window("create_dag_asset", "Create Asset with Transform Options", "Apply and Close", "Create/Asset/Create Asset with Transform", [], _run_create_dag_asset,
      missing=("Operation: Preview contents", "Include these inputs: History / Channels / Set Driven Keys / "
               "Expressions / All Inputs (the selected objects only)", "Include Shading Network", "Include Outputs")),
    Window("add_to_asset", "Add to Asset Options", "Apply and Close", "Modify/Asset/Add to Asset", [
        F("hierarchy", "", "bool", True, text="Include Hierarchy"),
        F("hier_kind", "", "enum", "Shapes", items=_HIER2),
    ], _run_add_to_asset, missing=("Include Connected", "Include Shaders")),
    Window("remove_from_asset", "Remove from Asset Options", "Apply and Close", "Modify/Asset/Remove from Asset", [
        F("hierarchy", "", "bool", True, text="Include Hierarchy"),
        F("hier_kind", "", "enum", "Shapes", items=_HIER2),
    ], _run_remove_from_asset),
    Window("publish_child_anchor", "Publish Node Options", "Apply and Close", "Modify/Asset/Advanced Assets/Node Publishing/Publish Child Anchor", [FString("name", "Publish as:", "child")],
      _run_publish_anchor("children", "PublishChildAnchor")),
    Window("publish_parent_anchor", "Publish Node Options", "Apply and Close", "Modify/Asset/Advanced Assets/Node Publishing/Publish Parent Anchor", [FString("name", "Publish as:", "parent")],
      _run_publish_anchor("parents", "PublishParentAnchor")),
    Window("publish_root", "Publish Selection Transform Options", "Apply and Close", "Modify/Asset/Advanced Assets/Node Publishing/Publish as Selection Transform", [], _runtime("PublishRootTransform"),
      missing=("Parent and Child Anchor: off (both anchors are published)",)),
    Window("publish_connections", "Publish Connections Options", "Apply and Close", "Modify/Asset/Publish Connections", [],
      _runtime("PublishConnections"), missing=("Merge common inputs",)),
]


# --- FX / dynamics: the look-alike's runtime command with Maya's default options (their settings live in Maya's
# dynamics nodes; the kit's stand-ins keep only the default result) -------------------------------------------

WINDOWS += [Window("fx_" + key[:40], title, button, path, [], _runtime(cmd), missing=lines)
            for key, path, title, button, cmd, lines in (
    ('geometry_cache_append_to_cache', 'Cache/Geometry Cache/Append to Cache', 'Append to Geometry Cache Options', 'Append', 'geometryAppendCache',
     ('Append time range / Start / End / Evaluate every / Save every',)),
    ('geometry_cache_delete_cache', 'Cache/Geometry Cache/Delete Cache', 'Delete Geometry Cache Options', 'Delete', 'deleteGeometryCache',
     ('Files on disk',)),
    ('geometry_cache_delete_cache_frame', 'Cache/Geometry Cache/Delete Cache Frame', 'Delete Geometry Cache Frames Options', 'Delete', 'geometryDeleteCacheFrames',
     ('Delete time / Start delete frame / End delete frame / Removed frame renaming', 'Custom prefix / Delete backup files')),
    ('geometry_cache_merge_caches', 'Cache/Geometry Cache/Merge Caches', 'Merge Geometry Cache Options', 'Merge', 'geometryMergeCache',
     ('Cache directory / Cache name / Use Cache Name as Prefix / Cache Format / File distribution', 'One file per geometry / Store points as / Cache time range / Start/End / Evaluate every', 'Save every / Delete existing caches after merge')),
    ('geometry_cache_replace_cache', 'Cache/Geometry Cache/Replace Cache', 'Replace Geometry Cache Options', 'Replace', 'geometryReplaceCache',
     ('Cache directory / Cache name / Use Cache Name as Prefix / Cache Format / File distribution', 'One file per geometry / Store points as / Cache time range / Start/End / Evaluate every', 'Save every / Inherit modifications')),
    ('geometry_cache_replace_cache_frame', 'Cache/Geometry Cache/Replace Cache Frame', 'Replace Geometry Cache Frames Options', 'Replace', 'geometryReplaceCacheFrames',
     ('Evaluate every / Save every / Delete backup files / In tangent / Start interpolation frame', 'Start replace frame / End replace frame / End interpolation frame / Out tangent')),
    ('jiggle_jiggle_disk_cache', 'Deform/Jiggle/Jiggle Disk Cache', 'Disk Cache Options', 'Create', 'CreateDiskCache',
     ('Cache time range / Start/End / Sampling / Rate',)),
    ('fireworks', 'Effects/Fireworks', 'Create Fireworks Effect Options', 'Create', 'Fireworks',
     ('Fireworks name / Num rockets / Launch position X / Launch position Y / Launch position Z', 'Burst position center X / Burst position center Y / Burst position center Z', 'Burst position extents X / Burst position extents Y / Burst position extents Z', 'First launch frame / Launch rate (per frame) / Min flight time (frames)', 'Max flight time (frames) / Max burst speed')),
    ('flow_delete_selected_flow', 'Effects/Flow/Delete Selected Flow', 'Delete Surface Flow Effect Options', 'Delete', 'DeleteSurfaceFlow',
     ('Flow Deletion Controls / Delete surface flow particles',)),
    ('shatter', 'Effects/Shatter', 'Create Shatter Effect Options', 'Create', 'Shatter',
     ('Surface shatter name / Shard count / Extrude shards / Seed value / Post operation', 'Triangulate surface / Smooth shards / Original surface / Make original surface rigid', 'Verbose mode')),
    ('solvers_create_barrier_constraint', 'Fields/Solvers/Create Barrier Constraint', 'Constraint Options', 'Create', 'CreateBarrierConstraint',
     ('Constraint name / Constraint type / Interpenetrate / Set initial position: X / Y / Z',)),
    ('solvers_create_nail_constraint', 'Fields/Solvers/Create Nail Constraint', 'Constraint Options', 'Create', 'CreateNailConstraint',
     ('Constraint name / Constraint type / Interpenetrate / Set initial position: X / Y / Z',)),
    ('solvers_initial_state_resolve_interpenetration', 'Fields/Solvers/Initial State/Resolve Interpenetration', 'Resolve Interpenetration Options', 'Resolve Interpenetration', 'ResolveInterpenetration',
     ('Steps / Push Out / Crossover Push / Damp / Ignore Gravity',)),
    ('solvers_initial_state_set_initial_state', 'Fields/Solvers/Initial State/Set Initial State', 'Set Initial State Options', 'Set Initial State', 'SetInitialState',
     ('Density / Velocity / Temperature / Fuel / Color / Texture coordinates / Falloff',)),
    ('add_dynamic_locator_dynamic_boat', 'Fluids/Add Dynamic Locator/Dynamic Boat', 'Create Dynamic Boat Locator', 'Create Dynamic Boat Locator', 'AddBoatLocator',
     ('Free transform',)),
    ('add_dynamic_locator_dynamic_simple', 'Fluids/Add Dynamic Locator/Dynamic Simple', 'Add Dynamic Simple Locator', 'Add Dynamic Simple Locator', 'AddOceanDynamicLocator',
     ('Free transform',)),
    ('add_dynamic_locator_dynamic_surface', 'Fluids/Add Dynamic Locator/Dynamic Surface', 'Create Dynamic Surface Locator', 'Create Dynamic Surface Locator', 'AddDynamicBuoy',
     ('Free transform',)),
    ('add_edit_contents_gradients', 'Fluids/Add/Edit Contents/Gradients', 'Fluid Gradients Options', 'Apply and Close', 'FluidGradients',
     ('Density / Velocity / Temperature / Fuel',)),
    ('add_edit_contents_with_curve', 'Fluids/Add/Edit Contents/With Curve', 'Set Fluid Contents With Curve Options', 'Apply and Close', 'SetFluidAttrFromCurve',
     ('Density / Velocity / Temperature / Fuel / Color / Falloff / Operation / Number of curve samples', 'Radius / Curvature-based velocity / Set initial state')),
    ('create_boat_float_selected_object_s', 'Fluids/Create Boat/Float Selected Object(s)', 'Float Selected Objects', 'Float Selected Objects', 'FloatSelectedObjects',
     ('Free transform',)),
    ('create_boat_make_boat', 'Fluids/Create Boat/Make Boat', 'Make Boats', 'Make Boats', 'MakeBoats',
     ('Free transform',)),
    ('create_boat_make_motor_boat', 'Fluids/Create Boat/Make Motor Boat', 'Make Motor Boats', 'Make Motor Boats', 'MakeMotorBoats',
     ('Free transform',)),
    ('create_wake', 'Fluids/Create Wake', 'Create Wake', 'Create Wake', 'CreateOceanWake',
     ('Wake size / Wake intensity / Foam creation',)),
    ('extend_fluid', 'Fluids/Extend Fluid', 'Extend Fluid Options', 'Apply and Close', 'ExtendFluid',
     ('Rebuild initial state / Extend -X by / Extend X by / Extend -Y by / Extend Y by', 'Extend -Z by / Extend Z by')),
    ('pond', 'Fluids/Pond', 'Create Pond', 'Create Pond', 'CreatePond',
     ('Size',)),
    ('brush_animation_bake_spring_animation', 'Generate/Brush Animation/Bake Spring Animation', 'Bake Brush Spring Animations', 'Bake', 'BakeSpringAnimation',
     ('Start frame / End frame',)),
    ('brush_animation_loop_brush_animation', 'Generate/Brush Animation/Loop Brush Animation', 'Brush Animation Looping Options', 'Loop', 'LoopBrushAnimation',
     ('Cycle frames / Turbulence speedmult / Flow speedmult',)),
    ('brush_animation_make_brush_spring', 'Generate/Brush Animation/Make Brush Spring', 'Make Brush Spring Options', 'Create', 'MakeBrushSpring',
     ('Spring stiffness / Spring damp / Spring travel / Start frame',)),
    ('curve_utilities_make_pressure_curve', 'Generate/Curve Utilities/Make Pressure Curve', 'Make Pressure Curve Options', 'Create', 'MakePressureCurve',
     ('Control points / Offset scale',)),
    ('convert_toon_to_polygons', 'Toon/Convert Toon To Polygons', 'Convert Paint Effects to Polygons Options', 'Convert', 'ConvertPaintEffectsToPoly',
     ('Vertex color mode / Quad output / Hide strokes / Poly limit',)),
    ('delete_cache_frame', 'nCache/Delete Cache Frame', 'Delete nCache Frames Options', 'Delete', 'fluidDeleteCacheFrames',
     ('Start Delete Frame / End Delete Frame / Delete backup files',)),
    ('merge_caches_maya_fluid', 'nCache/Merge Caches/Maya Fluid', 'Merge Fluid nCache Options', 'Merge', 'fluidMergeCache',
     ('Cache directory / Cache name / Use as prefix / Cache format / File distribution', 'One file per object / Cache time range / Start/end / Evaluate every / Save every', 'Density / Velocity / Temperature / Fuel / Color / Texture coordinates / Falloff', 'Delete existing caches after merge')),
    ('merge_caches_nobject', 'nCache/Merge Caches/nObject', 'Merge nCache Options', 'Merge', 'nClothMergeCache',
     ('Cache directory / Cache name / Use cache name as prefix / Cache format / File distribution', 'One file per object / Cache time range / Start/End / Evaluate every / Save every', 'Delete existing caches after merge')),
    ('replace_caches_maya_fluid', 'nCache/Replace Caches/Maya Fluid', 'Replace Fluid nCache Options', 'Replace', 'fluidReplaceCache',
     ('Cache directory / Cache name / Use as prefix / Cache format / File distribution', 'One file per object / Cache time range / Start/end / Evaluate every / Save every', 'Density / Velocity / Temperature / Fuel / Color / Texture coordinates / Falloff', 'Inherit modifications')),
    ('replace_caches_nobject', 'nCache/Replace Caches/nObject', 'Replace nCache Options', 'Replace', 'nClothReplaceCache',
     ('Cache directory / Cache name / Use cache name as prefix / Cache format / File distribution', 'One file per object / Cache time range / Start/End / Evaluate every / Save every', 'Inherit modifications')),
    ('delete_history', 'nCloth/Delete History', 'Delete nCloth History Options', 'Delete', 'nClothDeleteHistory',
     ('Delete',)),
    ('tearable_surface', 'nConstraint/Tearable Surface', 'Create Tearable Surface Constraint Option Box', 'Create Constraint', 'nConstraintTearableSurface',
     ('Use Sets',)),
    ('make_selected_curves_dynamic', 'nHair/Make Selected Curves Dynamic', 'Make Curves Dynamic Options', 'Make Curves Dynamic', 'MakeCurvesDynamic',
     ('Output / Attach curves to selected surfaces / Snap curve base to surface', 'Collide With Mesh / Exact shape match')),
    ('randomize_follicles', 'nHair/Randomize Follicles', 'Randomize Follicles Options', 'Randomize Follicles', 'RandomizeFollicles',
     ('Range',)),
    ('transplant_hair', 'nHair/Transplant Hair', 'Transplant Hair Options', 'Transplant Hair', 'TransplantHair',
     ('Copy follicles / Place hairs into',)),
    ('create_emitter', 'nParticles/Create Emitter', 'Emitter Options (Create)', 'Create', 'NCreateEmitter',
     ('Emitter name / Solver / Emitter type / Rate (particles/sec) / Scale rate by object size', 'Need parent UV (NURBS) / Cycle emission / Cycle interval / Speed / Speed random', 'Tangent speed / Normal speed / Volume shape / Volume offset X / Volume offset Y', 'Volume offset Z / Volume sweep / Section radius / Die on emission volume exit', 'Away from center / Away from axis / Along axis / Around axis / Random direction', 'Directional speed / Scale speed by size')),
    ('create_springs', 'nParticles/Create Springs', 'Spring Options', 'Create', 'CreateSpring',
     ("Spring name / Add to existing spring / Don't duplicate springs / Set exclusive", 'Creation method / Min distance / Max distance / Wire walk length / Use per-spring stiffness', 'Use per-spring damping / Use per-spring restlength / Stiffness / Damping', 'Rest length / End1 weight / End2 weight')),
    ('goal', 'nParticles/Goal', 'Goal Options', 'Create', 'Goal',
     ('Goal weight / Use transform as goal',)),
)]
