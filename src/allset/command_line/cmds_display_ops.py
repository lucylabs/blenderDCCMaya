# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: display attributes and commands (Issue #223, #322).

- Drawing Overrides on a transform (``overrideEnabled`` / ``overrideDisplayType`` / ``overrideColor`` /
  ``overrideRGBColors`` / ``overrideColorRGB`` / ``overrideShading`` ...): the colour is the kit's wire colour override
  (``operators/wire_color.py``, the Attribute Editor's Drawing Overrides); display type 1 Template / 2 Reference
  draws the object like a Template / Reference display layer (``ui/display_layers.apply_display``) while enabled.
  A shape keeps its own overrides (``SHAPE_PROP``; Maya's shape and transform are two nodes): its colour shows when
  the transform has none.
- ``template`` = Display > Object Display > Template (``menu_items.TEMPLATE_PROP``: grey wire, not pickable);
  ``toggle -template / -boundingBox / -localAxis``.
- mesh shape display: ``displaySmoothMesh`` (0 off / 1 cage + smooth / 2 smooth) and ``smoothLevel`` are the kit's
  Smooth Mesh Preview (``operators/display.py``: a display-only Subsurf; the shape's own mesh, polyEvaluate and the
  dumped mesh stay the cage like Maya's); ``displayNormal`` / ``normalType`` / ``normalSize`` / ``backfaceCulling`` /
  ``displayBorders`` ... are kept on the object (``SHAPE_PROP``) and set by ``polyOptions``.
- ``hide`` / ``showHidden`` = Display > Hide / Show (``operators/visibility.py``), ``ls -assemblies`` (Maya's
  top-level transforms, the startup cameras first) and ``ls -visible`` (shown, parents included)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from . import cmds_nodes as _nodes

DRAW_PROP = "allset_draw_override"      # object: transform overrides besides the wire colour ones
SHAPE_PROP = "allset_shape_display"     # object: its shape node's overrides and display attributes

# overrides every DAG node has: name -> (kind, default)
_OVERRIDES = {
    "overrideEnabled": ("bool", False), "overrideDisplayType": ("long", 0), "overrideLevelOfDetail": ("long", 0),
    "overrideShading": ("bool", True), "overrideTexturing": ("bool", True), "overridePlayback": ("bool", True),
    "overrideVisibility": ("bool", True), "overrideColor": ("long", 0), "overrideRGBColors": ("bool", False),
    "overrideColorRGB": ("float3", (0.0, 0.0, 0.0)), "hideOnPlayback": ("bool", False),
    "overrideColorA": ("float", 1.0), "useOutlinerColor": ("bool", False),
    "outlinerColor": ("float3", (0.0, 0.0, 0.0)), "ghosting": ("bool", False), "template": ("bool", False),
}
_RGB = {"overrideColorR": ("overrideColorRGB", 0), "overrideColorG": ("overrideColorRGB", 1),
        "overrideColorB": ("overrideColorRGB", 2), "outlinerColorR": ("outlinerColor", 0),
        "outlinerColorG": ("outlinerColor", 1), "outlinerColorB": ("outlinerColor", 2)}
_SHORT = {"ove": "overrideEnabled", "ovdt": "overrideDisplayType", "ovlod": "overrideLevelOfDetail",
          "ovs": "overrideShading", "ovt": "overrideTexturing", "ovp": "overridePlayback",
          "ovv": "overrideVisibility", "ovc": "overrideColor", "ovrgbf": "overrideRGBColors",
          "ovrgb": "overrideColorRGB", "tmp": "template", "hop": "hideOnPlayback",
          "dsm": "displaySmoothMesh", "lev": "smoothLevel", "dn": "displayNormal", "ndt": "normalType",
          "ns": "normalSize", "bck": "backfaceCulling", "db": "displayBorders", "dv": "displayVertices"}
# mesh shape display attributes
_MESH = {
    "displaySmoothMesh": ("long", 0), "smoothLevel": ("long", 2), "displayNormal": ("bool", False),
    "normalType": ("long", 0), "normalSize": ("float", 0.4), "backfaceCulling": ("long", 0),
    "displayBorders": ("bool", False), "borderWidth": ("float", 2.0), "displayVertices": ("bool", False),
    "vertexSize": ("float", 3.0), "displayEdges": ("long", 0), "displayCenter": ("bool", False),
    "displayTriangles": ("bool", False), "displayUVs": ("bool", False), "uvSize": ("float", 4.0),
    "displayMapBorders": ("bool", False), "displayInvisibleFaces": ("bool", False), "displayColors": ("bool", False),
    "useSmoothPreviewForRender": ("bool", True), "renderSmoothLevel": ("long", 2),
    "materialBlend": ("long", 0), "displayColorChannel": ("string", "Diffuse"), "displayItemNumbers": ("long", 0),
    "displayNonPlanar": ("bool", False), "vertexBackfaceCulling": ("bool", True), "displayTangent": ("bool", False),
}
# Mesh Display > Material Blend Setting / Color Material Channel (polyOptions -materialBlend / -colorMaterialChannel)
_MATERIAL_BLEND = ("overwrite", "add", "subtract", "multiply", "divide", "average", "modulate2x")
_COLOR_CHANNEL = {"none": "None", "ambient": "Ambient", "ambientdiffuse": "Ambient+Diffuse", "diffuse": "Diffuse",
                  "specular": "Specular", "emission": "Emission"}


def _cast(kind, v):
    if kind == "bool":
        return bool(v)
    if kind == "long":
        return int(v)
    if kind == "float":
        return float(v)
    if kind == "string":
        return str(v)
    return tuple(float(x) for x in v)


def _dict(ob, prop):
    raw = ob.get(prop)
    return raw.to_dict() if raw is not None and hasattr(raw, "to_dict") else dict(raw or {})


def _wire():
    from ..operators import wire_color
    return wire_color


# --- reading / writing --------------------------------------------------------------------------------------------

def _resolve(ob, shape, attr):
    """(table name, component or None, kind, default) of a display attribute, or None."""
    attr = _SHORT.get(attr, attr)
    if attr in _RGB:
        base, comp = _RGB[attr]
        return base, comp, "float", _OVERRIDES[base][1][comp]
    if attr in _OVERRIDES:
        kind, default = _OVERRIDES[attr]
        return attr, None, kind, default
    if shape and ob.type == 'MESH' and attr in _MESH:
        kind, default = _MESH[attr]
        return attr, None, kind, default
    return None


def _get(ob, shape, name, default):
    if shape:
        if ob.type == 'MESH' and name == "displaySmoothMesh":
            from ..operators import display
            mod = display.preview_modifier(ob, create=False)
            if mod is None or not mod.show_viewport:
                return 0
            return 1 if ob.get(display._WIRE_FLAG) else 2
        if ob.type == 'MESH' and name == "smoothLevel":
            from ..operators import display
            mod = display.preview_modifier(ob, create=False)
            return int(mod.levels) if mod is not None else int(_dict(ob, SHAPE_PROP).get(name, default))
        return _dict(ob, SHAPE_PROP).get(name, default)
    wc = _wire()
    st = wc._override_state(ob)
    if name == "overrideEnabled":
        return bool(st["enabled"])
    if name == "overrideColor":
        return int(st["index"])
    if name == "overrideRGBColors":
        return bool(st["rgb"])
    if name == "overrideColorRGB":
        return tuple(float(c) for c in st["color"])
    if name == "template":
        from ..operators.menu_items import TEMPLATE_PROP
        return TEMPLATE_PROP in ob
    return _dict(ob, DRAW_PROP).get(name, default)


def value(ob, shape, attr):
    """Maya value of display attribute ``attr`` of ``ob`` (its shape when ``shape``), or None when it isn't one."""
    found = _resolve(ob, shape, attr)
    if found is None:
        return None
    name, comp, kind, default = found
    v = _get(ob, shape, name, default)
    if comp is not None:
        return float(v[comp])
    if kind == "float3":
        return [tuple(float(x) for x in v)]
    return _cast(kind, v)


def set_value(ob, shape, attr, values):
    """setAttr of a display attribute; False when ``attr`` isn't one."""
    found = _resolve(ob, shape, attr)
    if found is None:
        return False
    name, comp, kind, default = found
    vals = list(_flatten(values))
    if comp is not None:
        cur = list(_get(ob, shape, name, default))
        cur[comp] = float(vals[0])
        new = tuple(cur)
    elif kind == "float3":
        if len(vals) != 3:
            raise RuntimeError(f"setAttr: {attr} takes three values")
        new = tuple(float(v) for v in vals)
    else:
        if len(vals) != 1:
            raise RuntimeError(f"setAttr: {attr} takes one value")
        new = _cast(kind, vals[0])
    if shape:
        _set_shape(ob, name, new)
    else:
        _set_transform(ob, name, new)
    return True


def _set_transform(ob, name, v):
    wc = _wire()
    if name == "overrideEnabled":
        wc.set_override(ob, enabled=v)
    elif name == "overrideColor":
        wc.set_override(ob, index=v)
    elif name == "overrideRGBColors":
        wc.set_override(ob, rgb_mode=v)
    elif name == "overrideColorRGB":
        wc.set_override(ob, rgb=v)
    elif name == "template":
        set_template(ob, v)
        return
    else:
        data = _dict(ob, DRAW_PROP)
        data[name] = list(v) if isinstance(v, tuple) else v
        ob[DRAW_PROP] = data
    apply_display_type(ob)


def _set_shape(ob, name, v):
    if ob.type == 'MESH' and name == "displaySmoothMesh":
        from ..operators import display
        display.set_smooth_preview(ob, {0: 1, 1: 2}.get(int(v), 3))
        _apply_level(ob)
        return
    data = _dict(ob, SHAPE_PROP)
    data[name] = list(v) if isinstance(v, tuple) else v
    ob[SHAPE_PROP] = data
    if ob.type == 'MESH' and name == "smoothLevel":
        _apply_level(ob)
    elif name.startswith("override"):
        _apply_shape_color(ob)


def _apply_level(ob):
    """The shape's smoothLevel on the kit's preview Subsurf (0-4 like the Page Up / Down keys)."""
    from ..operators import display
    mod = display.preview_modifier(ob, create=False)
    level = _dict(ob, SHAPE_PROP).get("smoothLevel")
    if mod is not None and level is not None:
        lo, hi = display.SMOOTH_LEVELS
        mod.levels = max(lo, min(hi, int(level)))


def _apply_shape_color(ob):
    """A shape's override colour shows when the transform has none (Maya draws the shape)."""
    wc = _wire()
    if wc.override_color(ob) is not None:
        return
    data = _dict(ob, SHAPE_PROP)
    colour = None
    if data.get("overrideEnabled"):
        colour = tuple(data.get("overrideColorRGB", (0, 0, 0))) if data.get("overrideRGBColors") \
            else wc.PALETTE.get(int(data.get("overrideColor", 0)))
    if colour is not None:
        ob.color = (*wc._linear(colour)[:3], ob.color[3])
        ob[wc.SET_KEY] = 1
        wc.sync_views()
    else:
        wc.apply(ob)


def _keep_selection(ob, selected):
    """Maya keeps a templated / referenced node in the selection list; Blender drops an unselectable object, so the
    kit keeps its name beside the object selection (``cmds_nodes.select_nodes``) and selects it again once it is
    pickable."""
    extra = _nodes.extra_selection()
    if selected and not ob.select_get() and ob.hide_select:
        _nodes._EXTRA["items"] = [n for n in extra if n != ob.name] + [ob.name]
        _nodes._EXTRA["sig"] = _nodes._selection_signature()
    elif not ob.hide_select and ob.name in extra:
        rest = [n for n in extra if n != ob.name]
        try:
            ob.select_set(True)
        except RuntimeError:
            pass
        _nodes._EXTRA["items"] = rest
        _nodes._EXTRA["sig"] = _nodes._selection_signature()


def _selected(ob):
    try:
        return ob.select_get() or ob.name in _nodes.extra_selection()
    except RuntimeError:
        return False


def apply_display_type(ob):
    """Drawing Overrides display type while enabled: 1 Template / 2 Reference like a display layer's, else the
    display the object's layers give it."""
    from ..ui import display_layers
    st = _wire()._override_state(ob)
    dtype = int(_dict(ob, DRAW_PROP).get("overrideDisplayType", 0))
    kind = {1: "TEMPLATE", 2: "REFERENCE"}.get(dtype) if st["enabled"] else None
    if kind is None:
        try:
            kind = ob.get(display_layers.INHERITED) or display_layers.display_kind(ob, bpy.context.scene)
        except (AttributeError, RuntimeError):
            kind = None
    selected = _selected(ob)
    display_layers.apply_display(ob, kind)
    _keep_selection(ob, selected)


def set_template(ob, on):
    """Display > Object Display > Template / Untemplate on one object (the selection is left as it is)."""
    from ..operators.menu_items import TEMPLATE_PROP
    selected = _selected(ob)
    if on and TEMPLATE_PROP not in ob:
        ob[TEMPLATE_PROP] = ob.display_type
        ob.display_type = 'WIRE'
        ob.hide_select = True
    elif not on and TEMPLATE_PROP in ob:
        ob.hide_select = False
        ob.display_type = ob.get(TEMPLATE_PROP) or 'TEXTURED'
        del ob[TEMPLATE_PROP]
    _keep_selection(ob, selected)


# --- commands -----------------------------------------------------------------------------------------------------

def _mesh_targets(args):
    obs = _shim._objects(args) if list(_flatten(args)) else _shim._selection()
    return [o for o in obs if o.type == 'MESH']


def hide(*args, **kwargs):
    """``hide`` = Display > Hide > Hide Selection on the objects (or the selection); ``-all`` hides every object.
    Hidden objects leave the selection like the kit's Ctrl+H."""
    from ..operators import visibility, dag
    f = _Flags("hide", kwargs)
    every = f.get("allObjects", "all", False)
    f.get("clearLastHidden", "clh", False)
    f.get("clearSelection", "cs", False)
    f.get("returnHidden", "rh", False)
    f.get("testVisibility", "tv", False)
    f.done()
    scene = bpy.context.scene
    obs = [o for o in scene.objects if not _shim.internal(o)] if every else \
        (_shim._objects(args) if list(_flatten(args)) else _shim._selection())
    visibility._hide(obs, list(scene.objects))
    dag.sync(scene, bpy.context.view_layer)
    return None


def showHidden(*args, **kwargs):
    """``showHidden`` = Display > Show > Show Selection on the objects; ``-all`` = Show > All. The selection
    doesn't change."""
    from ..operators import visibility, dag
    f = _Flags("showHidden", kwargs)
    every = f.get("all", "a", False)
    f.get("above", None, False)
    f.get("below", "b", False)
    f.get("lastHidden", "lh", False)
    f.done()
    scene, vl = bpy.context.scene, bpy.context.view_layer
    obs = [o for o in scene.objects if not _shim.internal(o)] if every else \
        [_shim._object(str(n)) for n in _flatten(args)]
    visibility._show(obs, vl, select=False)
    dag.sync(scene, vl)
    return None


def toggle(*args, **kwargs):
    """``toggle -template / -boundingBox / -localAxis`` on the objects (or the selection); ``-state`` sets instead of
    flipping, ``-q`` gives the first object's state."""
    f = _Flags("toggle", kwargs)
    query = f.get("query", "q", False)
    state = f.get("state", "st")
    template = f.get("template", "te", False)
    bbox = f.get("boundingBox", "box", False)
    axis = f.get("localAxis", "la", False)
    f.done()
    obs = _shim._objects(args) if list(_flatten(args)) else _shim._selection()
    from ..operators.menu_items import TEMPLATE_PROP

    def get(ob):
        if template:
            return TEMPLATE_PROP in ob
        if bbox:
            return ob.display_type == 'BOUNDS'
        if axis:
            return bool(ob.show_axis)
        raise RuntimeError("toggle: the kit toggles -template, -boundingBox and -localAxis")
    if query:
        return get(obs[0]) if obs else False
    for ob in obs:
        on = (not get(ob)) if state is None else bool(state)
        if template:
            set_template(ob, on)
        elif bbox:
            ob.display_type = 'BOUNDS' if on else 'TEXTURED'
        elif axis:
            ob.show_axis = on
        else:
            get(ob)
    return None


_POLY_OPTION_ATTRS = (("sizeNormal", "sn", "normalSize", float), ("displayBorder", "db", "displayBorders", bool),
                      ("displayVertex", "dv", "displayVertices", bool), ("displayCenter", "dc", "displayCenter", bool),
                      ("displayTriangle", "dt", "displayTriangles", bool), ("displayUVs", "duv", "displayUVs", bool),
                      ("sizeUV", "suv", "uvSize", float), ("sizeVertex", "sv", "vertexSize", float),
                      ("sizeBorder", "sb", "borderWidth", float), ("displayMapBorder", "dmb", "displayMapBorders", bool),
                      ("displayInvisibleFaces", "dif", "displayInvisibleFaces", bool),
                      ("colorShadedDisplay", "cs", "displayColors", bool))
_NORMAL_TYPES = (("facet", "f", 1), ("point", "pt", 2), ("pointFacet", "pf", 3))


def polyOptions(*args, **kwargs):
    """``polyOptions`` = Display > Polygons: face / vertex normals (``-displayNormal`` with ``-facet`` / ``-point``
    / ``-pointFacet``), normal size, borders, vertices ... on the selected meshes' shapes (or the given ones);
    ``-q`` gives [value] of the first. ``-backCulling`` / ``-fullBack`` ... are viewport culling: mayapy leaves the
    shape's backfaceCulling at 0, so the kit does too."""
    f = _Flags("polyOptions", kwargs)
    query = f.get("query", "q", False)
    edges = None          # the shape's displayEdges: Standard 0, Soft/Hard 1, Hard Edges (color) 3 (Maya 2027)
    for long, short, code in (("allEdges", "ae", 0), ("softEdge", "se", 1), ("hardEdge", "hec", 3)):
        if f.get(long, short, False):
            edges = code
    for long, short in (("global", "gl"), ("activeObjects", "ao"), ("newPolymesh", "np"), ("relative", "r"),
                        ("backCulling", "bc"), ("fullBack", "fb"), ("hardBack", "hb"), ("wireBackCulling", "wbc"),
                        ("displayItemNumbers", "din"), ("displayGeometry", "dg"), ("displayCreaseEdge", "dce"),
                        ("displayCreaseVertex", "dcv"), ("displayWarp", "dw")):
        f.get(long, short)
    blend = f.get("materialBlend", "mb")
    channel = f.get("colorMaterialChannel", "cm")
    show_normal = f.get("displayNormal", "dn")
    normal_type = None
    for long, short, code in _NORMAL_TYPES:
        if f.get(long, short, False):
            normal_type = code
    sets = []
    if blend is not None and blend is not True:
        if str(blend).lower() not in _MATERIAL_BLEND:
            raise RuntimeError(f"polyOptions: -materialBlend is one of {', '.join(_MATERIAL_BLEND)}")
        sets.append(("materialBlend", int, _MATERIAL_BLEND.index(str(blend).lower())))
    if channel is not None and channel is not True:
        key = str(channel).lower().replace("+", "")
        if key not in _COLOR_CHANNEL:
            raise RuntimeError(f"polyOptions: -colorMaterialChannel is one of {', '.join(_COLOR_CHANNEL)}")
        sets.append(("displayColorChannel", str, _COLOR_CHANNEL[key]))
    for long, short, attr, cast in _POLY_OPTION_ATTRS:
        v = f.get(long, short)
        if v is not None:
            sets.append((attr, cast, v))
    f.done()
    obs = _mesh_targets(args)
    if query:
        if not obs:
            return None
        ob = obs[0]
        if show_normal is not None:
            return [value(ob, True, "displayNormal")]
        for attr, _cast2, _v in sets:
            return [value(ob, True, attr)]
        return None
    for ob in obs:
        if edges is not None:
            set_value(ob, True, "displayEdges", [edges])
        if show_normal is not None:
            set_value(ob, True, "displayNormal", [bool(show_normal)])
        if normal_type is not None:
            set_value(ob, True, "normalType", [normal_type])
        for attr, cast, v in sets:
            set_value(ob, True, attr, [cast(v)])
    return None


def _assemblies(long=False):
    """Maya's top-level transforms: the startup cameras, then the scene's root objects in creation order."""
    from .cmds_select_ops import dag_order
    order = dag_order()
    cams = [c for c in _shim.DEFAULT_CAMERAS if bpy.data.objects.get(c) is None]
    roots = sorted((o for o in bpy.context.scene.objects if o.parent is None and not _shim.internal(o)),
                   key=lambda o: order.get(o, 0))
    pre = "|" if long else ""
    return [pre + c for c in cams] + [pre + o.name for o in roots]


def _visible(name):
    try:
        ob = _shim._object(str(name).rsplit("|", 1)[-1])
    except (ValueError, RuntimeError):
        return str(name) in _shim.DEFAULT_CAMERAS
    if ob.hide_viewport or any(p.hide_viewport for p in _parents(ob)):
        return False
    try:
        return ob.visible_get()
    except RuntimeError:
        return False


def _parents(ob):
    p = ob.parent
    while p is not None:
        yield p
        p = p.parent


def _wrap_ls(old):
    def ls(*args, **kwargs):
        kw = dict(kwargs)
        assemblies = kw.pop("assemblies", False)
        visible = kw.pop("visible", kw.pop("v", False))
        if not assemblies and not visible:
            return old(*args, **kwargs)
        names = [str(n) for n in _flatten(args)]
        if assemblies:
            long = kw.pop("long", kw.pop("l", False))
            out = _assemblies(long)
            if names:
                out = [n for n in out if n.lstrip("|") in names or n in names]
            if kw.pop("selection", kw.pop("sl", False)):
                sel = set(old(sl=True) or [])
                out = [n for n in out if n.lstrip("|") in sel]
            if kw:
                rest = set(old(*args, **kw) or [])
                out = [n for n in out if n in rest]
        else:
            out = old(*args, **kw) if (args or kw) else old()
        if visible:
            out = [n for n in (out or []) if _visible(n)]
        return out
    return ls


def _dag_display(text):
    """(object, is shape, attribute) of a DAG plug naming a display attribute, or None."""
    node, attr = _nodes.split_plug(str(text))
    if not attr:
        return None
    found = _nodes._dag(node)
    if found is None:
        return None
    kind, ob = found
    shape = kind == 'S'
    if _resolve(ob, shape, attr) is None:
        return None
    return ob, shape, attr


def _wrap_get(old):
    def getAttr(attr, **kwargs):
        found = _dag_display(attr) if not kwargs else None
        if found is None:
            return old(attr, **kwargs)
        return value(*found)
    return getAttr


def _wrap_set(old):
    def setAttr(attr, *values, **kwargs):
        kw = {k: v for k, v in kwargs.items() if k not in ("type", "typ")}
        found = _dag_display(attr) if not kw and values else None
        if found is None:
            return old(attr, *values, **kwargs)
        set_value(found[0], found[1], found[2], values)
        return None
    return setAttr


def _wrap_display_smoothness(old):
    def displaySmoothness(*args, **kwargs):
        out = old(*args, **kwargs)
        if not (kwargs.get("query") or kwargs.get("q")):
            for ob in _mesh_targets(args):
                _apply_level(ob)
        return out
    return displaySmoothness


def _wrap_list_relatives(old):
    def listRelatives(*args, **kwargs):
        names = [str(n) for n in _flatten(args)]
        cams = [n for n in names if n in _shim.DEFAULT_CAMERAS and bpy.data.objects.get(n) is None]
        if not names or len(cams) != len(names):
            return old(*args, **kwargs)
        kw = dict(kwargs)
        typ = kw.pop("type", kw.pop("typ", None))
        types = [] if typ is None else [typ] if isinstance(typ, str) else list(typ)
        if kw.get("parent") or kw.get("p") or kw.get("allParents") or kw.get("ap"):
            return None                     # the startup cameras are under the world
        out = [c + "Shape" for c in cams if not types or any(t in ("camera", "shape") for t in types)]
        return out or None
    return listRelatives


def _extend_shim():
    for name, wrap in (("ls", _wrap_ls), ("listRelatives", _wrap_list_relatives), ("getAttr", _wrap_get), ("setAttr", _wrap_set),
                       ("displaySmoothness", _wrap_display_smoothness)):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = ["hide", "showHidden", "toggle", "polyOptions"]
