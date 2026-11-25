# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 11a (parity scenarios 1890-1904, 1944, 1971-1984; values from GUI Maya
2027.3):

- Display > Polygons check items as runtime commands (ToggleVertices, ToggleBorderEdges, ToggleCreaseEdges /
  Vertices, ToggleUVs, ToggleUnsharedUVs, ToggleVertIDs / EdgeIDs / FaceIDs, ToggleTangentDisplay,
  ToggleBackfaceGeometry, ToggleKeepWireCulling, ToggleKeepHardEdgeCulling, ToggleCullingVertices, ToggleHoleFaces):
  each flips the Maya display attribute of the selected meshes' shapes (``cmds_display_ops.SHAPE_PROP``, read by
  getAttr: ``displayVertices``, ``displayItemNumbers`` bits, ``backfaceCulling`` 1 Keep Wire / 2 Keep Hard Edges /
  3 full ...) and the 3D Views' overlay where Blender has one (Crease Edges = Overlays > Creases, Component IDs =
  Overlays > Indices, culling = Shading > Backface Culling). Crease Edges / Vertices and Unshared UVs have no
  attribute Maya's getAttr shows; the kit keeps their state on the shape too. GUI Maya leaves the toggled shapes'
  ``normalType`` at Facet (1), the GUI's polygon display default.
