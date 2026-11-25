# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 12b (parity scenarios 2014-2068; values from Maya 2027.3):

- Selection modes and masks: ``selectMode`` (object / component = Blender's Object / Edit mode), ``selectType``
  (the component pick mask = the mesh select mode; Maya's UV and UV Shell masks = the kit's UV component mode and
  UV Shell flag, operators/uv_components.py, uv_shell_select.py; all three mesh modes on = Multi-Component),
  ``ls -hilite`` (the objects in Edit mode), and the runtime commands of Select > Components (SelectVertexMask,
  SelectEdgeMask, SelectFacetMask, SelectUVMask, SelectMeshUVShell, SelectMultiComponentMask) and Select >
  Object/Component (SelectToggleMode), run through the kit's own operators.
- ``optionVar`` (-iv / -fv / -sv, the -*Append forms, -q, -exists, -remove, -list, -clearArray, -arraySize). Maya's
  Heads Up Display variables read and write the kit's HUD preferences (camera names, view axis, current frame,
  focal length, scene timecode, in-view messages, in-view editors) or Blender's own display (poly count = the 3D
  Views' Statistics overlay); the others live for the session (Blender's own preferences stay untouched). Display >
  Heads Up Display > Camera Names ... In-View Editors (ToggleCameraNames ... ToggleInViewEditor) toggle them like
  Maya; ToggleViewCube shows or hides the ViewCube (Maya's ``viewManip -visible``, not the viewCubeShowCube
  preference).
- ``listRelatives -shapes`` of a deformed object also lists its hidden ``<shape>Orig`` (Maya's intermediate shape,
  shown by Deform > Display Intermediate Objects), unless ``-noIntermediate``.
- ``sculpt -e`` (-dropoffDistance / -maxDisplacement / -mode / -insideMode / -dropoffType / -envelope, -prune:
  Deform > Prune Membership > Sculpt) and ``wire -e`` (-dropoffDistance index value / -envelope, -prune); the
  stretch origin of ``sculpt -n name`` is ``<name>StretchOrigin`` like Maya's.
- Alembic: Export All (``AbcExport`` without ``-root`` / ``-sl``) writes Maya's startup cameras too (made for the
  export when the scene has none, shown, rendered and perspective while it runs: Alembic has no orthographic
  camera); Export Selection (``-sl`` without ``-root``) writes only the selected transforms (each one an Empty in
  the file, no shape: Maya writes the selected nodes, not their shapes); a transform turned about X or Y only gets
  Maya's rotate order in the file (``_single_axis_orders``); ``AbcImport`` numbers an imported persp / top / front /
  side like Maya (persp1: the startup camera keeps its name).
- Trax Editor > Edit > Copy / Paste (Duplicate): ``clip -copy -name clip`` keeps the clips (their source and
  placement) on the session's clip clipboard, ``clip -paste [-startTime t]`` makes a new instance of each on the named
  (or current) character at t (default: the current time), like Library > Insert Clip.
