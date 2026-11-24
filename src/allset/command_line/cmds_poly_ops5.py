# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: more modeling commands (Create / Mesh Tools / Mesh Display / UV menus).

Create > Polygon Primitives: ``polyDisc``, ``polyGear``, ``polyPrimitive`` (``-polyType 0`` Soccer Ball),
``polySuperShape`` (Super Ellipse / Spherical Harmonics / Ultra Shape), built by the kit's creation nodes
(operators/prim_history.py) like ``polyCube``.
Mesh Display colour sets (operators/color_sets_maya.py: a Maya colour set = a Blender colour attribute):
``polyColorSet`` (-create / -delete / -rename / -currentColorSet, ``-q -allColorSets`` / ``-currentColorSet``),
``polyColorPerVertex`` (Apply Color: -r -g -b -a / -rgb, -relative, -remove, -colorDisplayOption; ``-q -rgb`` /
``-r`` / ``-g`` / ``-b`` / ``-a`` of a vertex = the mean of its corners).
Mesh Tools: ``polyCreateFacet`` (Create Polygon: one face from points, a new polySurface), ``polyMergeFacet`` (Make
Hole: operators/poly_maya.make_hole; Blender faces can't hold a hole, so the loops are bridged with quads).
UV: ``polyProjection`` (Camera-based / -type Planar, Cylindrical, Spherical = the polyXxxProjection commands),
``u3dAutoSeam`` (UV > Auto Seams, operators/uv_206.auto_seams).

Loaded by cmds_shim.py (``__all__`` are new commands, ``_extend_shim`` adds to the shim's tables)."""

import re

import bmesh
import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from .cmds_poly_ops import _activate, _history, _ignored, _object_mode

_UV = ("createUVs", "cuv")
# command -> (Create kind, values, flags) like cmds_shim._PRIM_FLAGS
_PRIMS = {
    "polyDisc": ('DISC', {}, (("sides", "s"), ("subdivisionMode", "sm"), ("subdivisions", "sd"), ("radius", "r"))),
    "polyGear": ('GEAR', {}, (("sides", "s"), ("radius", "r"), ("internalRadius", "ir"), ("height", "h"),
                              ("heightDivisions", "hd"), ("gearSpacing", "gs"), ("gearOffset", "go"),
                              ("gearTip", "gt"), ("gearMiddle", "gm"), ("twist", "tw"), ("taper", "tp"))),
    "polyPrimitive": ('SOCCER_BALL', {}, (("radius", "r"), ("sideLength", "l"))),
}
_SUPER_SHAPES = {"SuperEllipse": 'SUPER_ELLIPSE', "SphericalHarmonics": 'SPHERICAL_HARMONICS',
                 "UltraShape": 'ULTRA_SHAPE'}
_SUPER_FLAGS = (("radius", "r"), ("ellipse0", "e0"), ("ellipse1", "e1"), ("ellipseMirror", "em"),
                *((f"harmonics{i}", f"h{i}") for i in range(8)), *((f"ultra{i}", f"u{i}") for i in range(16)),
                ("ultraMirror", "um"), ("horizontalDivisions", "hd"), ("verticalDivisions", "vd"),
                ("mergeVertices", "mv"), ("horizontalRevolutions", "hr"), ("verticalRevolutions", "vr"),
                ("verticalOffset", "vo"), ("internalRadius", "ir"), ("xOffset", "xo"), ("zOffset", "zo"))


def polyDisc(**kwargs):
    """Create > Polygon Primitives > Polygon Disc. Returns [pDiscN, polyDiscN]."""
    return _shim._primitive("polyDisc", kwargs)


def polyGear(**kwargs):
    """Create > Polygon Primitives > Gear. Returns [pGearN, polyGearN]."""
    return _shim._primitive("polyGear", kwargs)


def polyPrimitive(**kwargs):
    """Create > Polygon Primitives > Soccer Ball (``-polyType 0``; Maya's other types are not built).
    Returns [pSolidN, polyPrimitiveMiscN]."""
    kwargs = dict(kwargs)
    kind = int(kwargs.pop("polyType", kwargs.pop("pt", 0)))
    if kind != 0:
        raise RuntimeError("polyPrimitive: only -polyType 0 (Soccer Ball) is supported")
    return _shim._primitive("polyPrimitive", kwargs)


def polySuperShape(**kwargs):
    """Create > Polygon Primitives > Super Ellipse / Spherical Harmonics / Ultra Shape (``-shape``). Maya's command
    without exponents builds the Super Ellipse with exponent 0 (a cube); ``-createUV`` is Maya's UV mode (the
    kit's node builds the menu's pole UVs). Returns [pSuperShapeN, polySuperShapeN]."""
    kwargs = dict(kwargs)
    shape = kwargs.pop("shape", kwargs.pop("sh", "SuperEllipse"))
    if shape not in _SUPER_SHAPES:
        raise RuntimeError(f"polySuperShape: unknown shape '{shape}'")
    kind = _SUPER_SHAPES[shape]
    values = {}
    if kind == 'SUPER_ELLIPSE':
        values = {"ellipse0": 0.0, "ellipse1": 0.0}
    for k in ("createUV", "cuv"):
        kwargs.pop(k, None)
    _shim._PRIM_FLAGS["polySuperShape"] = (kind, values, _SUPER_FLAGS)
    return _shim._primitive("polySuperShape", kwargs)


# --- colour sets -------------------------------------------------------------------------------------------------

_COMP = re.compile(r"^(?P<ob>[^.\[]+)(?:\.(?P<kind>vtx|f|vtxFace)\[(?P<a>[^\]]*)\](?:\[(?P<b>[^\]]*)\])?)?$")


def _mesh(cmd, name):
    ob = _shim._object(name)
    if ob.type != 'MESH':
        raise RuntimeError(f"{cmd}: {ob.name} is not a polygon mesh")
    return ob


def _ids(spec, count):
    """'3' / '0:5' / '*' -> indices."""
    if spec in ("*", ":"):
        return list(range(count))
    if ":" in spec:
        a, b = spec.split(":")
        return list(range(int(a), int(b) + 1))
    return [int(spec)]


def _corners(cmd, args):
    """{object: [corner index]} for objects (every corner), .vtx[] (the vertex's corners), .f[] (the face's
    corners) and .vtxFace[v][f]; nothing named = the selected meshes."""
    names = [str(n) for n in _flatten(args)] or [o.name for o in _shim._selection() if o.type == 'MESH']
    out = {}
    for n in names:
        m = _COMP.match(n.rsplit("|", 1)[-1])
        if not m:
            raise RuntimeError(f"{cmd}: cannot use '{n}'")
        ob = _mesh(cmd, m.group("ob"))
        me = ob.data
        got = out.setdefault(ob, [])
        kind = m.group("kind")
        if kind is None:
            got.extend(range(len(me.loops)))
        elif kind == "vtx":
            vs = set(_ids(m.group("a"), len(me.vertices)))
            got.extend(i for i, lp in enumerate(me.loops) if lp.vertex_index in vs)
        elif kind == "f":
            for fi in _ids(m.group("a"), len(me.polygons)):
                got.extend(me.polygons[fi].loop_indices)
        else:
            vs = set(_ids(m.group("a"), len(me.vertices)))
            for fi in _ids(m.group("b"), len(me.polygons)):
                got.extend(i for i in me.polygons[fi].loop_indices if me.loops[i].vertex_index in vs)
    if not out:
        raise RuntimeError(f"{cmd}: no polygon mesh given or selected")
    return out


def _note(ob, node_type):
    from . import cmds_poly_ops4
    return cmds_poly_ops4._note(bpy.context, ob, node_type)


def polyColorSet(*args, **kwargs):
    """``polyColorSet pCube1 -create -colorSet colorSet1`` = Mesh Display > Create Empty Set (an uncoloured set; the
    current set only when there is none), -delete (the -colorSet or the current set; the next one becomes current),
    -rename (-colorSet to -newColorSet), -currentColorSet (-colorSet becomes current); ``-q -allColorSets`` /
    ``-q -currentColorSet``. Leaves Maya's createColorSet / deleteColorSet history nodes."""
    from ..operators import color_sets_maya as cs
    f = _Flags("polyColorSet", kwargs)
    q = f.get("query", "q", False)
    create = f.get("create", "cr", False)
    delete = f.get("delete", "d", False)
    rename = f.get("rename", "rn", False)
    cur = f.get("currentColorSet", "ccs", False)
    allsets = f.get("allColorSets", "acs", False)
    name = f.get("colorSet", "cs")
    new = f.get("newColorSet", "nc")
    f.get("perInstance", "pi")
    f.get("clamped", "clm")
    rep = f.get("representation", "rpt")
    ch = f.get("constructionHistory", "ch", True)
    f.done()
    if rep not in (None, "RGBA", 4):
        raise RuntimeError("polyColorSet: only the RGBA representation is supported")
    obs = list(_corners("polyColorSet", args))
    if q:
        me = obs[0].data
        if allsets:
            return [a.name for a in me.color_attributes] or None
        if cur:
            act = me.color_attributes.active_color
            return [act.name] if act is not None else None
        raise RuntimeError("polyColorSet: query -allColorSets or -currentColorSet")
    _object_mode(bpy.context)
    out = None
    with _history(bpy.context, ch):
        for ob in obs:
            attrs = ob.data.color_attributes
            if create:
                set_name = str(name or "colorSet1")
                if attrs.get(set_name) is not None:
                    raise RuntimeError(f"polyColorSet: {ob.name} already has a colour set '{set_name}'")
                had = attrs.active_color
                attr = attrs.new(set_name, 'FLOAT_COLOR', 'CORNER')
                attr.data.foreach_set("color", list(cs.UNSET) * len(attr.data))
                if had is None:
                    attrs.active_color = attr
                    attrs.render_color_index = attrs.active_color_index
                _note(ob, "createColorSet")
                out = [attr.name]
            elif delete:
                attr = attrs.get(str(name)) if name else attrs.active_color
                if attr is None:
                    raise RuntimeError(f"polyColorSet: {ob.name} has no colour set '{name or ''}'")
                attrs.remove(attr)
                if attrs.active_color is None and len(attrs):
                    attrs.active_color = attrs[0]
                _note(ob, "deleteColorSet")
            elif rename:
                attr = attrs.get(str(name)) if name else attrs.active_color
                if attr is None:
                    raise RuntimeError(f"polyColorSet: {ob.name} has no colour set '{name or ''}'")
                err = cs.rename_error([a.name for a in attrs], str(new or ""))
                if err:
                    raise RuntimeError(f"polyColorSet: {err}")
                attr.name = str(new)
            elif cur:
                attr = attrs.get(str(name))
                if attr is None:
                    raise RuntimeError(f"polyColorSet: {ob.name} has no colour set '{name}'")
                attrs.active_color = attr
                attrs.render_color_index = attrs.active_color_index
            else:
                raise RuntimeError("polyColorSet: give -create, -delete, -rename or -currentColorSet")
    return out


def polyColorPerVertex(*args, **kwargs):
    """``polyColorPerVertex pCube1 -r 0.5 -g 0.5 -b 0.5 -a 1 -cdo`` = Mesh Display > Apply Color on the corners of the
    named vertices / faces / objects (a new colorSet1 when the mesh has none); -relative adds, -remove uncolours;
    -colorDisplayOption turns the shape's displayColors on. ``-q -rgb`` (or -r / -g / -b / -a) of one vertex = the
    mean of its corners. Leaves a polyColorPerVertex history node."""
    from ..operators import color_sets_maya as cs
    f = _Flags("polyColorPerVertex", kwargs)
    q = f.get("query", "q", False)
    r, g, b = f.get("colorR", "r"), f.get("colorG", "g"), f.get("colorB", "b")
    a = f.get("alpha", "a")
    rgb = f.get("colorRGB", "rgb")
    rel = f.get("relative", "rel", False)
    rem = f.get("remove", "rem", False)
    cdo = f.get("colorDisplayOption", "cdo", False)
    f.get("notUndoable", "nun")
    f.get("clamped", "clp")
    rep = f.get("representation", "rpt")
    f.done()
    if rep not in (None, 4):
        raise RuntimeError("polyColorPerVertex: only the RGBA representation (4) is supported")
    found = _corners("polyColorPerVertex", args)
    if q:
        ob, corners = next(iter(found.items()))
        attr = ob.data.color_attributes.active_color
        if attr is None:
            raise RuntimeError(f"polyColorPerVertex: {ob.name} has no colour set")
        vals = list(cs._read(attr, ob.data, corners).values())
        mean = [sum(v[i] for v in vals) / len(vals) for i in range(4)] if vals else list(cs.UNSET)
        if rgb:
            return mean[:3]
        picked = [mean[i] for i, flag in enumerate((r, g, b, a)) if flag]
        if not picked:
            raise RuntimeError("polyColorPerVertex: query -rgb, -r, -g, -b or -a")
        return picked
    if rgb is not None:
        r, g, b = (float(c) for c in rgb)
    color = [None if v is None else float(v) for v in (r, g, b)]
    channels = (r is not None, g is not None, b is not None, a is not None)
    operation = 'REMOVE' if rem else ('ADD' if rel else 'REPLACE')
    _object_mode(bpy.context)
    for ob, corners in found.items():
        me = ob.data
        attr = cs.current_set(me, create=True)
        old = cs._read(attr, me, corners)
        value = tuple(c if c is not None else 0.0 for c in color)
        cs._write(attr, me, {c: cs.apply(old[c], value, float(a) if a is not None else 0.0, operation, channels)
                             for c in corners})
        me.update()
        if cdo:
            _shim.setAttr(f"{_shim.shape_of(ob) or ob.name}.displayColors", 1)
        _note(ob, "polyColorPerVertex")
    return None


# --- Create Polygon / Make Hole ----------------------------------------------------------------------------------

def polyCreateFacet(*args, **kwargs):
    """``polyCreateFacet -p 0 0 0 -p 2 0 0 -p 2 0 -2 -n quad`` = Mesh Tools > Create Polygon: one face through the
    points in order (edges numbered around it), a new polySurfaceN (or -name) at the origin with the default
    material. Returns [transform, polyCreateFaceN] (-ch 0: [transform])."""
    from ..operators import naming, material, prim_history
    f = _Flags("polyCreateFacet", kwargs)
    pts = f.get("point", "p")
    name = f.get("name", "n")
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyCreateFacet", (("hole", "hl", None), ("texture", "tx", None), ("subdivision", "s", None)))
    f.done()
    if not pts:
        raise RuntimeError("polyCreateFacet: give the points (-p x y z)")
    if not isinstance(pts[0], (list, tuple)):
        pts = [pts]
    if len(pts) < 3:
        raise RuntimeError("polyCreateFacet: a face needs at least 3 points")
    context = bpy.context
    _object_mode(context)
    bm = bmesh.new()
    verts = [bm.verts.new(_shim.from_maya([_shim._to_bu(float(c)) for c in p])) for p in pts]
    for i, v in enumerate(verts):
        bm.edges.new((v, verts[(i + 1) % len(verts)]))
    bm.faces.new(verts)
    me = bpy.data.meshes.new("polySurfaceShape")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("polySurface", me)
    (context.collection or context.scene.collection).objects.link(ob)
    naming.apply_maya_name(ob, "polySurface")
    _shim.new_rotation_mode(ob)
    if material.maya_materials():
        material.give_default(ob)
    if name:
        _shim.set_name(ob, str(name))
    _shim._view_layer()
    _shim._select_only([ob])
    if not ch or not prim_history.history_on(context):
        return [ob.name]
    node = prim_history.next_node_name("polyCreateFace")
    prim_history.set_input_node(me, node, "polyCreateFace")
    return [ob.name, node]


def polyMergeFacet(*args, **kwargs):
    """``polyMergeFacet pPlane1 -firstFacet 0 -secondFacet 1`` = Mesh Tools > Make Hole: the second face's outline is
    cut into the first (operators/poly_maya.make_hole, -mergeMode 0 = keep the stamp where it is). Maya's result is
    one face with a hole; Blender faces can't hold one, so the two loops are bridged with quads.
    Returns [polyMergeFaceN]."""
    from ..operators import poly_maya
    f = _Flags("polyMergeFacet", kwargs)
    first = f.get("firstFacet", "ff")
    second = f.get("secondFacet", "sf")
    mode = int(f.get("mergeMode", "mm", 0))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyMergeFacet", (("caching", "cch", None), ("nodeState", "nds", None)))
    f.done()
    if mode != 0:
        raise RuntimeError("polyMergeFacet: only -mergeMode 0 is supported")
    names = [str(n) for n in _flatten(args)] or [o.name for o in _shim._selection() if o.type == 'MESH']
    if not names or first is None or second is None:
        raise RuntimeError("polyMergeFacet: give the mesh, -firstFacet and -secondFacet")
    ob = _mesh("polyMergeFacet", re.match(r"^([^.\[]+)", names[0]).group(1))
    context = bpy.context
    _object_mode(context)
    me = ob.data
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    target, stamp = bm.faces[int(first)], bm.faces[int(second)]
    if set(target.verts) & set(stamp.verts):
        bm.free()
        raise RuntimeError("polyMergeFacet: the two faces must not share vertices")
    poly_maya.make_hole(bm, target, stamp)
    bm.to_mesh(me)
    bm.free()
    me.update()
    with _history(context, ch):
        node = _note(ob, "polyMergeFace") if ch else None
    _shim._select_only([ob])
    return [node] if node else []


# --- UV ----------------------------------------------------------------------------------------------------------

_PROJECTIONS = {"planar": "polyPlanarProjection", "cylindrical": "polyCylindricalProjection",
                "spherical": "polySphericalProjection"}


def polyProjection(*args, **kwargs):
    """``polyProjection pCube1.f[*] -type Planar -md z`` = UV > Camera-based / the projection of -type (Planar,
    Cylindrical, Spherical): the matching polyXxxProjection command with the remaining flags; the new node is
    selected too."""
    kwargs = dict(kwargs)
    kind = str(kwargs.pop("type", kwargs.pop("t", "Planar"))).lower()
    if kind not in _PROJECTIONS:
        raise RuntimeError(f"polyProjection: -type {kind} is not supported (Planar, Cylindrical, Spherical)")
    if kind != "planar":
        kwargs.pop("mapDirection", None)
        kwargs.pop("md", None)
    from . import cmds_nodes
    nodes = getattr(_shim, _PROJECTIONS[kind])(*args, **kwargs)
    # Maya selects the projection node beside the mesh (polyPlanarProjection itself doesn't)
    cmds_nodes.select_nodes([o.name for o in _shim._selection()] + list(nodes or ()), keep_objects=True)
    return nodes


def u3dAutoSeam(*args, **kwargs):
    """``u3dAutoSeam pSphere1 -s 0 -p 1`` = UV > Auto Seams (the Unfold3D plug-in's command): seams cut where a shell
    can't unfold flat (operators/uv_206.auto_seams on the whole mesh; -splitShells / -projectionMethod accepted),
    leaving a polyMapCut node when it cut."""
    from ..operators import uv_206
    f = _Flags("u3dAutoSeam", kwargs)
    f.get("splitShells", "s")
    f.get("projectionMethod", "p")
    f.get("seamsMode", "sm")
    f.done()
    names = [str(n) for n in _flatten(args)] or [o.name for o in _shim._selection() if o.type == 'MESH']
    context = bpy.context
    _object_mode(context)
    for n in names:
        ob = _mesh("u3dAutoSeam", re.match(r"^([^.\[]+)", n).group(1))
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        uv = bm.loops.layers.uv.active or bm.loops.layers.uv.verify()
        bm.faces.ensure_lookup_table()
        cut = uv_206.auto_seams(bm, uv, list(bm.faces))
        if cut:
            bm.to_mesh(ob.data)
            ob.data.update()
        bm.free()
        if cut:
            _note(ob, "polyMapCut")         # Maya: a polyMapCut node when edges were cut (none on a sphere)
    return None


def _extend_shim():
    for cmd, (kind, values, flags) in _PRIMS.items():
        _shim._PRIM_FLAGS[cmd] = (kind, values, flags + (_UV,))


__all__ = ["polyDisc", "polyGear", "polyPrimitive", "polySuperShape", "polyColorSet", "polyColorPerVertex",
           "polyCreateFacet", "polyMergeFacet", "polyProjection", "u3dAutoSeam"]