- Deform > Display Intermediate Objects: ``getAttr <shape>.intermediateObject`` (the displayed ``<shape>Orig`` 0,
  a deformed shape's hidden Orig 1).
- Lighting/Shading > Select Lights Illuminating / Shadowing Object: the lights whose light (shadow) links reach a
  selected object (``operators/light_links.py``).
- Select > Convert Selection > To Vertex Faces: Maya's ``.vtxFace[v][f]`` selection. Blender has no face-corner
  selection: the kit selects the corners' vertices in edit mode and keeps the corner list beside them for ``ls -sl``
  while that vertex selection stays; ``select`` / ``ls`` / ``polyListComponentConversion -tvf`` take vtxFace names.
- UV Editor > Select > Back-Facing / Front-Facing / Overlapping / Non-Overlapping: the selected UVs on faces wound
  clockwise / counter-clockwise in UV space, overlapping another face's UVs or not; none found keeps the selection
  (Maya's result).
- ``polyEditUV`` on a UV selection in edit mode (Blender lists no UV data of an edit-mode mesh: the command runs
  in object mode, the selection comes back).
- UV Editor > Modify > Orient Shells (a polyLayoutUVN: each selected shell turned counter-clockwise (0-90 degrees) to
  the smallest axis-aligned box; an aligned shell stays) and Randomize Shells (a polyTweakUVN: each shell moved by a
  random offset of up to 0.1 in U and V; the kit's random numbers are not Maya's).
- Modify > Snap Align Objects > Point to Point / 2 Points to 2 Points / 3 Points to 3 Points as runtime commands on
  the selected vertices (the first object's points, in index order, onto the last object's): 2 / 3 points also turn
  the object (``operators/snap_align.points_transform``); like Maya's the rotate pivot ends at the object's origin
  and the translate is the target point less the first point's object-space position (the rest goes to the
  rotatePivotTranslate).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import math
import random
import re

import bmesh
import bpy
from mathutils import Vector
from mathutils import geometry as _geometry

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_TOGGLES = ("ToggleVertices", "ToggleBorderEdges", "ToggleCreaseEdges", "ToggleCreaseVertices", "ToggleUVs",
            "ToggleUnsharedUVs", "ToggleVertIDs", "ToggleEdgeIDs", "ToggleFaceIDs", "ToggleTangentDisplay",
            "ToggleBackfaceGeometry", "ToggleKeepWireCulling", "ToggleKeepHardEdgeCulling", "ToggleCullingVertices",
            "ToggleHoleFaces")
__all__ = ["getAttr", "listRelatives", "select", "ls", "polyListComponentConversion", "polyEditUV", *_TOGGLES,
           "SelectLightsIlluminatingObject", "SelectLightsShadowingObject", "ConvertSelectionToVertexFaces",
           "SelectUVBackFacingComponents", "SelectUVFrontFacingComponents", "SelectUVOverlappingComponents",
           "SelectUVNonOverlappingComponents", "UVOrientShells", "RandomizeShells", "SnapPointToPoint",
           "Snap2PointsTo2Points", "Snap3PointsTo3Points"]
MEL_PROCS = ()

_BASE = {}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in ("getAttr", "listRelatives", "select", "ls", "polyListComponentConversion", "polyEditUV"):
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


# --- Display > Polygons -------------------------------------------------------------------------------------------------

# kit-only shape display states (no Maya attribute getAttr shows)
CREASE_EDGES = "allsetCreaseEdges"
CREASE_VERTICES = "allsetCreaseVertices"
UNSHARED_UVS = "allsetUnsharedUVs"
# displayItemNumbers bits (Maya 2027): vertex / edge / face IDs
_ID_BITS = {"ToggleVertIDs": 1 << 25, "ToggleEdgeIDs": 1 << 26, "ToggleFaceIDs": 1 << 27}
_ALL_ID_BITS = (1 << 25) | (1 << 26) | (1 << 27)
# backfaceCulling: 0 off, 1 Keep Wire, 2 Keep Hard Edges, 3 full
_CULLING = {"ToggleKeepWireCulling": 1, "ToggleKeepHardEdgeCulling": 2, "ToggleBackfaceGeometry": 3}
_FLAGS = {"ToggleVertices": "displayVertices", "ToggleBorderEdges": "displayBorders", "ToggleUVs": "displayUVs",
          "ToggleTangentDisplay": "displayTangent", "ToggleHoleFaces": "displayInvisibleFaces"}
_KIT_FLAGS = {"ToggleCreaseEdges": CREASE_EDGES, "ToggleCreaseVertices": CREASE_VERTICES,
              "ToggleUnsharedUVs": UNSHARED_UVS}


def _disp():
    from . import cmds_display_ops
    return cmds_display_ops


def _kit_state(ob, key):
    disp = _disp()
    return bool(disp._dict(ob, disp.SHAPE_PROP).get(key, False))


def _set_kit_state(ob, key, on):
    disp = _disp()
    data = disp._dict(ob, disp.SHAPE_PROP)
    data[key] = bool(on)
    ob[disp.SHAPE_PROP] = data


def _views():
    """Every 3D View of the open screens."""
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                yield area.spaces.active


def _set_views(path, value):
    """``overlay.show_edge_crease`` ... on every 3D View (Blender keeps polygon display per view)."""
    group, prop = path.split(".")
    for space in _views():
        holder = getattr(space, group, None)
        if holder is not None and hasattr(holder, prop):
            setattr(holder, prop, value)


def _poly_toggle(cmd):
    def run(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        disp = _disp()
        obs = disp._mesh_targets(())
        if not obs:
            return None
        first = obs[0]
        if cmd in _FLAGS:
            attr = _FLAGS[cmd]
            on = not disp.value(first, True, attr)
            for ob in obs:
                disp.set_value(ob, True, attr, [on])
        elif cmd in _KIT_FLAGS:
            on = not _kit_state(first, _KIT_FLAGS[cmd])
            for ob in obs:
                _set_kit_state(ob, _KIT_FLAGS[cmd], on)
            if cmd == "ToggleCreaseEdges":
                _set_views("overlay.show_edge_crease", on)
        elif cmd in _ID_BITS:
            bit = _ID_BITS[cmd]
            on = not (int(disp.value(first, True, "displayItemNumbers")) & bit)
            for ob in obs:
                cur = int(disp.value(ob, True, "displayItemNumbers"))
                disp.set_value(ob, True, "displayItemNumbers", [(cur | bit) if on else (cur & ~bit)])
            _set_views("overlay.show_extra_indices",
                       any(int(disp.value(o, True, "displayItemNumbers")) & _ALL_ID_BITS for o in obs))
        elif cmd in _CULLING:
            mode = _CULLING[cmd]
            new = 0 if int(disp.value(first, True, "backfaceCulling")) == mode else mode
            for ob in obs:
                disp.set_value(ob, True, "backfaceCulling", [new])
            _set_views("shading.show_backface_culling", new != 0)
        else:       # ToggleCullingVertices: back-facing vertices culled too (culling at least Keep Hard Edges)
            on = not disp.value(first, True, "vertexBackfaceCulling")
            for ob in obs:
                disp.set_value(ob, True, "vertexBackfaceCulling", [on])
                if not on and int(disp.value(ob, True, "backfaceCulling")) == 0:
                    disp.set_value(ob, True, "backfaceCulling", [2])
            _set_views("shading.show_backface_culling", True)
        for ob in obs:
            if int(disp.value(ob, True, "normalType")) == 0:
                disp.set_value(ob, True, "normalType", [1])
        return None
    run.__name__ = cmd
    run.__doc__ = f"Display > Polygons runtime command {cmd} on the selected meshes."
    return run


for _cmd in _TOGGLES:
    globals()[_cmd] = _poly_toggle(_cmd)
del _cmd


# --- Display Intermediate Objects: intermediateObject --------------------------------------------------------------

def _intermediate_value(node):
    """``intermediateObject`` of shape ``node``, or None when the kit has no such node."""
    from ..operators import intermediate_objects as io
    name = str(node).rsplit("|", 1)[-1]
    ob = bpy.data.objects.get(name)
    if ob is not None and io.is_intermediate(ob):
        return False                     # displayed: Maya sets the Orig shape's intermediateObject to 0
    if name.endswith("Orig"):
        for o in bpy.data.objects:
            if _shim.shape_of(o) == name[:-4] and io.is_deformed(o):
                return not io.intermediates_of(o)
    try:
        ob = _shim._object(name)
    except (ValueError, RuntimeError):
        return None
    return False if ob is not None else None


def getAttr(*args, **kwargs):
    """``getAttr <shape>.intermediateObject`` (``.io``); everything else as before."""
    if len(args) == 1 and isinstance(args[0], str) and "." in args[0] and not kwargs:
        node, attr = args[0].split(".", 1)
        if attr in ("intermediateObject", "io"):
            v = _intermediate_value(node)
            if v is not None:
                return v
    return _BASE["getAttr"](*args, **kwargs)


def listRelatives(*args, **kwargs):
    """``listRelatives -shapes`` of a deformed object lists its displayed ``<shape>Orig`` after its shape (Maya: an
    intermediate shape under the same transform)."""
    from ..operators import intermediate_objects as io
    out = _BASE["listRelatives"](*args, **kwargs)
    shapes = kwargs.get("shapes", kwargs.get("s", False))
    if not shapes or kwargs.get("parent", kwargs.get("p")) or kwargs.get("allParents", kwargs.get("ap")):
        return out
    names = [str(n) for n in _flatten(args)] or [o.name for o in _shim._selection()]
    extra = []
    for n in names:
        ob = bpy.data.objects.get(n.rsplit("|", 1)[-1])
        if ob is None:
            continue
        full = kwargs.get("fullPath", kwargs.get("f", False))
        for orig in io.intermediates_of(ob):
            name = (n if n.startswith("|") else "|" + n) + "|" + orig.name if full else orig.name
            if name not in (out or []) and name not in extra:
                extra.append(name)
    return (list(out or []) + extra) or out


# --- Lighting/Shading > Select Lights Illuminating / Shadowing Object ----------------------------------------------------

def _object_mode():
    if bpy.context.mode != 'OBJECT' and bpy.context.view_layer.objects.active is not None:
        bpy.ops.object.mode_set(mode='OBJECT')


def _lights_of(cmd, shadow, args, kwargs):
    from ..operators import light_links as ll
    _runtime(cmd, args, kwargs)
    _object_mode()
    obs = [o for o in _shim._selection() if o.type != 'LIGHT']
    if not obs:
        raise RuntimeError(f"{cmd}: select an object")
    found = [L for L in ll.lights(bpy.context) if any(ll.is_linked(L, o, shadow) for o in obs)]
    _shim._select_only(found)
    return None


def SelectLightsIlluminatingObject(*args, **kwargs):
    """Lighting/Shading > Select Lights Illuminating Object: the lights that light the selected objects."""
    return _lights_of("SelectLightsIlluminatingObject", False, args, kwargs)


def SelectLightsShadowingObject(*args, **kwargs):
    """Lighting/Shading > Select Lights Shadowing Object: the lights the selected objects cast shadows from."""
    return _lights_of("SelectLightsShadowingObject", True, args, kwargs)


# --- vertex faces (.vtxFace[v][f]) --------------------------------------------------------------------------------------

_VTXFACE = re.compile(r"^(?P<ob>[^.\[]+)\.vtxFace\[(?P<v>[^\]]*)\]\[(?P<f>[^\]]*)\]$")
_STATE = {"items": [], "sig": None}       # [(object name, vertex, face)] in Maya's order, vertex selection signature


def _is_vtxface(name):
    return isinstance(name, str) and _VTXFACE.match(name.rsplit("|", 1)[-1]) is not None


def _range(text, n):
    text = text.strip()
    if text in ("*", ""):
        return range(n)
    if ":" in text:
        a, b = text.split(":", 1)
        return range(int(a), int(b) + 1)
    return range(int(text), int(text) + 1)


def _corners(ob):
    """[(vertex, face)] of every face corner of mesh ``ob``, in Maya's face-vertex order."""
    if ob.mode == 'EDIT':
        ob.update_from_editmode()
    me = ob.data
    return [(me.loops[i].vertex_index, p.index) for p in me.polygons for i in p.loop_indices]


def _parse_vtxfaces(names):
    out = []
    for n in names:
        m = _VTXFACE.match(str(n).rsplit("|", 1)[-1])
        ob = _shim._object(m.group("ob"))
        if ob.type != 'MESH':
            raise RuntimeError(f"{n}: {ob.name} is not a polygon mesh")
        me = ob.data
        vs = set(_range(m.group("v"), len(me.vertices)))
        fs = set(_range(m.group("f"), len(me.polygons)))
        for v, f in _corners(ob):
            if v in vs and f in fs and (ob.name, v, f) not in out:
                out.append((ob.name, v, f))
    return out


def _vtxface_names(items, flat):
    """Maya's names of corners ``items``: one each (``flat``), else a vertex's run of faces as ``[v][a:b]``."""
    if flat:
        return [f"{o}.vtxFace[{v}][{f}]" for o, v, f in items]
    out, run = [], None
    for o, v, f in items:
        if run and run[0] == o and run[1] == v and run[3] == f - 1:
            run[3] = f
            continue
        if run:
            out.append(run)
        run = [o, v, f, f]
    if run:
        out.append(run)
    return [f"{o}.vtxFace[{v}][{a}]" if a == b else f"{o}.vtxFace[{v}][{a}:{b}]" for o, v, a, b in out]


def _signature():
    sig = []
    for ob in bpy.context.view_layer.objects:
        if ob is not None and ob.type == 'MESH' and ob.mode == 'EDIT':
            bm = bmesh.from_edit_mesh(ob.data)
            sig.append((ob.name, tuple(v.index for v in bm.verts if v.select)))
    return tuple(sig) if sig else None


def vtxface_selection():
    """The kept vertex-face selection [(object name, vertex, face)], [] once the vertex selection changed."""
    if _STATE["sig"] is None or _STATE["sig"] != _signature():
        _STATE["items"], _STATE["sig"] = [], None
    return list(_STATE["items"])


def select_vtxfaces(items, how="replace"):
    """Make corners ``items`` the selection: their vertices in edit mode, the corner list kept for ``ls -sl``."""
    kept = vtxface_selection() if how != "replace" else []
    if how == "add":
        items = kept + [i for i in items if i not in kept]
    elif how == "deselect":
        items = [i for i in kept if i not in items]
    elif how == "toggle":
        items = [i for i in kept if i not in items] + [i for i in items if i not in kept]
    verts = []
    for o, v, _f in items:
        name = f"{o}.vtx[{v}]"
        if name not in verts:
            verts.append(name)
    if verts:
        _BASE["select"](verts, replace=True)
    else:
        _BASE["select"](clear=True)
    _STATE["items"] = list(items)
    _STATE["sig"] = _signature() if items else None


def select(*args, **kwargs):
    """``select`` with ``.vtxFace[v][f]`` names (alone, -r / -add / -d / -tgl); everything else as before."""
    names = list(_flatten(args))
    if not names or not any(_is_vtxface(n) for n in names):
        return _BASE["select"](*args, **kwargs)
    if not all(_is_vtxface(n) for n in names):
        raise RuntimeError("select: vertex faces can't be selected together with other items")
    f = _Flags("select", kwargs)
    f.get("replace", "r", False)
    how = "deselect" if f.get("deselect", "d", False) else "toggle" if f.get("toggle", "tgl", False) \
        else "add" if f.get("add", None, False) else "replace"
    f.done()
    select_vtxfaces(_parse_vtxfaces(names), how)
    return None


def ls(*args, **kwargs):
    """``ls`` lists vertex faces: named ones (``-fl``) and the kept vertex-face selection (``ls -sl``)."""
    kw = dict(kwargs)
    flat = kw.get("flatten", kw.get("fl", False))
    objects_only = kw.get("objectsOnly", kw.get("o", False))
    names = list(_flatten(args))
    if names and all(_is_vtxface(n) for n in names):
        items = _parse_vtxfaces(names)
        if objects_only:
            return list(dict.fromkeys(_shim.shape_of(bpy.data.objects[o]) or o for o, _v, _f in items))
        return _vtxface_names(items, flat)
    sl = kw.get("selection", kw.get("sl", False))
    rest = set(kw) - {"selection", "sl", "flatten", "fl", "objectsOnly", "o", "long", "l"}
    if sl and not names and not rest:
        items = vtxface_selection()
        if items:
            if objects_only:
                return list(dict.fromkeys(_shim.shape_of(bpy.data.objects[o]) or o for o, _v, _f in items))
            return _vtxface_names(items, flat)
    return _BASE["ls"](*args, **kwargs)


def _to_vtxfaces(names):
    """Corners of components ``names`` (vertices / edges / faces / UVs / whole meshes), Maya's face-vertex order."""
    from .cmds_select_ops import is_component, parse
    want = {}
    for n in names:
        n = str(n)
        if _is_vtxface(n):
            for o, v, f in _parse_vtxfaces([n]):
                want.setdefault(o, set()).add((v, f))
            continue
        if not is_component(n):
            ob = _shim._object(n)
            if ob.type == 'MESH':
                want.setdefault(ob.name, set()).update(_corners(ob))
            continue
        for ob, kind, ids in parse([n]):
            corners = _corners(ob)
            me = ob.data
            ids = None if ids is None else set(ids)
            if kind == "vtx":
                hit = {c for c in corners if ids is None or c[0] in ids}
            elif kind == "f":
                hit = {c for c in corners if ids is None or c[1] in ids}
            elif kind == "e":
                edges = [me.edges[i] for i in (ids if ids is not None else range(len(me.edges)))]
                keys = {tuple(sorted(e.vertices)) for e in edges}
                hit = set()
                for p in me.polygons:
                    for k in p.edge_keys:
                        if tuple(sorted(k)) in keys:
                            hit.update((v, p.index) for v in k)
            elif kind == "map":
                from ..operators import uv_modify
                bm = bmesh.new()
                bm.from_mesh(me)
                try:
                    uv = bm.loops.layers.uv.active
                    pts, _where = uv_modify.all_points(bm, uv) if uv is not None else ([], {})
                    picked = range(len(pts)) if ids is None else [i for i in ids if 0 <= i < len(pts)]
                    hit = {(lp.vert.index, lp.face.index) for i in picked for lp in pts[i]}
                finally:
                    bm.free()
            else:
                raise RuntimeError(f"polyListComponentConversion: {n} can't be converted to vertex faces")
            want.setdefault(ob.name, set()).update(hit)
    out = []
    for name, hits in want.items():
        out += [(name, v, f) for v, f in _corners(bpy.data.objects[name]) if (v, f) in hits]
    return out


def polyListComponentConversion(*args, **kwargs):
    """``polyListComponentConversion -toVertexFace`` (``-tvf``) of the given (or selected) components; everything
    else as before."""
    if not (kwargs.get("toVertexFace") or kwargs.get("tvf")):
        return _BASE["polyListComponentConversion"](*args, **kwargs)
    kw = dict(kwargs)
    kw.pop("toVertexFace", None)
    kw.pop("tvf", None)
    f = _Flags("polyListComponentConversion", kw)
    for long, short in (("fromVertex", "fv"), ("fromEdge", "fe"), ("fromFace", "ff"), ("fromUV", "fuv"),
                        ("fromVertexFace", "fvf")):
        f.get(long, short, False)
    f.done()
    names = list(_flatten(args)) or list(ls(sl=True) or [])
    return _vtxface_names(_to_vtxfaces(names), False)


def ConvertSelectionToVertexFaces(*args, **kwargs):
    """Select > Convert Selection > To Vertex Faces: the face corners of the selected components."""
    _runtime("ConvertSelectionToVertexFaces", args, kwargs)
    names = list(ls(sl=True) or [])
    if not names:
        return None
    items = _to_vtxfaces(names)
    if items:
        select_vtxfaces(items)
    return None


# --- UV Editor > Select > Back- / Front-Facing, Overlapping / Non-Overlapping ---------------------------------------------

def _uv_selection(cmd):
    from .cmds_select_ops import _uv_mode, selected_components
    comps = selected_components() if bpy.context.mode == 'EDIT_MESH' and _uv_mode() else []
    comps = [(ob, ids) for ob, kind, ids in comps if kind == "map"]
    if not comps:
        raise RuntimeError(f"{cmd}: select UVs")
    return comps


def _face_area(face, uv):
    pts = [lp[uv].uv for lp in face.loops]
    return 0.5 * sum(pts[i].x * pts[(i + 1) % len(pts)].y - pts[(i + 1) % len(pts)].x * pts[i].y
                     for i in range(len(pts)))


def _triangles(face, uv, shrink=1e-5):
    """The face's UV triangles (a fan), pulled ``shrink`` toward their centre so touching edges don't count."""
    pts = [lp[uv].uv.copy() for lp in face.loops]
    out = []
    for i in range(1, len(pts) - 1):
        tri = [pts[0], pts[i], pts[i + 1]]
        c = (tri[0] + tri[1] + tri[2]) / 3.0
        out.append([p + (c - p).normalized() * shrink if (c - p).length > shrink else c for p in tri])
    return out


def _overlapping_faces(bm, uv):
    """Faces whose UVs overlap another face's UVs."""
    faces = [f for f in bm.faces if not f.hide]
    data = []
    for f in faces:
        tris = _triangles(f, uv)
        us = [p.x for t in tris for p in t]
        vs = [p.y for t in tris for p in t]
        if tris:
            data.append((f, tris, (min(us), min(vs), max(us), max(vs))))
    hit = set()
    for i, (fa, ta, ba) in enumerate(data):
        for fb, tb, bb in data[i + 1:]:
            if ba[2] < bb[0] or bb[2] < ba[0] or ba[3] < bb[1] or bb[3] < ba[1]:
                continue
            if any(_geometry.intersect_tri_tri_2d(*a, *b) for a in ta for b in tb):
                hit.add(fa)
                hit.add(fb)
    return hit


def _uv_filter(cmd, pick, args, kwargs):
    """Keep the selected UVs on faces ``pick(bm, uv)`` returns; none found keeps the selection (Maya)."""
    from ..operators import uv_modify
    _runtime(cmd, args, kwargs)
    found = []
    for ob, ids in _uv_selection(cmd):
        bm = bmesh.from_edit_mesh(ob.data)
        uv = bm.loops.layers.uv.active
        if uv is None:
            continue
        pts, _where = uv_modify.all_points(bm, uv)
        faces = pick(bm, uv)
        keep = [i for i in ids if any(lp.face in faces for lp in pts[i])]
        found += [f"{ob.name}.map[{i}]" for i in keep]
    if found:
        _BASE["select"](found, replace=True)
    return None


def _front(bm, uv):
    return {f for f in bm.faces if not f.hide and _face_area(f, uv) > 0.0}


def _back(bm, uv):
    return {f for f in bm.faces if not f.hide and _face_area(f, uv) < 0.0}


def _not_overlapping(bm, uv):
    over = _overlapping_faces(bm, uv)
    return {f for f in bm.faces if not f.hide and f not in over}


def SelectUVBackFacingComponents(*args, **kwargs):
    """UV Editor > Select > Back-Facing: the selected UVs on faces wound clockwise in UV space."""
    return _uv_filter("SelectUVBackFacingComponents", _back, args, kwargs)


def SelectUVFrontFacingComponents(*args, **kwargs):
    """UV Editor > Select > Front-Facing: the selected UVs on faces wound counter-clockwise in UV space."""
    return _uv_filter("SelectUVFrontFacingComponents", _front, args, kwargs)


def SelectUVOverlappingComponents(*args, **kwargs):
    """UV Editor > Select > Overlapping: the selected UVs on faces whose UVs overlap another face's."""
    return _uv_filter("SelectUVOverlappingComponents", _overlapping_faces, args, kwargs)


def SelectUVNonOverlappingComponents(*args, **kwargs):
    """UV Editor > Select > Non-Overlapping: the selected UVs on faces no other face's UVs overlap."""
    return _uv_filter("SelectUVNonOverlappingComponents", _not_overlapping, args, kwargs)


# --- UV Editor > Modify > Orient Shells / Randomize Shells ----------------------------------------------------------------

def _shell_faces(bm, uv, ids, pts):
    """UV shells (face lists) holding the selected UVs ``ids``."""
    from .cmds_r6c_ops import _shells
    picked = {lp.face for i in ids for lp in pts[i]}
    shells = _shells(bm, [f for f in bm.faces if not f.hide], uv)
    return [s for s in shells if any(f in picked for f in s)]


def _box_area(points, angle):
    c, s = math.cos(angle), math.sin(angle)
    us = [p.x * c - p.y * s for p in points]
    vs = [p.x * s + p.y * c for p in points]
    return (max(us) - min(us)) * (max(vs) - min(vs))


def _orient_angle(points):
    """The counter-clockwise turn (radians, 0..90 degrees) giving ``points`` their smallest axis-aligned box; 0
    when none is smaller than the current one. Maya turns counter-clockwise like the kit's Orient Shells
    (uv_shells.orient_angle): a shell 30 degrees off goes 60 degrees on (GUI Maya 2027, parity 3000)."""
    hull = [points[i] for i in _geometry.convex_hull_2d(points)]
    best, best_area = 0.0, _box_area(points, 0.0)
    for i in range(len(hull)):
        d = hull[(i + 1) % len(hull)] - hull[i]
        if d.length < 1e-12:
            continue
        a = -math.atan2(d.y, d.x)
        a = a % (math.pi / 2)
        area = _box_area(points, a)
        if area < best_area * (1.0 - 1e-6):
            best, best_area = a, area
    return best


def _edit_shells(cmd, change, node_type, args, kwargs):
    """Run ``change(shells, uv)`` on the selected UVs' shells, a ``node_type`` history node per mesh; the UV
    selection stays."""
    from .cmds_poly_ops2 import finish, inputs
    from ..operators import uv_modify
    _runtime(cmd, args, kwargs)
    context = bpy.context
    for ob, ids in _uv_selection(cmd):
        before = inputs(ob)
        bm = bmesh.from_edit_mesh(ob.data)
        uv = bm.loops.layers.uv.active
        if uv is None:
            continue
        pts, _where = uv_modify.all_points(bm, uv)
        change(_shell_faces(bm, uv, ids, pts), uv)
        bmesh.update_edit_mesh(ob.data)
        ob.update_from_editmode()        # the mesh data commands read in edit mode (polyEditUV -q)
        finish(context, ob, before, node_type)
    return None


def polyEditUV(*args, **kwargs):
    """``polyEditUV`` while meshes are in edit mode (a UV selection): Blender lists no UV data of a mesh in edit
    mode, so the command runs in object mode on the selected UVs (or the given ones) and the component selection
    comes back after."""
    from .cmds_select_ops import _edit_objects
    if not _edit_objects():
        return _BASE["polyEditUV"](*args, **kwargs)
    sel = list(_BASE["ls"](sl=True) or [])
    names = list(_flatten(args)) or [n for n in sel if ".map[" in str(n)]
    _object_mode()
    try:
        return _BASE["polyEditUV"](*names, **kwargs) if names else _BASE["polyEditUV"](**kwargs)
    finally:
        if sel:
            _BASE["select"](sel, replace=True)


def _orient(shells, uv):
    for shell in shells:
        loops = [lp for f in shell for lp in f.loops]
        points = [lp[uv].uv.copy() for lp in loops]
        a = _orient_angle(points)
        if not a:
            continue
        lo = Vector((min(p.x for p in points), min(p.y for p in points)))
        hi = Vector((max(p.x for p in points), max(p.y for p in points)))
        c0 = (lo + hi) / 2.0
        cs, sn = math.cos(a), math.sin(a)
        for lp, p in zip(loops, points):
            d = p - c0
            lp[uv].uv = (c0.x + d.x * cs - d.y * sn, c0.y + d.x * sn + d.y * cs)


RANDOM_OFFSET = 0.1       # Randomize Shells: the largest move in U and in V


def _randomize(shells, uv):
    rng = random.Random()
    for shell in shells:
        du = rng.uniform(-RANDOM_OFFSET, RANDOM_OFFSET)
        dv = rng.uniform(-RANDOM_OFFSET, RANDOM_OFFSET)
        for f in shell:
            for lp in f.loops:
                p = lp[uv].uv
                lp[uv].uv = (p.x + du, p.y + dv)


def UVOrientShells(*args, **kwargs):
    """UV Editor > Modify > Orient Shells: each selected shell turned counter-clockwise to its smallest U / V
    aligned box (a polyLayoutUVN)."""
    return _edit_shells("UVOrientShells", _orient, "polyLayoutUV", args, kwargs)


def RandomizeShells(*args, **kwargs):
    """UV Editor > Modify > Randomize Shells: each selected shell moved by a random offset (a polyTweakUVN)."""
    return _edit_shells("RandomizeShells", _randomize, "polyTweakUV", args, kwargs)


# --- Modify > Snap Align Objects > Point to Point / 2 Points / 3 Points ---------------------------------------------------

def _picked_points():
    """[(object, vertex id)] of the selected vertices: objects in pick order, each one's in index order (Maya's
    ``ls -sl -fl``)."""
    from .cmds_select_ops import parse
    out = []
    for name in _BASE["ls"](sl=True, fl=True) or []:
        if ".vtx[" not in str(name):
            continue
        for ob, _kind, ids in parse([name]):
            out += [(ob, i) for i in (ids if ids is not None else range(len(ob.data.vertices)))]
    return out


def _snap_points(cmd, count, args, kwargs):
    from ..operators import snap_align
    _runtime(cmd, args, kwargs)
    picked = _picked_points()
    if len(picked) < 2 * count:
        raise RuntimeError(f"{cmd}: select {count} point(s) on the object to move, then {count} on the target")
    for ob in {o for o, _i in picked}:
        if ob.mode == 'EDIT':
            ob.update_from_editmode()
    src, dst = picked[:count], picked[-count:]
    mover = src[0][0]
    if any(o != mover for o, _i in src) or any(o == mover for o, _i in dst):
        raise RuntimeError(f"{cmd}: the first {count} point(s) and the last {count} must be on two objects")

    def world(o, i):
        return o.matrix_world @ o.data.vertices[i].co
    m = snap_align.points_transform([world(o, i) for o, i in src], [world(o, i) for o, i in dst])
    new = m @ mover.matrix_world
    if count == 1 or mover.parent is not None or _shim.pivot_vector(mover).length > 1e-9:
        mover.matrix_world = new
        return None
    # Maya: the pivot goes back to the origin, the translate keeps the first point's place
    first = mover.data.vertices[src[0][1]].co
    loc = world(*dst[0]) - first
    dl = new.translation - loc
    mover.delta_location = dl
    mover.matrix_world = new
    mover.location = loc
    mover[_shim.PIVOT_PROP] = [0.0, 0.0, 0.0, *dl]
    return None


def SnapPointToPoint(*args, **kwargs):
    """Modify > Snap Align Objects > Point to Point: the first object moves so its point lands on the last point."""
    return _snap_points("SnapPointToPoint", 1, args, kwargs)


def Snap2PointsTo2Points(*args, **kwargs):
    """Modify > Snap Align Objects > 2 Points to 2 Points: move and turn so the two points line up."""
    return _snap_points("Snap2PointsTo2Points", 2, args, kwargs)


def Snap3PointsTo3Points(*args, **kwargs):
    """Modify > Snap Align Objects > 3 Points to 3 Points: move and turn so the three points line up."""
    return _snap_points("Snap3PointsTo3Points", 3, args, kwargs)