- The MEL procedure ``blendShapeDuplicateTarget <blendShape> <index>`` (Shape Editor > Shapes > Duplicate Target):
  a new last target named like Add Target (the base's name, numbered: base1) at weight 1 with the source target's
  stored deltas; a target whose mesh still exists is connected to it in Maya and stores none, so its duplicate has
  none either (Maya 2027, parity 2068). ``getAttr bs1.weight -multiIndices``: the target indices.
- animCurve nodes: the channel curves (``<node>_<attr>``) can be selected (Graph Editor > Select Curve Nodes),
  ``ls -sl`` lists them, ``objExists`` / ``nodeType`` know them (animCurveTL / TA / TU).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["ls", "select", "objExists", "nodeType", "listRelatives", "sculpt", "wire", "AbcExport",
            "AbcImport", "clip", "getAttr"]
_RUNTIME = ["SelectVertexMask", "SelectEdgeMask", "SelectFacetMask", "SelectUVMask", "SelectMeshUVShell",
            "SelectMultiComponentMask", "SelectToggleMode", "ToggleCameraNames", "ToggleCurrentFrame",
            "ToggleFocalLength", "ToggleFrameRate", "ToggleObjectDetails", "TogglePolyCount", "ToggleSceneTimecode",
            "ToggleSelectDetails", "ToggleViewAxis", "ToggleViewCube", "ToggleInViewMessage", "ToggleInViewEditor"]
__all__ = _WRAPPED + _RUNTIME + ["selectMode", "selectType", "optionVar", "blendShapeDuplicateTarget"]
MEL_PROCS = ("blendShapeDuplicateTarget",)

_BASE = {}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _prefs():
    from .. import preferences
    return preferences.get(bpy.context)


# --- selection modes and masks ---------------------------------------------------------------------------------------

def _component_mode():
    return bpy.context.mode.startswith('EDIT')


def _masks():
    """{Maya selectType flag: on} of the component pick mask (Blender's mesh select mode and the kit's UV modes)."""
    from ..operators import uv_components, uv_shell_select
    ctx = bpy.context
    ts = ctx.scene.tool_settings
    shell = uv_shell_select.flag(ctx)
    uv = not shell and uv_components.in_uv_mode(ctx.scene)
    mode = tuple(bool(x) for x in ts.mesh_select_mode)
    multi = mode == (True, True, True) and not (uv or shell)
    plain = not (uv or shell or multi)
    return {"polymeshVertex": plain and mode[0], "polymeshEdge": plain and mode[1],
            "polymeshFace": plain and mode[2], "polymeshUV": uv, "meshUVShell": shell, "meshComponents": multi}


_MASK_FLAGS = (("polymeshVertex", "pv"), ("polymeshEdge", "pe"), ("polymeshFace", "pf"), ("polymeshUV", "puv"),
               ("meshUVShell", "msh"), ("meshComponents", "mc"))


def selectType(*args, **kwargs):
    """``selectType -q -<mask>``: the component pick mask; ``selectType -<mask> on/off`` sets one (vertex / edge /
    face = Blender's mesh select modes, at least one stays on; UV / UV Shell / Multi-Component = those modes)."""
    f = _Flags("selectType", kwargs)
    query = f.get("query", "q", False)
    values = {}
    for long, short in _MASK_FLAGS:
        v = f.get(long, short)
        if v is not None:
            values[long] = v
    f.get("objectComponent", "ocm", False)
    f.done()
    if list(_flatten(args)):
        raise TypeError("selectType takes no objects")
    masks = _masks()
    if query:
        if len(values) != 1:
            raise RuntimeError("selectType: query one mask flag")
        return masks[next(iter(values))]
    ts = bpy.context.scene.tool_settings
    for name, on in values.items():
        on = bool(on)
        if name in ("polymeshVertex", "polymeshEdge", "polymeshFace"):
            i = ("polymeshVertex", "polymeshEdge", "polymeshFace").index(name)
            mode = list(ts.mesh_select_mode)
            mode[i] = on
            if any(mode):
                ts.mesh_select_mode = mode
        elif on and name == "meshComponents":
            ts.mesh_select_mode = (True, True, True)
        elif name in ("polymeshUV", "meshUVShell") and _component_mode() and bpy.context.mode == 'EDIT_MESH':
            from ..operators import uv_components
            uv_components.set_component(bpy.context, ('UV' if name == "polymeshUV" else 'SHELL') if on else 'VERTEX')
    return None


def _to_object_mode():
    if bpy.context.mode != 'OBJECT' and bpy.context.view_layer.objects.active is not None:
        bpy.ops.object.mode_set(mode='OBJECT')


def _to_component_mode():
    if _component_mode():
        return
    vl = bpy.context.view_layer
    if vl.objects.active is None or not vl.objects.active.select_get():
        sel = _shim._selection()
        if not sel:
            return              # Maya: component mode with nothing hilited; Blender stays in Object mode
        vl.objects.active = sel[-1]
    if vl.objects.active.visible_get():
        bpy.ops.object.mode_set(mode='EDIT')


def selectMode(*args, **kwargs):
    """``selectMode -object`` / ``-component`` (Blender's Object / Edit mode on the selection); ``-q -o`` / ``-q -co``
    read it back."""
    f = _Flags("selectMode", kwargs)
    query = f.get("query", "q", False)
    obj = f.get("object", "o")
    comp = f.get("component", "co")
    for long, short in (("hierarchical", "h"), ("template", "t"), ("root", "r"), ("leaf", "l"),
                        ("preset", "p")):
        if f.get(long, short) and not query:
            raise RuntimeError(f"selectMode: -{long} isn't supported (the kit has object and component modes)")
    f.done()
    if list(_flatten(args)):
        raise TypeError("selectMode takes no objects")
    if query:
        if comp:
            return _component_mode()
        return not _component_mode()
    if comp:
        _to_component_mode()
    elif obj:
        _to_object_mode()
    return None


def _component(cmd, kind):
    """Select > Components > Vertex / Edge / Face / Multi-Component: the kit's F9 / F10 / F11 / F7."""
    vl = bpy.context.view_layer
    if vl.objects.active is None or not vl.objects.active.select_get():
        sel = [o for o in _shim._selection() if o.type == 'MESH']
        if not sel:
            return None
        vl.objects.active = sel[-1]
    if bpy.ops.allset.component_mode.poll():
        bpy.ops.allset.component_mode(type=kind)
    return None


def _uv_component(mode):
    if bpy.context.view_layer.objects.active is None:
        sel = [o for o in _shim._selection() if o.type == 'MESH']
        if not sel:
            return None
        bpy.context.view_layer.objects.active = sel[-1]
    if bpy.ops.allset.uv_component.poll():
        bpy.ops.allset.uv_component(mode=mode)
    return None


def SelectVertexMask(*args, **kwargs):
    """Select > Components > Vertex (F9)."""
    _runtime("SelectVertexMask", args, kwargs)
    return _component("SelectVertexMask", "VERT")


def SelectEdgeMask(*args, **kwargs):
    """Select > Components > Edge (F10)."""
    _runtime("SelectEdgeMask", args, kwargs)
    return _component("SelectEdgeMask", "EDGE")


def SelectFacetMask(*args, **kwargs):
    """Select > Components > Face (F11)."""
    _runtime("SelectFacetMask", args, kwargs)
    return _component("SelectFacetMask", "FACE")


def SelectMultiComponentMask(*args, **kwargs):
    """Select > Components > Multi-Component (F7)."""
    _runtime("SelectMultiComponentMask", args, kwargs)
    return _component("SelectMultiComponentMask", "MULTI")


def SelectUVMask(*args, **kwargs):
    """Select > Components > UV (F12)."""
    _runtime("SelectUVMask", args, kwargs)
    return _uv_component('UV')


def SelectMeshUVShell(*args, **kwargs):
    """Select > Components > UV Shell (Alt+F12)."""
    _runtime("SelectMeshUVShell", args, kwargs)
    return _uv_component('SHELL')


def SelectToggleMode(*args, **kwargs):
    """Select > Object/Component (F8)."""
    _runtime("SelectToggleMode", args, kwargs)
    vl = bpy.context.view_layer
    if vl.objects.active is None or not vl.objects.active.select_get():
        sel = _shim._selection()
        if sel:
            vl.objects.active = sel[-1]
    if bpy.ops.allset.toggle_sel_mode.poll():
        bpy.ops.allset.toggle_sel_mode()
    return None


# --- optionVar and the Heads Up Display -------------------------------------------------------------------------------

# Maya optionVars that are kit preferences (ui/view_furniture*.py, ui/view_message.py, ui/in_view.py)
_PREF_VARS = {"cameraNamesVisibility": "maya_camera_names", "viewAxisVisibility": "maya_view_axis",
              "currentFrameVisibility": "maya_hud_current_frame", "focalLengthVisibility": "maya_hud_focal_length",
              "sceneTimecodeVisibility": "maya_hud_scene_timecode", "inViewMessageEnable": "in_view_messages",
              "inViewEditorVisible": "inview_editors"}
# the session's other optionVars, with Maya's defaults of the Heads Up Display ones
_VARS = {"frameRateVisibility": 0, "objectDetailsVisibility": 0, "polyCountVisibility": 0,
         "selectDetailsVisibility": 0, "viewCubeShowCube": 1}


def _views():
    wm = bpy.context.window_manager
    for window in (wm.windows if wm is not None else ()):
        for area in window.screen.areas:
            if area.type == 'VIEW_3D':
                yield area.spaces.active


def _get_var(name):
    if name in _PREF_VARS:
        return int(bool(getattr(_prefs(), _PREF_VARS[name])))
    if name == "polyCountVisibility":
        views = list(_views())
        if views:
            return int(bool(views[0].overlay.show_stats))
    return _VARS.get(name)


def _set_var(name, value):
    if name in _PREF_VARS and isinstance(value, (int, float)):
        setattr(_prefs(), _PREF_VARS[name], bool(value))
        _redraw()
        return
    _VARS[name] = value
    if name == "polyCountVisibility" and isinstance(value, (int, float)):
        for space in _views():
            space.overlay.show_stats = bool(value)


def _redraw():
    wm = bpy.context.window_manager
    for window in (wm.windows if wm is not None else ()):
        for area in window.screen.areas:
            area.tag_redraw()


def _pairs(v):
    """-iv name value: one (name, value) pair or a list of them."""
    if isinstance(v, (list, tuple)) and len(v) == 2 and isinstance(v[0], str) and not isinstance(v[1], (list, tuple)):
        return [tuple(v)]
    return [tuple(p) for p in v]


def optionVar(*args, **kwargs):
    """Maya ``optionVar``: -iv / -fv / -sv name value (and -iva / -fva / -sva: append to an array), -q name,
    -exists name, -remove name, -list, -clearArray name, -arraySize name. A missing variable reads 0 like Maya."""
    f = _Flags("optionVar", kwargs)
    query = f.get("query", "q")
    exists = f.get("exists", "ex")
    remove = f.get("remove", "rm")
    list_ = f.get("list", "l", False)
    clear = f.get("clearArray", "ca")
    size = f.get("arraySize", "as")
    sets = []
    for long, short, kind in (("intValue", "iv", int), ("floatValue", "fv", float), ("stringValue", "sv", str)):
        v = f.get(long, short)
        if v is not None:
            sets += [(n, kind(x), False) for n, x in _pairs(v)]
    for long, short, kind in (("intValueAppend", "iva", int), ("floatValueAppend", "fva", float),
                              ("stringValueAppend", "sva", str)):
        v = f.get(long, short)
        if v is not None:
            sets += [(n, kind(x), True) for n, x in _pairs(v)]
    f.done()
    if list(_flatten(args)):
        raise TypeError("optionVar takes its variable names as flag values")
    if isinstance(query, str):
        v = _get_var(query)
        return 0 if v is None else list(v) if isinstance(v, list) else v
    if exists is not None:
        return _get_var(str(exists)) is not None
    if size is not None:
        v = _get_var(str(size))
        return len(v) if isinstance(v, list) else 0 if v is None else 1
    if list_:
        return sorted(set(_VARS) | set(_PREF_VARS))
    for name in ([remove] if isinstance(remove, str) else remove or []):
        _VARS.pop(name, None)
    if clear is not None:
        _VARS[str(clear)] = []
    for name, value, append in sets:
        if append:
            old = _VARS.get(name)
            _VARS[name] = (old if isinstance(old, list) else [] if old is None else [old]) + [value]
        else:
            _set_var(name, value)
    return None


def _toggle(var):
    _set_var(var, 0 if _get_var(var) else 1)
    return None


def ToggleCameraNames(*args, **kwargs):
    """Display > Heads Up Display > Camera Names."""
    _runtime("ToggleCameraNames", args, kwargs)
    return _toggle("cameraNamesVisibility")


def ToggleCurrentFrame(*args, **kwargs):
    """Display > Heads Up Display > Current Frame."""
    _runtime("ToggleCurrentFrame", args, kwargs)
    return _toggle("currentFrameVisibility")


def ToggleFocalLength(*args, **kwargs):
    """Display > Heads Up Display > Focal Length."""
    _runtime("ToggleFocalLength", args, kwargs)
    return _toggle("focalLengthVisibility")


def ToggleFrameRate(*args, **kwargs):
    """Display > Heads Up Display > Frame Rate."""
    _runtime("ToggleFrameRate", args, kwargs)
    return _toggle("frameRateVisibility")


def ToggleObjectDetails(*args, **kwargs):
    """Display > Heads Up Display > Object Details."""
    _runtime("ToggleObjectDetails", args, kwargs)
    return _toggle("objectDetailsVisibility")


def TogglePolyCount(*args, **kwargs):
    """Display > Heads Up Display > Poly Count (the 3D Views' Statistics overlay)."""
    _runtime("TogglePolyCount", args, kwargs)
    return _toggle("polyCountVisibility")


def ToggleSceneTimecode(*args, **kwargs):
    """Display > Heads Up Display > Scene Timecode."""
    _runtime("ToggleSceneTimecode", args, kwargs)
    return _toggle("sceneTimecodeVisibility")


def ToggleSelectDetails(*args, **kwargs):
    """Display > Heads Up Display > Select Details."""
    _runtime("ToggleSelectDetails", args, kwargs)
    return _toggle("selectDetailsVisibility")


def ToggleViewAxis(*args, **kwargs):
    """Display > Heads Up Display > View Axis."""
    _runtime("ToggleViewAxis", args, kwargs)
    return _toggle("viewAxisVisibility")


def ToggleInViewMessage(*args, **kwargs):
    """Display > Heads Up Display > In-view Messages."""
    _runtime("ToggleInViewMessage", args, kwargs)
    return _toggle("inViewMessageEnable")


def ToggleInViewEditor(*args, **kwargs):
    """Display > Heads Up Display > In-View Editors."""
    _runtime("ToggleInViewEditor", args, kwargs)
    return _toggle("inViewEditorVisible")


def ToggleViewCube(*args, **kwargs):
    """Display > Heads Up Display > ViewCube: shows / hides the ViewCube (Maya's viewManip -visible; the
    viewCubeShowCube optionVar is the Preferences' and stays)."""
    _runtime("ToggleViewCube", args, kwargs)
    prefs = _prefs()
    prefs.maya_viewcube = not prefs.maya_viewcube
    _redraw()
    return None


# --- animCurve nodes --------------------------------------------------------------------------------------------------

def anim_curves():
    """{animCurve name: Maya type} of the scene's channel curves (cmds_anim.curve_name names)."""
    from . import cmds_anim, cmds_anim_ops2
    cb = _shim._cb()
    out = {}
    for ob in bpy.context.scene.objects:
        if ob.animation_data is None or ob.name in _shim.DEFAULT_CAMERAS:
            continue
        for k in cmds_anim._all_keys(ob):
            fc = cb.fcurve(ob, k)
            if fc is None or not len(fc.keyframe_points):
                continue
            kind = {"t": "animCurveTL", "r": "animCurveTA"}.get(k[:1], "animCurveTU")
            out.setdefault(cmds_anim_ops2._curve_name(ob, k), kind)
    return out


def _curve_names(names):
    """The names of ``names`` that are animCurves (and no object has)."""
    plain = [str(n) for n in names if isinstance(n, str) and "." not in n and "*" not in n and "?" not in n
             and bpy.data.objects.get(n.rsplit("|", 1)[-1]) is None]
    if not plain:
        return []
    curves = anim_curves()
    return [n for n in plain if n.rsplit("|", 1)[-1] in curves]


def select(*args, **kwargs):
    """``select``; animCurve names are selected as nodes beside the objects (Graph Editor > Select Curve Nodes)."""
    names = list(_flatten(args))
    curves = _curve_names(names)
    if not curves:
        return _BASE["select"](*args, **kwargs)
    from . import cmds_nodes
    rest = [n for n in names if n not in curves]
    add = any(kwargs.get(k) for k in ("add", "af", "addFirst", "tgl", "toggle", "d", "deselect"))
    before = cmds_nodes.extra_selection() if add else []
    if rest:
        _BASE["select"](*rest, **kwargs)
    elif not add:
        _BASE["select"](clear=True)
    objects = [o.name for o in _shim._selection()]
    if kwargs.get("d") or kwargs.get("deselect"):
        extra = [n for n in before if n not in curves]
    elif kwargs.get("tgl") or kwargs.get("toggle"):
        extra = [n for n in before if n not in curves] + [n for n in curves if n not in before]
    else:
        extra = before + [n for n in curves if n not in before]
    cmds_nodes.select_nodes(objects + extra, keep_objects=True)
    return None


def ls(*args, **kwargs):
    """``ls``; ``-hilite`` (``-hl``): the objects in component (Edit) mode; animCurve names."""
    kw = dict(kwargs)
    hilite = kw.pop("hilite", kw.pop("hl", False))
    if hilite:
        names = [o.name for o in (getattr(bpy.context, "objects_in_mode", None) or ()) if o is not None]
        if kw or list(_flatten(args)):
            keep = set(_BASE["ls"](*args, **kw) or [])
            names = [n for n in names if n in keep]
        return names
    names = list(_flatten(args))
    curves = _curve_names(names) if names else []
    if curves:
        rest = [n for n in names if n not in curves]
        typ = kw.get("type", kw.get("typ"))
        types = [typ] if isinstance(typ, str) else list(typ or [])
        kinds = anim_curves()
        out = list(_BASE["ls"](*rest, **kw) or []) if rest else []
        return out + [n for n in curves if not types or kinds[n] in types or "animCurve" in types]
    return _BASE["ls"](*args, **kwargs)


def objExists(*args, **kwargs):
    """``objExists``; also animCurve nodes."""
    if _BASE["objExists"](*args, **kwargs):
        return True
    names = list(_flatten(args))
    return len(names) == 1 and bool(_curve_names(names))


def nodeType(*args, **kwargs):
    """``nodeType``; animCurveTL / TA / TU of an animCurve node."""
    names = list(_flatten(args))
    if len(names) == 1 and _curve_names(names):
        kind = anim_curves()[str(names[0]).rsplit("|", 1)[-1]]
        if kwargs.get("inherited") or kwargs.get("i"):
            return ["animCurve", kind]
        return kind
    return _BASE["nodeType"](*args, **kwargs)


# --- intermediate shapes ---------------------------------------------------------------------------------------------

def listRelatives(*args, **kwargs):
    """``listRelatives``; ``-shapes`` of a deformed object also names its hidden ``<shape>Orig`` like Maya (an
    intermediate shape under the transform), ``-noIntermediate`` (``-ni``) leaves every Orig out."""
    from ..operators import intermediate_objects as io
    kw = dict(kwargs)
    ni = kw.pop("noIntermediate", kw.pop("ni", False))
    out = _BASE["listRelatives"](*args, **kw)
    shapes = kw.get("shapes", kw.get("s", False))
    if not shapes or kw.get("parent", kw.get("p")) or kw.get("allParents", kw.get("ap")) or \
            kw.get("allDescendents", kw.get("ad")) or kw.get("type", kw.get("typ")):
        return out
    out = list(out or [])
    if ni:
        origs = {o.name for o in bpy.data.objects if io.is_intermediate(o)}
        return [n for n in out if n.rsplit("|", 1)[-1] not in origs] or None
    full = kw.get("fullPath", kw.get("f", False))
    names = [str(n) for n in _flatten(args)] or [o.name for o in _shim._selection()]
    for n in names:
        ob = bpy.data.objects.get(n.rsplit("|", 1)[-1])
        if ob is None or io.intermediates_of(ob) or not io.is_deformed(ob):
            continue
        shape = _shim.shape_of(ob)
        if not shape:
            continue
        name = f"{_shim._long_name(ob)}|{shape}Orig" if full else f"{shape}Orig"
        if name not in out:
            out.append(name)
    return out or None


# --- sculpt / wire -e -------------------------------------------------------------------------------------------------

def _prune(command, node):
    """Deform > Prune Membership: the points with weight 0 leave the node (cmds_rig_ops5's rule for cluster /
    lattice; Maya 2027 keeps a sculpt's or wire's weight-1 points even out of the deformer's reach, parity
    2015 / 2016)."""
    from .cmds_rig_ops5 import _prune_node
    return _prune_node(command, node)


def _sculpt_nodes(node):
    from ..operators import deformers_205a
    out = [(ob, md) for ob in bpy.data.objects for md in getattr(ob, "modifiers", ())
           if md.name == node and deformers_205a.kind_of(md) == "sculpt"]
    if not out:
        raise RuntimeError(f"sculpt: No sculpt node named {node}")
    return out


def sculpt(*args, **kwargs):
    """``sculpt``; ``-e`` changes a sculpt node (or prunes it); ``-n`` names the stretch origin after the node."""
    from ..operators import deformers_205a, wire_deformer
    if not kwargs.get("edit", kwargs.get("e")):
        out = _BASE["sculpt"](*args, **kwargs)
        want = f"{out[0]}StretchOrigin"
        origin = bpy.data.objects.get(out[2])
        if origin is not None and out[2] != want and bpy.data.objects.get(want) is None:
            origin.name = want
            out = [out[0], out[1], origin.name]
        return out
    f = _Flags("sculpt", kwargs)
    f.get("edit", "e")
    prune = f.get("prune", "pr", False)
    values = {}
    for long, short, socket, conv in (
            ("dropoffDistance", "dds", "Dropoff Distance", float),
            ("maxDisplacement", "mxd", "Maximum Displacement", float),
            ("envelope", "en", "Envelope", float),
            ("mode", "m", "Mode", lambda v: deformers_205a.SCULPT_MODES.index(str(v).capitalize())),
            ("insideMode", "im", "Inside Mode", lambda v: deformers_205a.INSIDE_MODES.index(str(v).capitalize())),
            ("dropoffType", "dt", "Dropoff Type", lambda v: deformers_205a.DROPOFF_TYPES.index(str(v).capitalize()))):
        v = f.get(long, short)
        if v is not None:
            try:
                values[socket] = conv(v)
            except ValueError:
                raise RuntimeError(f"sculpt: -{long} {v} is not a valid value") from None
    f.done()
    names = [str(n) for n in _flatten(args)]
    if len(names) != 1:
        raise RuntimeError("sculpt: name the sculpt node")
    pairs = _sculpt_nodes(names[0])
    if prune:
        _prune("sculpt", names[0])
    for _ob, md in pairs:
        for socket, v in values.items():
            wire_deformer.set_(md, socket, v)
    _shim._view_layer()
    return None


def wire(*args, **kwargs):
    """``wire``; ``-e -prune`` (Deform > Prune Membership > Wire), ``-e -dropoffDistance index value`` /
    ``-e -envelope``; the other edits go on to the wire registered before."""
    from ..operators import wire_deformer
    edit = kwargs.get("edit", kwargs.get("e"))
    keys = set(kwargs) - {"edit", "e"}
    if not edit or not keys or not keys <= {"prune", "pr", "dropoffDistance", "dds", "envelope", "en"}:
        return _BASE["wire"](*args, **kwargs)
    f = _Flags("wire", kwargs)
    f.get("edit", "e")
    prune = f.get("prune", "pr", False)
    dds = f.get("dropoffDistance", "dds")
    env = f.get("envelope", "en")
    f.done()
    names = [str(n) for n in _flatten(args)]
    if len(names) != 1:
        raise RuntimeError("wire: name the wire node")
    from .cmds_r9def_ops import _node_wires
    pairs = _node_wires(names[0])
    if not pairs:
        raise RuntimeError(f"wire: No wire deformer named {names[0]}")
    if prune:
        _prune("wire", names[0])
    for i, (_ob, md) in enumerate(pairs):
        if dds is not None:
            d = list(_flatten([dds]))
            index = int(d[0]) if len(d) > 1 else 0
            if index == i:
                wire_deformer.set_(md, "Dropoff Distance", float(d[-1]))
        if env is not None:
            wire_deformer.set_(md, "Envelope", float(env))
    _shim._view_layer()
    return None


# --- Alembic ----------------------------------------------------------------------------------------------------------

class StartupCamerasWritten:
    """Context manager for Export All to Alembic: Maya's startup cameras are in the file (Maya's AbcExport writes
    every root, persp / top / front / side too, parity 2062). A scene without them gets them for the export; they are
    shown while it runs (Maya's file keeps them visible), then hidden again (or removed)."""

    def __init__(self, scene, view_layer):
        self.scene, self.view_layer = scene, view_layer
        self.made, self.hidden = [], []

    def __enter__(self):
        from ..operators import startup_cameras
        cams = startup_cameras.cameras(self.scene)
        if not cams:
            self.made = cams = startup_cameras.ensure(self.scene, self.view_layer)
        for ob in cams:
            self.hidden.append((ob, ob.hide_viewport, ob.hide_render, ob.data.type))
            ob.hide_viewport = ob.hide_render = False     # Blender's writer leaves out what doesn't render
            # and orthographic cameras: Maya's file has perspective ones (no ortho in Alembic)
            ob.data.type = 'PERSP'
        return self

    def __exit__(self, *exc):
        for ob, viewport, render, kind in self.hidden:
            if ob not in self.made:
                ob.hide_viewport, ob.hide_render, ob.data.type = viewport, render, kind
        for ob in self.made:
            data = ob.data
            bpy.data.objects.remove(ob)
            if data is not None and data.users == 0:
                bpy.data.cameras.remove(data)
        return False


def _single_axis_orders(path):
    """{Xform name: Maya rotate order} for the file's one-matrix Xforms (Blender's writer) that turn about X or Y
    only: Maya's AbcExport writes only the rotate ops of non-zero channels, so AbcImport reads such a transform in the
    order ending in that axis (rotateX alone: yzx, rotateY alone: zxy; the startup cameras top / side, parity 2062).
    ``file_io_abc.maya_xform_ops`` then writes them in that order (same matrix)."""
    import math as _math
    from ..operators import file_io_abc
    try:
        a = file_io_abc.Archive(path)
    except (OSError, ValueError, IndexError):
        return {}
    out = {}

    def walk(ob):
        for c in ob["children"]:
            props = c["props"].get(".xform", {}).get("props", {}) if "Xform" in c["md"] else {}
            ops_p, vals_p = props.get(".ops"), props.get(".vals")
            if ops_p is not None and vals_p is not None and ops_p.get("type") == 1 and vals_p.get("type") == 1 \
                    and vals_p.get("n", 1) <= 1 and a.scalar(ops_p) == [0x30]:
                got = file_io_abc._decompose(a.scalar(vals_p), "xyz", None)
                if got is not None:
                    moving = [i for i, v in enumerate(got[1]) if abs(_math.degrees(v)) > 1e-4]   # float noise
                    if moving in ([0], [1]):
                        out[c["name"]] = ("yzx", "zxy")[moving[0]]
            walk(c)
    walk(a.top)
    return out


def _maya_rotate_ops(job):
    """After a kit Alembic export: the single-axis transforms get Maya's rotate order (``_single_axis_orders``)."""
    from ..operators import file_io_abc
    from .cmds_cache_ops import _job_tokens
    toks = _job_tokens(job)
    if "-worldSpace" in toks or "-ws" in toks:
        return                  # Maya writes world-space transforms as matrices: AbcImport reads xyz (parity 769)
    path = next((toks[i + 1] for i, t in enumerate(toks[:-1]) if t in ("-file", "-f")), None)
    if not path:
        return
    path = bpy.path.abspath(path)
    orders = _single_axis_orders(path)
    if orders:
        file_io_abc.maya_xform_ops(path, orders)


def _job_text(kwargs):
    job = kwargs.get("jobArg", kwargs.get("j"))
    return job if isinstance(job, str) else None


class _TransformsOnly:
    """Export Selection to Alembic: each selected object stands in the file as an Empty of its name and transform
    (Maya's -sl writes the selected nodes: a transform without its shape)."""

    def __init__(self, obs):
        self.obs = obs
        self.saved, self.empties = [], []

    def __enter__(self):
        picked = set(self.obs)
        stand = {}
        for ob in self.obs:
            name = ob.name
            ob.name = name + "__allset_abc_sl"
            self.saved.append((ob, name))
            e = bpy.data.objects.new(name, None)
            e.empty_display_size = 0.01
            for coll in ob.users_collection:
                coll.objects.link(e)
            stand[ob] = e
            self.empties.append(e)
        for ob, e in stand.items():
            parent = next((p for p in _ancestors(ob) if p in picked), None)
            e.parent = stand.get(parent)
            e.matrix_world = ob.matrix_world.copy()
            e.rotation_mode = ob.rotation_mode
            ad = ob.animation_data
            if ad is not None and ad.action is not None and e.parent is None and ob.parent is None:
                e.animation_data_create().action = ad.action
                slot = getattr(ad, "action_slot", None)
                if slot is not None and hasattr(e.animation_data, "action_slot"):
                    e.animation_data.action_slot = slot
        bpy.context.view_layer.update()
        return [e.name for e in self.empties if e.parent is None]

    def __exit__(self, *exc):
        for e in self.empties:
            bpy.data.objects.remove(e)
        for ob, name in self.saved:
            ob.name = name
        bpy.context.view_layer.update()
        return False


def _ancestors(ob):
    p = ob.parent
    while p is not None:
        yield p
        p = p.parent


def AbcExport(*args, **kwargs):
    """``AbcExport``; ``-sl`` without ``-root``: the selected transforms only (no shapes), like Maya."""
    job = _job_text(kwargs)
    if job is None:
        return _BASE["AbcExport"](*args, **kwargs)
    from .cmds_cache_ops import _job_tokens
    tokens = _job_tokens(job)
    if not ({"-sl", "-selection"} & set(tokens)) or {"-root", "-rt"} & set(tokens):
        out = _BASE["AbcExport"](*args, **kwargs)
        _maya_rotate_ops(job)
        return out
    sel = list(_shim._selection())
    if not sel:
        raise RuntimeError("AbcExport: -sl with nothing selected")
    rest = [t for t in tokens if t not in ("-sl", "-selection")]
    with _TransformsOnly(sel) as roots:
        for r in roots:
            rest += ["-root", r]
        kw = {k: v for k, v in kwargs.items() if k not in ("j", "jobArg")}
        kw["jobArg"] = " ".join('"%s"' % t if " " in t else t for t in rest)
        out = _BASE["AbcExport"](*args, **kw)
        _maya_rotate_ops(kw["jobArg"])
    _shim._select_only([o for o in sel if o.name in bpy.data.objects])
    return out


def AbcImport(*args, **kwargs):
    """``AbcImport``; an imported persp / top / front / side is numbered (persp1) like Maya, whose startup cameras
    keep their names."""
    from ..operators import naming, startup_cameras
    before = set(bpy.data.objects)
    out = _BASE["AbcImport"](*args, **kwargs)
    new = [o for o in bpy.data.objects if o not in before and not startup_cameras.is_startup(o)]
    for ob in new:
        base = ob.name.split(".", 1)[0]
        if base in _shim.DEFAULT_CAMERAS:
            taken = {o.name for o in bpy.data.objects if o is not ob} | set(_shim.DEFAULT_CAMERAS)
            ob.name = f"{base}{naming.next_number(base, taken)}"
    return out


# --- Trax clip -copy / -paste -----------------------------------------------------------------------------------------

_CLIPBOARD = []       # [(source action name, start of the copied instance)] of the last clip -copy


def clip(*args, **kwargs):
    """``clip``; ``-copy`` (with ``-name``: the clips, else the Trax selection) and ``-paste`` (``-startTime``)."""
    copy = kwargs.get("copy", kwargs.get("c"))
    paste = kwargs.get("paste", kwargs.get("p"))
    if not (copy or paste):
        return _BASE["clip"](*args, **kwargs)
    from ..operators import trax_clips as tc
    from ..operators import character_sets as cs
    f = _Flags("clip", kwargs)
    f.get("copy", "c")
    f.get("paste", "p")
    names = f.get("name", "n")
    start = f.get("startTime", "s")
    f.get("character", "ch", False)
    f.done()
    scene = bpy.context.scene
    chars = [str(n) for n in _flatten(args)]
    for n in chars:
        if cs.find(scene, n) is None:
            raise RuntimeError(f"clip: No character named '{n}'")
    if copy:
        wanted = [str(n) for n in _flatten([names])] if names is not None else tc.selected_instances(scene)
        board = []
        for n in wanted:
            rows = tc.instances(scene, n)
            if not rows:
                raise RuntimeError(f"clip: No clip named '{n}'")
            board.append((rows[0][2].action.name, min(st.frame_start for _o, _t, st in rows)))
        if not board:
            raise RuntimeError("clip: no clip to copy")
        _CLIPBOARD[:] = board
        return None
    if not _CLIPBOARD:
        raise RuntimeError("clip: the clipboard is empty (clip -copy first)")
    at = float(start) if start is not None else float(scene.frame_current)
    first = min(t for _a, t in _CLIPBOARD)
    made = []
    for act_name, t in _CLIPBOARD:
        act = bpy.data.actions.get(act_name)
        if act is None or not tc.is_source(act):
            continue
        new = tc.insert_instance(scene, act, at + (t - first))
        if new is not None:
            made.append(new)
    bpy.context.view_layer.update()
    return made or None


# --- blendShapeDuplicateTarget ----------------------------------------------------------------------------------------

def blendShapeDuplicateTarget(*args):
    """MEL ``blendShapeDuplicateTarget bs1 0``: see the module notes. Returns the new target's name."""
    from .cmds_deform_ops import _bs_block
    from ..ui import shape_editor
    if len(args) != 2:
        raise RuntimeError("blendShapeDuplicateTarget: give the blendShape node and the target index")
    node, index = str(args[0]), int(args[1])
    key, src = _bs_block(node, f"weight[{index}]")
    if key is None or src is None:
        raise RuntimeError(f"blendShapeDuplicateTarget: {node} has no target {index}")
    ob = shape_editor.owner(key)
    name = shape_editor.add_target_name(key, ob)
    live = bpy.data.objects.get(src.name) is not None and bpy.data.objects[src.name] is not ob
    with shape_editor._object_mode(ob):
        kb = ob.shape_key_add(name=name, from_mix=False)
        coords = shape_editor._coords((key.reference_key if live else src).data)
        shape_editor._write(kb.data, coords)
        kb.value = 1.0
        kb.slider_min, kb.slider_max = src.slider_min, src.slider_max
        kb.vertex_group = src.vertex_group
    _shim._view_layer()
    return kb.name


def getAttr(*args, **kwargs):
    """``getAttr``; ``<blendShape>.weight -multiIndices`` (``-mi``): the target weight indices (0 .. n-1)."""
    mi = kwargs.get("multiIndices", kwargs.get("mi"))
    if mi and len(args) == 1 and isinstance(args[0], str) and set(kwargs) <= {"multiIndices", "mi"}:
        node, _dot, attr = args[0].partition(".")
        if attr in ("weight", "w"):
            from .cmds_deform_ops import _bs_block, _targets_of
            key, _kb = _bs_block(node, "weight[0]")
            if key is not None:
                return list(range(len(_targets_of(key)))) or None
    return _BASE["getAttr"](*args, **kwargs)
