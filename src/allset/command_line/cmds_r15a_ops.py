# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 15a: Paint Effects strokes, brushes, line modifiers and toon outlines
(parity scenarios 2618-2623, 2647-2665; values from Maya 2027.3). Maya's nodes are kept like the kit's other Maya
nodes without a Blender counterpart (cmds_r11b_ops.py / cmds_r14b_ops.py): a stroke, line modifier or pfxToon is an
Empty named and typed like Maya's transform and shape (``strokeN`` / ``strokeShapeN``, ``lineModifierN`` /
``lineModifierShapeN``, ``pfxToonN`` / ``pfxToonShapeN``), a brush is a data node (``ls -type brush``). Their
connections are kept as names, so ``listConnections`` (also ``-type``, ``-shapes``, ``-plugs``, ``node.attr``),
``getAttr`` / ``setAttr``, ``ls``, ``select`` and ``delete`` see them like Maya's. Nothing is drawn or rendered:
Blender has no Paint Effects renderer, so tubes, leaves and toon lines are not grown.

- Generate > Curve Utilities > Attach Brush to Curves (AttachBrushToCurves): one stroke per selected NURBS curve,
  its ``pathCurve[0].curve`` fed by the curve's ``worldSpace[0]``; the brush is a copy of the template brush
  ``defaultBrush`` (``defaultBrushN``; strokes made while the template is unchanged share it, like Maya's), its
  ``time`` fed by ``time1``. The new strokes are selected.
- Apply Settings to Selected Strokes / Last Stroke, Get Settings from Selected Stroke, Reset Template Brush, Share
  One Brush (the last selected stroke's brush), Remove Brush Sharing (each further stroke on a shared brush gets its
  own copy), Flip Tube Direction (the stroke's ``opposite``), Make Collide (strokes, then meshes:
  ``collisionObject[i]``), Set Stroke Control Curves (a stroke, then curves: ``controlCurve[i]``).
- Create Modifier (CreateLineModifier: ``lineModifierN`` for the selected strokes / toon outlines, its shape
  selected; nothing without one), Set Modifier Fill Object (a line modifier, then a mesh: ``inputMesh``).
- Brush Animation > Make Brush Spring (``expressionN`` feeding three brush attributes), Loop Brush Animation and
  Bake Spring Animation (no new nodes or connections, as Maya 2027.3 leaves a brush without keys: parity 2655,
  2657; a baked spring's expression goes, its values stay: no simulation).
- Curve Utilities > Simplify Stroke Path Curves (the selection is cleared, as Maya's; a 4-CV path stays as it is),
  Transfer All Strokes to new Object and Make Pressure Curve (strokes on curves, not painted on a surface, have no
  surface or pressure data: nothing changes, as in Maya, parity 2660 / 2661).
- Toon > Assign Outline > Add New Toon Outline (AssignNewPfxToon: ``pfxToonN``, ``inputSurface[i].surface`` from
  each selected mesh's ``outMesh``, its shape selected), Remove Current Toon Outlines (the selected meshes leave the
  outline; the pfxToon node stays like Maya's), Convert Toon To Polygons (ConvertPaintEffectsToPoly:
  ``MeshGroup`` / ``Main`` / ``MainShape`` selected; the line tubes Maya's renderer builds are not made, the mesh is
  empty).
- Display > Hide / Show > Strokes (the selection is cleared, as GUI Maya does), Stroke Path Curves, Stroke Control
  Curves; Select > All by Type > Strokes and Edit > Delete All by Type > Strokes (wrapping cmds_cov15_ops.py).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["getAttr", "setAttr", "listConnections", "delete"]
_RUNTIME = ["AttachBrushToCurves", "ApplySettingsToSelectedStroke", "ApplySettingsToLastStroke",
            "GetSettingsFromSelectedStroke", "ResetTemplateBrush", "ShareOneBrush", "RemoveBrushSharing",
            "PfxFlipTubeDir", "PfxMakeCollide", "SetStrokeControlCurves", "CreateLineModifier",
            "PfxSetLineModifierObject", "LoopBrushAnimation", "MakeBrushSpring", "BakeSpringAnimation",
            "SimplifyStrokePathCurves", "PfxBrushTransfer", "MakePressureCurve", "AssignNewPfxToon",
            "RemoveNewPfxToon", "ConvertPaintEffectsToPoly", "HideStrokes", "ShowStrokes", "HideStrokePathCurves",
            "ShowStrokePathCurves", "HideStrokeControlCurves", "ShowStrokeControlCurves", "SelectAllStrokes",
            "DeleteAllStrokes"]
__all__ = _WRAPPED + _RUNTIME
MEL_PROCS = ()

_BASE = {}
KIND = "allset_pfx_kind"             # object: "stroke" / "lineModifier" / "pfxToon"
PATHS = "allset_pfx_paths"           # stroke: its path curves' object names (pathCurve[i])
CONTROLS = "allset_pfx_controls"     # stroke: its control curves' object names (controlCurve[i])
COLLIDE = "allset_pfx_collide"       # stroke: its collision meshes' object names (collisionObject[i])
MODIFIERS = "allset_pfx_modifiers"   # stroke / pfxToon: its line modifiers' object names (lineModifier[i])
BRUSH = "allset_pfx_brush"           # stroke: its brush node's name
SURFACES = "allset_pfx_surfaces"     # pfxToon: its meshes' object names (inputSurface[i])
FILL = "allset_pfx_fill"             # lineModifier: its fill mesh's object name (inputMesh)
ORDER = "allset_pfx_order"           # stroke: creation index (Apply Settings to Last Stroke)
SHARED = "allset_pfx_shared"         # scene: the brush the last Attach Brush to Curves made from the template
TEMPLATE = "defaultBrush"            # Maya's template brush node
SPRING_ATTRS = 3                     # Make Brush Spring: the brush attributes its expression feeds (parity 2656)

# Maya 2027.3 node defaults (Maya node reference; brushWidth 0.05 and tubeDirection 0 also parity 2649 / 2650)
BRUSH_DEFAULTS = {"brushType": 0, "brushWidth": 0.05, "globalScale": 1.0, "tubes": False, "tubeCompletion": True,
                  "tubeDirection": 0, "gravity": 0.0, "momentum": 1.0, "forwardTwist": False, "pathFollow": 0.0,
                  "pathAttract": 0.0, "curveFollow": 0.0, "curveAttract": 0.0, "curveMaxDist": 0.0,
                  "simplifyMethod": 0, "surfaceCollide": False}
STROKE_DEFAULTS = {"minClip": 0.0, "maxClip": 1.0, "sampleDensity": 1.0, "smoothing": 0.0, "opposite": False,
                   "useNormal": False}
MODIFIER_DEFAULTS = {"shape": 0, "widthScale": 5.0, "widthOffset": 0.0, "tubeScale": 1.0, "force": 0.0,
                     "displacement": 0.0, "surfaceOffset": 0.0, "noiseFrequency": 0.2, "modifyColor": False,
                     "occupyGridResolution": 50}
TOON_DEFAULTS = {"lineWidth": 0.1, "profileLines": 1}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _r11b():
    from . import cmds_r11b_ops
    return cmds_r11b_ops


def _r14b():
    from . import cmds_r14b_ops
    return cmds_r14b_ops


# --- objects / data nodes --------------------------------------------------------------------------------------------

def _kind(ob):
    k = ob.get(KIND) if ob is not None else None
    return k if isinstance(k, str) else None


def _names(ob, key):
    v = ob.get(key) if ob is not None else None
    return [str(n) for n in v] if v is not None and not isinstance(v, str) else []


def _objs(ob, key):
    return [o for o in (bpy.data.objects.get(n) for n in _names(ob, key)) if o is not None]


def _add_name(ob, key, other):
    names = _names(ob, key)
    if other.name not in names:
        ob[key] = names + [other.name]


def _of_kind(kind):
    return sorted((o for o in bpy.context.scene.objects if _kind(o) == kind), key=lambda o: o.name)


def _new(kind, attrs):
    ob = _r14b()._numbered_empty(kind, kind, size=0.1)
    ob[KIND] = kind
    _r14b()._set_attrs(ob, dict(attrs))
    return ob


def _ordered_selection():
    return _r14b()._maya_selection_order(_shim._selection())


def _brush_rec(name):
    return _r11b()._nodes().get(str(name).rsplit("|", 1)[-1]) if name else None


def _is_brush(name):
    rec = _brush_rec(name)
    return rec is not None and rec.get("type") == "brush"


def _brush_attrs(name):
    rec = _brush_rec(name)
    if rec is None:
        return {}
    v = rec.get("attrs")
    v = v.to_dict() if hasattr(v, "to_dict") else dict(v or {})
    return dict(BRUSH_DEFAULTS, **v)


def _set_brush_attrs(name, values):
    rec = _brush_rec(name)
    if rec is not None:
        rec["attrs"] = dict(_brush_attrs(name), **values)


def _brush_springs(name):
    rec = _brush_rec(name)
    return [str(s) for s in rec.get("springs", ())] if rec is not None else []


def _template():
    """Paint Effects' template brush ``defaultBrush`` (made on first use)."""
    if not _is_brush(TEMPLATE):
        _r11b()._new_data_node("brush", TEMPLATE)
        _set_brush_attrs(TEMPLATE, {})
    return TEMPLATE


def _copy_brush(source):
    """A new brush node with ``source``'s attributes, named after it (defaultBrush -> defaultBrush1)."""
    from ..operators import naming
    name = _r11b()._next(naming.base_name(source) or "brush")
    _r11b()._new_data_node("brush", name)
    _set_brush_attrs(name, _brush_attrs(source))
    return name


def _strokes_of_brush(name):
    return [o for o in _of_kind("stroke") if o.get(BRUSH) == name]


def _selected_strokes():
    return [o for o in _ordered_selection() if _kind(o) == "stroke"]


def _need_strokes(cmd):
    strokes = _selected_strokes()
    if not strokes:
        raise RuntimeError(f"{cmd}: select one or more Paint Effects strokes")
    return strokes


def _is_curve(ob):
    return ob is not None and _shim.shape_type(ob) == "nurbsCurve"


def _is_mesh(ob):
    return ob is not None and ob.type == 'MESH'


# --- Paint Effects: strokes and brushes -------------------------------------------------------------------------------

def AttachBrushToCurves(*args, **kwargs):
    """Generate > Curve Utilities > Attach Brush to Curves: a stroke along each selected NURBS curve with the
    template brush's settings; the strokes are selected."""
    _runtime("AttachBrushToCurves", args, kwargs)
    _r11b()._object_mode()
    curves = [o for o in _ordered_selection() if _is_curve(o) and _kind(o) is None]
    if not curves:
        raise RuntimeError("AttachBrushToCurves: select one or more NURBS curves")
    template = _template()
    scene = bpy.context.scene
    shared = scene.get(SHARED)
    if not (isinstance(shared, str) and _is_brush(shared) and _brush_attrs(shared) == _brush_attrs(template)):
        shared = _copy_brush(template)
        scene[SHARED] = shared
    order = max((int(o.get(ORDER, 0)) for o in _of_kind("stroke")), default=0)
    made = []
    for curve in curves:
        order += 1
        st = _new("stroke", STROKE_DEFAULTS)
        st[PATHS] = [curve.name]
        st[BRUSH] = shared
        st[ORDER] = order
        made.append(st)
    _shim._view_layer()
    _r14b()._select([o.name for o in made])
    return None


def _apply_template(strokes):
    template = _template()
    for st in strokes:
        if _is_brush(st.get(BRUSH)):
            _set_brush_attrs(st[BRUSH], _brush_attrs(template))


def ApplySettingsToSelectedStroke(*args, **kwargs):
    """Generate > Apply Settings to Selected Strokes: the template brush's settings go to their brushes."""
    _runtime("ApplySettingsToSelectedStroke", args, kwargs)
    _apply_template(_need_strokes("ApplySettingsToSelectedStroke"))


def ApplySettingsToLastStroke(*args, **kwargs):
    """Generate > Apply Settings to Last Stroke: the template brush's settings go to the newest stroke's brush."""
    _runtime("ApplySettingsToLastStroke", args, kwargs)
    strokes = _of_kind("stroke")
    if not strokes:
        raise RuntimeError("ApplySettingsToLastStroke: there is no stroke")
    _apply_template([max(strokes, key=lambda o: int(o.get(ORDER, 0)))])


def GetSettingsFromSelectedStroke(*args, **kwargs):
    """Generate > Get Settings from Selected Stroke: the (last) selected stroke's brush settings become the
    template brush's."""
    _runtime("GetSettingsFromSelectedStroke", args, kwargs)
    st = _need_strokes("GetSettingsFromSelectedStroke")[-1]
    if _is_brush(st.get(BRUSH)):
        _set_brush_attrs(_template(), _brush_attrs(st[BRUSH]))


def ResetTemplateBrush(*args, **kwargs):
    """Generate > Reset Template Brush: the template brush goes back to its defaults."""
    _runtime("ResetTemplateBrush", args, kwargs)
    rec = _brush_rec(_template())
    rec["attrs"] = dict(BRUSH_DEFAULTS)


def ShareOneBrush(*args, **kwargs):
    """Generate > Share One Brush: the selected strokes all use the last selected stroke's brush."""
    _runtime("ShareOneBrush", args, kwargs)
    strokes = _need_strokes("ShareOneBrush")
    brush = strokes[-1].get(BRUSH)
    for st in strokes:
        st[BRUSH] = brush


def RemoveBrushSharing(*args, **kwargs):
    """Generate > Remove Brush Sharing: of the selected strokes sharing a brush, each one after the first gets its
    own copy of that brush."""
    _runtime("RemoveBrushSharing", args, kwargs)
    for st in _need_strokes("RemoveBrushSharing"):
        brush = st.get(BRUSH)
        if not _is_brush(brush):
            continue
        users = sorted(_strokes_of_brush(brush), key=lambda o: int(o.get(ORDER, 0)))
        if len(users) > 1 and users[0] is not st:
            st[BRUSH] = _copy_brush(brush)
    bpy.context.scene.pop(SHARED, None)


def PfxFlipTubeDir(*args, **kwargs):
    """Generate > Flip Tube Direction: the selected strokes' tubes grow the other way (the stroke's ``opposite``;
    the brush's ``tubeDirection`` stays, parity 2649)."""
    _runtime("PfxFlipTubeDir", args, kwargs)
    for st in _need_strokes("PfxFlipTubeDir"):
        _r14b()._set_attrs(st, {"opposite": not _r14b()._attrs(st).get("opposite", False)})


def PfxMakeCollide(*args, **kwargs):
    """Generate > Make Collide: the selected strokes collide with the selected meshes (``collisionObject[i]`` from
    each mesh's ``worldMesh[0]``; the brushes' ``surfaceCollide`` on)."""
    _runtime("PfxMakeCollide", args, kwargs)
    sel = _ordered_selection()
    strokes = [o for o in sel if _kind(o) == "stroke"]
    meshes = [o for o in sel if _is_mesh(o)]
    if not strokes or not meshes:
        raise RuntimeError("PfxMakeCollide: select strokes, then the polygon objects to collide with")
    for st in strokes:
        for m in meshes:
            _add_name(st, COLLIDE, m)
        if _is_brush(st.get(BRUSH)):
            _set_brush_attrs(st[BRUSH], {"surfaceCollide": True})


def SetStrokeControlCurves(*args, **kwargs):
    """Generate > Curve Utilities > Set Stroke Control Curves: a stroke, then curves that become its control curves
    (``controlCurve[i]`` from each curve's ``worldSpace[0]``)."""
    _runtime("SetStrokeControlCurves", args, kwargs)
    sel = _ordered_selection()
    strokes = [o for o in sel if _kind(o) == "stroke"]
    curves = [o for o in sel if _is_curve(o) and _kind(o) is None]
    if not strokes or not curves:
        raise RuntimeError("SetStrokeControlCurves: select a stroke, then its control curves")
    for c in curves:
        _add_name(strokes[0], CONTROLS, c)


def CreateLineModifier(*args, **kwargs):
    """Generate / Toon > Create Modifier: ``lineModifierN`` acting on the selected strokes and toon outlines, its
    shape selected; with none selected nothing is made (Maya 2027.3, parity 2662)."""
    _runtime("CreateLineModifier", args, kwargs)
    targets = [o for o in _ordered_selection() if _kind(o) in ("stroke", "pfxToon")]
    if not targets:
        print("# Warning: CreateLineModifier: select strokes or toon outlines to modify")
        return None
    _r11b()._object_mode()
    lm = _new("lineModifier", MODIFIER_DEFAULTS)
    lm.empty_display_type = 'SPHERE'
    for t in targets:
        _add_name(t, MODIFIERS, lm)
    _shim._view_layer()
    _r14b()._select([_shim.shape_of(lm)])
    return None


def PfxSetLineModifierObject(*args, **kwargs):
    """Generate / Toon > Set Modifier Fill Object: a line modifier, then a mesh that fills it (``inputMesh`` from
    the mesh's ``worldMesh[0]``)."""
    _runtime("PfxSetLineModifierObject", args, kwargs)
    sel = _ordered_selection()
    mods = [o for o in sel if _kind(o) == "lineModifier"]
    meshes = [o for o in sel if _is_mesh(o)]
    if not mods or not meshes:
        raise RuntimeError("PfxSetLineModifierObject: select a line modifier, then a polygon object")
    for lm in mods:
        lm[FILL] = meshes[-1].name


def _selected_brushes(cmd):
    out = []
    for st in _need_strokes(cmd):
        b = st.get(BRUSH)
        if _is_brush(b) and b not in out:
            out.append(b)
    return out


def LoopBrushAnimation(*args, **kwargs):
    """Generate > Brush Animation > Loop Brush Animation (default options): Maya 2027.3 adds no node or connection
    to the selected strokes' brushes (parity 2655), nor does the kit."""
    _runtime("LoopBrushAnimation", args, kwargs)
    _selected_brushes("LoopBrushAnimation")


def MakeBrushSpring(*args, **kwargs):
    """Generate > Brush Animation > Make Brush Spring (default options): an ``expressionN`` feeding three
    attributes of each selected stroke's brush (no spring is simulated: the brush keeps its values)."""
    _runtime("MakeBrushSpring", args, kwargs)
    from . import cmds_anim_ops
    for b in _selected_brushes("MakeBrushSpring"):
        if _brush_springs(b):
            continue
        name = cmds_anim_ops._expr_name(None)
        cmds_anim_ops._registry(create=True)[name] = {"s": f"// brush spring of {b}", "o": "", "drivers": []}
        _brush_rec(b)["springs"] = [name]


def BakeSpringAnimation(*args, **kwargs):
    """Generate > Brush Animation > Bake Spring Animation (default options): a brush spring's expression goes, the
    brush keeps its values (no simulation); a brush without a spring is left as it is (parity 2657)."""
    _runtime("BakeSpringAnimation", args, kwargs)
    from . import cmds_anim_ops
    for b in _selected_brushes("BakeSpringAnimation"):
        for name in _brush_springs(b):
            cmds_anim_ops._registry().pop(name, None)
        rec = _brush_rec(b)
        if "springs" in rec:
            del rec["springs"]


def SimplifyStrokePathCurves(*args, **kwargs):
    """Generate > Curve Utilities > Simplify Stroke Path Curves: the selection is cleared like Maya's (parity
    2658); a path curve of 4 CVs is already as simple as Maya makes it and stays."""
    _runtime("SimplifyStrokePathCurves", args, kwargs)
    _need_strokes("SimplifyStrokePathCurves")
    _shim.select(clear=True)


def PfxBrushTransfer(*args, **kwargs):
    """Generate > Curve Utilities > Transfer All Strokes to new Object: strokes, then the new surface. The kit's
    strokes run on curves, not painted on a surface, so like Maya's (parity 2660) nothing moves."""
    _runtime("PfxBrushTransfer", args, kwargs)
    sel = _ordered_selection()
    if not any(_kind(o) == "stroke" for o in sel) or not any(_is_mesh(o) or _shim.shape_type(o) == "nurbsSurface"
                                                             for o in sel):
        raise RuntimeError("PfxBrushTransfer: select strokes, then the object to transfer them to")


def MakePressureCurve(*args, **kwargs):
    """Generate > Curve Utilities > Make Pressure Curve (default options): a stroke on a curve has no pen pressure
    data, so like Maya (parity 2661) no curve is made."""
    _runtime("MakePressureCurve", args, kwargs)
    _need_strokes("MakePressureCurve")


# --- Toon ---------------------------------------------------------------------------------------------------------------

def AssignNewPfxToon(*args, **kwargs):
    """Toon > Assign Outline > Add New Toon Outline: ``pfxToonN`` outlining the selected meshes
    (``inputSurface[i]``), its shape selected."""
    _runtime("AssignNewPfxToon", args, kwargs)
    _r11b()._object_mode()
    meshes = [o for o in _ordered_selection() if _is_mesh(o)]
    if not meshes:
        raise RuntimeError("AssignNewPfxToon: select one or more polygon objects")
    toon = _new("pfxToon", TOON_DEFAULTS)
    toon[SURFACES] = [m.name for m in meshes]
    _shim._view_layer()
    _r14b()._select([_shim.shape_of(toon)])
    return None


def RemoveNewPfxToon(*args, **kwargs):
    """Toon > Assign Outline > Remove Current Toon Outlines: the selected meshes leave their toon outlines (the
    pfxToon nodes stay, like Maya's: parity 2664)."""
    _runtime("RemoveNewPfxToon", args, kwargs)
    gone = {o.name for o in _ordered_selection() if _is_mesh(o)}
    for toon in _of_kind("pfxToon"):
        toon[SURFACES] = [n for n in _names(toon, SURFACES) if n not in gone]


def ConvertPaintEffectsToPoly(*args, **kwargs):
    """Toon > Convert Toon To Polygons (Modify > Convert > Paint Effects to Polygons) of selected toon outlines:
    ``MeshGroup`` holding ``Main`` / ``MainShape`` (selected). The line tubes are grown by Maya's Paint Effects
    renderer, which Blender doesn't have: the mesh is left empty."""
    _runtime("ConvertPaintEffectsToPoly", args, kwargs)
    _r11b()._object_mode()
    sel = _ordered_selection()
    if any(_kind(o) == "stroke" for o in sel):
        raise RuntimeError("ConvertPaintEffectsToPoly: stroke tubes need Maya's Paint Effects renderer")
    toons = [o for o in sel if _kind(o) == "pfxToon"]
    if not toons:
        raise RuntimeError("ConvertPaintEffectsToPoly: select a toon outline")
    r14b = _r14b()
    group = r14b._empty(_r11b()._unique("MeshGroup"))
    name = _r11b()._unique("Main")
    me = bpy.data.meshes.new(_shim.shape_name_for(name))
    main = bpy.data.objects.new(name, me)
    r14b._link(main, group)
    _shim._view_layer()
    r14b._select([_shim.shape_of(main)])
    return None


# --- Display > Hide / Show -----------------------------------------------------------------------------------------------

def _visibility(objs, value):
    for o in objs:
        _shim.setAttr(f"{o.name}.visibility", bool(value))


def _path_curves():
    out = []
    for st in _of_kind("stroke"):
        out += [c for c in _objs(st, PATHS) if c not in out]
    return out


def _control_curves():
    out = []
    for st in _of_kind("stroke"):
        out += [c for c in _objs(st, CONTROLS) if c not in out]
    return out


def HideStrokes(*args, **kwargs):
    """Display > Hide > Hide Geometry > Strokes: every stroke; the selection is cleared (GUI Maya, parity 2618)."""
    _runtime("HideStrokes", args, kwargs)
    _visibility(_of_kind("stroke"), False)
    _shim.select(clear=True)


def ShowStrokes(*args, **kwargs):
    """Display > Show > Show Geometry > Strokes: every stroke; the selection is cleared (GUI Maya, parity 2619)."""
    _runtime("ShowStrokes", args, kwargs)
    _visibility(_of_kind("stroke"), True)
    _shim.select(clear=True)


def HideStrokePathCurves(*args, **kwargs):
    """Display > Hide > Hide Geometry > Stroke Path Curves: every stroke's path curves."""
    _runtime("HideStrokePathCurves", args, kwargs)
    _visibility(_path_curves(), False)


def ShowStrokePathCurves(*args, **kwargs):
    """Display > Show > Show Geometry > Stroke Path Curves: every stroke's path curves."""
    _runtime("ShowStrokePathCurves", args, kwargs)
    _visibility(_path_curves(), True)


def HideStrokeControlCurves(*args, **kwargs):
    """Display > Hide > Hide Geometry > Stroke Control Curves: every stroke's control curves."""
    _runtime("HideStrokeControlCurves", args, kwargs)
    _visibility(_control_curves(), False)


def ShowStrokeControlCurves(*args, **kwargs):
    """Display > Show > Show Geometry > Stroke Control Curves: every stroke's control curves."""
    _runtime("ShowStrokeControlCurves", args, kwargs)
    _visibility(_control_curves(), True)


def SelectAllStrokes(*args, **kwargs):
    """Select > All by Type > Strokes: every stroke's transform (none: the selection is cleared)."""
    _runtime("SelectAllStrokes", args, kwargs)
    _r14b()._select([o.name for o in _of_kind("stroke")])
    return None


def DeleteAllStrokes(*args, **kwargs):
    """Edit > Delete All by Type > Strokes: every stroke (its path curves and brush stay)."""
    _runtime("DeleteAllStrokes", args, kwargs)
    for o in _of_kind("stroke"):
        bpy.data.objects.remove(o)
    _shim._view_layer()
    return None


# --- connections -----------------------------------------------------------------------------------------------------

def _dag(ob):
    """(transform name, shape name, shape type) of a connected DAG object."""
    return ob.name, _shim.shape_of(ob), _shim.shape_type(ob) or "transform"


def _connections(node):
    """Every connection of ``node`` (a stroke / line modifier / pfxToon object, a brush name, or a curve / mesh
    object feeding them): [(own plug, other transform or node, other shape or None, other type, other plug, the
    other side is the source)]."""
    out = []
    if isinstance(node, str):                 # a brush
        out.append(("time", "time1", None, "time", "outTime", True))
        for e in _brush_springs(node):
            out += [(f"spring{i}", e, None, "expression", f"output[{i}]", True) for i in range(SPRING_ATTRS)]
        out += [("outBrush", *_dag(st), "brush", False) for st in _strokes_of_brush(node)]
        return out
    kind = _kind(node)
    if kind == "stroke":
        out += [(f"pathCurve[{i}].curve", *_dag(c), "worldSpace[0]", True) for i, c in enumerate(_objs(node, PATHS))]
        out += [(f"controlCurve[{i}]", *_dag(c), "worldSpace[0]", True) for i, c in enumerate(_objs(node, CONTROLS))]
        out += [(f"collisionObject[{i}]", *_dag(m), "worldMesh[0]", True) for i, m in enumerate(_objs(node, COLLIDE))]
        out += [(f"lineModifier[{i}]", *_dag(m), "outLineModifier", True)
                for i, m in enumerate(_objs(node, MODIFIERS))]
        if _is_brush(node.get(BRUSH)):
            out.append(("brush", node[BRUSH], None, "brush", "outBrush", True))
        return out
    if kind == "pfxToon":
        for i, m in enumerate(_objs(node, SURFACES)):
            out.append((f"inputSurface[{i}].surface", *_dag(m), "outMesh", True))
            out.append((f"inputSurface[{i}].inputWorldMatrix", m.name, None, "transform", "worldMatrix[0]", True))
        out += [(f"lineModifier[{i}]", *_dag(m), "outLineModifier", True)
                for i, m in enumerate(_objs(node, MODIFIERS))]
        return out
    if kind == "lineModifier":
        fill = bpy.data.objects.get(str(node.get(FILL, "")))
        if fill is not None:
            out.append(("inputMesh", *_dag(fill), "worldMesh[0]", True))
        for t in _of_kind("stroke") + _of_kind("pfxToon"):
            names = _names(t, MODIFIERS)
            if node.name in names:
                out.append(("outLineModifier", *_dag(t), f"lineModifier[{names.index(node.name)}]", False))
        return out
    for st in _of_kind("stroke"):            # a curve / mesh feeding strokes
        for key, plug, own in ((PATHS, "pathCurve[{}].curve", "worldSpace[0]"),
                               (CONTROLS, "controlCurve[{}]", "worldSpace[0]"),
                               (COLLIDE, "collisionObject[{}]", "worldMesh[0]")):
            names = _names(st, key)
            if node.name in names:
                out.append((own, *_dag(st), plug.format(names.index(node.name)), False))
    for toon in _of_kind("pfxToon"):
        names = _names(toon, SURFACES)
        if node.name in names:
            i = names.index(node.name)
            out.append(("outMesh", *_dag(toon), f"inputSurface[{i}].surface", False))
            out.append(("worldMatrix[0]", *_dag(toon), f"inputSurface[{i}].inputWorldMatrix", False))
    for lm in _of_kind("lineModifier"):
        if lm.get(FILL) == node.name:
            out.append(("worldMesh[0]", *_dag(lm), "inputMesh", False))
    return out


def _plug_matches(own, attr):
    return attr is None or own == attr or own.startswith(attr + "[") or own.startswith(attr + ".")


def _pfx_target(name):
    """(node, attribute) of a name this module keeps (a stroke / line modifier / pfxToon object, a brush), else
    (None, None)."""
    node, _dot, attr = str(name).partition(".")
    if _is_brush(node):
        return node.rsplit("|", 1)[-1], attr or None
    ob = _r14b()._resolve(node)
    if ob is not None and _kind(ob) is not None:
        return ob, attr or None
    return None, None


_LC_FLAGS = {"source", "s", "destination", "d", "type", "t", "shapes", "sh", "plugs", "p", "skipConversionNodes",
             "scn"}


def listConnections(*args, **kwargs):
    """``listConnections``; also the Paint Effects nodes (strokes, brushes, line modifiers, toon outlines) and the
    curves / meshes connected to them."""
    names = [str(n) for n in _flatten(args)]
    if len(names) != 1 or not set(kwargs) <= _LC_FLAGS:
        return _BASE["listConnections"](*args, **kwargs)
    node, attr = _pfx_target(names[0])
    extra_only = node is None
    if extra_only:
        base, _dot, attr = names[0].partition(".")
        ob = bpy.data.objects.get(base.rsplit("|", 1)[-1])
        if ob is None:
            ob = _r14b()._resolve(base)
        conns = _connections(ob) if ob is not None and (_is_curve(ob) or _is_mesh(ob)) else []
        if not conns:
            return _BASE["listConnections"](*args, **kwargs)
        node, attr = ob, attr or None
    else:
        conns = _connections(node)
    src = kwargs.get("source", kwargs.get("s", True))
    dst = kwargs.get("destination", kwargs.get("d", True))
    typ = kwargs.get("type", kwargs.get("t"))
    shapes = kwargs.get("shapes", kwargs.get("sh", False))
    plugs = kwargs.get("plugs", kwargs.get("p", False))
    out = []
    for own, other, shape, otype, oplug, is_src in conns:
        if not _plug_matches(own, attr) or (is_src and not src) or (not is_src and not dst):
            continue
        if typ and otype != typ:
            continue
        n = shape if shape and (shapes or plugs) else other
        out.append(f"{n}.{oplug}" if plugs else n)
    if extra_only:
        base = _BASE["listConnections"](*args, **kwargs) or []
        out = list(base) + out
    return out or None


# --- attributes / delete ---------------------------------------------------------------------------------------------

def getAttr(*args, **kwargs):
    """``getAttr``; also a brush node's attributes."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and not kwargs:
        node, _dot, attr = names[0].partition(".")
        if attr and _is_brush(node):
            values = _brush_attrs(node)
            if attr in values:
                return values[attr]
            raise ValueError(f"getAttr: the kit keeps no '{attr}' on brush {node}")
    return _BASE["getAttr"](*args, **kwargs)


def setAttr(*args, **kwargs):
    """``setAttr``; also a brush node's attributes."""
    flat = list(_flatten(args))
    if len(flat) == 2 and set(kwargs) <= {"type", "typ"}:
        node, _dot, attr = str(flat[0]).partition(".")
        if attr and _is_brush(node):
            old = _brush_attrs(node).get(attr)
            if old is None:
                raise ValueError(f"setAttr: the kit keeps no '{attr}' on brush {node}")
            v = flat[1]
            v = bool(v) if isinstance(old, bool) else int(v) if isinstance(old, int) else float(v)
            _set_brush_attrs(node, {attr: v})
            return None
    return _BASE["setAttr"](*args, **kwargs)


def delete(*args, **kwargs):
    """``delete``; a deleted brush's springs go with it."""
    names = [str(n) for n in _flatten(args)]
    if not kwargs:
        from . import cmds_anim_ops
        for n in names:
            if _is_brush(n):
                for e in _brush_springs(n):
                    cmds_anim_ops._registry().pop(e, None)
    return _BASE["delete"](*args, **kwargs)
