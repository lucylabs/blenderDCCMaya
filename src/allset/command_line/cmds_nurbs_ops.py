# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: NURBS primitives, NURBS to polygons, type curves and partial history.

- ``sphere`` / ``cylinder`` / ``cone`` / ``torus`` / ``nurbsPlane`` / ``nurbsCube`` / ``circle`` / ``nurbsSquare`` =
  Create > NURBS Primitives (``prim_history.create_object``, the menu's builder) with the command's flags as the
  makeNurb* node's attributes. The commands' own default axis (sphere / cylinder / cone / torus / nurbsPlane: X;
  circle / nurbsSquare normal: Z) differs from the menu's Y.
- ``nurbsToPoly`` = Modify > Convert > NURBS to Polygons: ``-format 3`` (Control Points) gives the CV hull (one vertex
  per CV, Maya's u-major order, quads or ``-pt 0`` triangles); the other formats give the surface as Blender
  tessellates it (Maya's tolerance / count / general tessellation isn't reproduced). New transform nurbsToPolyN.
- ``textCurves -t Hi [-f font]`` = Create > Type as curves: Text_Hi_1 > Char_H_1 (at the character's advance) >
  curveN per outline, in Maya's XY plane; the font is fontconfig's match for Maya's default Times New Roman
  (Blender's own font when none is found), one Blender unit per em.
- ``bakePartialHistory -prePostDeformers`` / ``-preDeformers`` = Edit > Delete by Type > Non-Deformer History
  (``history.delete_history``: All non-deformer history / History before deformers only).

Loaded by cmds_shim.py (``__all__`` are new commands)."""

import os
import subprocess

import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

# Maya flag -> makeNurb* node attribute; a converter returning a dict sets several attributes
_XYZ = "XYZ"


def _xyz(prefix):
    return lambda v: {prefix + a: float(x) for a, x in zip(_XYZ, v)}


_NURBS_FLAGS = {("radius", "r"): "radius", ("sections", "s"): "sections", ("spans", "nsp"): "spans",
                ("degree", "d"): "degree", ("heightRatio", "hr"): "heightRatio", ("sweep", "sw"): "sweep",
                ("startSweep", "ssw"): "startSweep", ("endSweep", "esw"): "endSweep",
                ("width", "w"): "width", ("lengthRatio", "lr"): "lengthRatio",
                ("patchesU", "u"): "patchesU", ("patchesV", "v"): "patchesV",
                ("sideLength1", "sl1"): "sideLength1", ("sideLength2", "sl2"): "sideLength2",
                ("spansPerSide", "sps"): "spansPerSide", ("minorSweep", "msw"): "minorSweep",
                ("axis", "ax"): _xyz("axis"), ("pivot", "p"): _xyz("pivot"),
                ("normal", "nr"): _xyz("normal"), ("center", "c"): _xyz("center")}
# the commands' defaults that differ from the Create menu's node values
_COMMAND_DEFAULTS = {
    'NURBS_SPHERE': _xyz("axis")((1, 0, 0)), 'NURBS_CYLINDER': _xyz("axis")((1, 0, 0)),
    'NURBS_CONE': _xyz("axis")((1, 0, 0)), 'NURBS_TORUS': {**_xyz("axis")((1, 0, 0)), "heightRatio": 2.0},
    'NURBS_PLANE': _xyz("axis")((1, 0, 0)), 'NURBS_CIRCLE': _xyz("normal")((0, 0, 1)),
    'NURBS_SQUARE': _xyz("normal")((0, 0, 1)),
}
_IGNORED = (("constructionHistory", "ch"), ("object", "o"), ("polygon", "po"), ("tolerance", "tol"),
            ("useTolerance", "ut"), ("caching", "cch"), ("nodeState", "nds"), ("fixCenter", "fc"),
            ("first", "fi"))


def _nurbs_command(kind, cmd):
    def command(*args, **kwargs):
        from ..operators import prim_history, prim_shapes
        f = _Flags(cmd, kwargs)
        name = f.get("name", "n")
        for flags in _IGNORED:
            f.get(*flags)
        values = dict(_COMMAND_DEFAULTS.get(kind, {}))
        for flags, attr in _NURBS_FLAGS.items():
            v = f.get(*flags)
            if v is not None:
                values.update(attr(v) if callable(attr) else {attr: v})
        f.done()
        if args:
            raise RuntimeError(f"{cmd}: editing an existing node is not supported")
        node_type = prim_history.KIND_NODES[kind][0]
        known = prim_shapes.defaults(node_type)
        bad = sorted(k for k in values if k not in known and k not in _COMMAND_DEFAULTS.get(kind, {}))
        if bad:
            raise TypeError(f"{cmd}: Invalid flag '{bad[0]}'")
        values = {k: v for k, v in values.items() if k in known}
        context = bpy.context
        if context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        ob = prim_history.create_object(context, kind, values)
        _shim.new_rotation_mode(ob)
        node = prim_history.node_dict(prim_history.owner_of(ob))["name"]
        if name:
            _shim.set_name(ob, str(name))
        _shim._view_layer()
        _shim._select_only([ob])
        return [ob.name, node]
    command.__name__ = cmd
    command.__doc__ = f"``{cmd}`` = Create > NURBS Primitives ({kind}) with the command's flags; [transform, node]."
    return command


sphere = _nurbs_command('NURBS_SPHERE', "sphere")
cylinder = _nurbs_command('NURBS_CYLINDER', "cylinder")
cone = _nurbs_command('NURBS_CONE', "cone")
torus = _nurbs_command('NURBS_TORUS', "torus")
nurbsPlane = _nurbs_command('NURBS_PLANE', "nurbsPlane")
nurbsCube = _nurbs_command('NURBS_CUBE', "nurbsCube")
circle = _nurbs_command('NURBS_CIRCLE', "circle")
nurbsSquare = _nurbs_command('NURBS_SQUARE', "nurbsSquare")


# --- nurbsToPoly -----------------------------------------------------------------------------------------------------

def _greville(n, degree, periodic):
    """Parameter of each CV (its Greville abscissa) on Maya's uniform knots: open = clamped 0 .. spans, periodic =
    CV j at j - (degree - 1) / 2."""
    if periodic:
        return [j - (degree - 1) / 2.0 for j in range(n)]
    spans = n - degree
    knots = [0.0] * degree + [float(i) for i in range(spans + 1)] + [float(spans)] * degree
    return [sum(knots[i:i + degree]) / degree for i in range(n)]


def _cv_hull(ob, triangles):
    """bmesh of the CV hull of ``ob``'s first NURBS surface patch, world space: vertex u * nv + v (Maya's order)."""
    import bmesh
    sp = ob.data.splines[0]
    pu, pv = sp.point_count_u, sp.point_count_v
    mw = ob.matrix_world
    bm = bmesh.new()
    # a periodic direction: Maya's CV 0 is the kit's point (0 - (degree - 1)) mod n (Maya's periodic knots start at
    # -(degree - 1); checked against Maya for the sphere's V)
    su = (sp.order_u - 2) if sp.use_cyclic_u else 0
    sv = (sp.order_v - 2) if sp.use_cyclic_v else 0
    verts = [bm.verts.new(mw @ Vector(sp.points[((v - sv) % pv) * pu + (u - su) % pu].co[:3]))
             for u in range(pu) for v in range(pv)]
    bm.verts.index_update()
    uv_layer = bm.loops.layers.uv.new("map1")
    gu = _greville(pu, sp.order_u - 1, sp.use_cyclic_u)
    gv = _greville(pv, sp.order_v - 1, sp.use_cyclic_v)
    rows = range(pu if sp.use_cyclic_u else pu - 1)
    cols = range(pv if sp.use_cyclic_v else pv - 1)
    for u in rows:
        for v in cols:
            u1, v1 = (u + 1) % pu, (v + 1) % pv
            corners = [(u, v), (u, v1), (u1, v1), (u1, v)]
            quads = [corners] if not triangles else [corners[:3], [corners[0], corners[2], corners[3]]]
            for quad in quads:
                fv = [verts[a * pv + b] for a, b in quad]
                for e in zip(fv, fv[1:] + fv[:1]):      # Maya's edge order: along the face from its first corner
                    if e[0] is not e[1] and bm.edges.get(e) is None:
                        bm.edges.new(e)
                try:
                    face = bm.faces.new(fv)
                except ValueError:          # a face with the same vertices exists (degenerate pole rows)
                    continue
                for loop, (a, b) in zip(face.loops, quad):
                    loop[uv_layer].uv = (gu[a], gv[b])     # a wrap-around corner shares the first CV's UV
    return bm


def nurbsToPoly(*args, **kwargs):
    """``nurbsToPoly nurbsSphere1 -f 3 -pt 1`` = Modify > Convert > NURBS to Polygons: a new mesh nurbsToPolyN (the
    surface stays); returns [transform]."""
    import bmesh
    f = _Flags("nurbsToPoly", kwargs)
    fmt = int(f.get("format", "f", 1))
    ptype = int(f.get("polygonType", "pt", 0))
    name = f.get("name", "n")
    for long, short in (("constructionHistory", "ch"), ("object", "o"), ("polygonCount", "pc"),
                        ("chordHeight", "cht"), ("chordHeightRatio", "chr"), ("delta", "d"), ("edgeSwap", "es"),
                        ("fractionalTolerance", "ft"), ("minEdgeLength", "mel"), ("matchNormalDir", "mnd"),
                        ("normalsReversed", "nr"), ("uType", "ut"), ("uNumber", "un"), ("vType", "vt"),
                        ("vNumber", "vn"), ("useChordHeight", "uch"), ("useChordHeightRatio", "ucr"),
                        ("explicitTessellationAttributes", "ett"), ("curvatureTolerance", "cvt"),
                        ("useSurfaceShader", "uss"), ("mergeTolerance", "mrt"), ("smoothEdge", "se"),
                        ("smoothEdgeRatio", "ser"), ("polygon", "po")):
        f.get(long, short)
    f.done()
    obs = _shim._objects(args)
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    made = []
    for src in obs:
        if src.type != 'SURFACE' or not src.data.splines:
            raise RuntimeError(f"nurbsToPoly: {src.name} is not a NURBS surface")
        if fmt == 3:
            bm = _cv_hull(src, ptype == 0)
        else:
            dg = context.evaluated_depsgraph_get()
            ev = src.evaluated_get(dg)
            me = ev.to_mesh()
            bm = bmesh.new()
            bm.from_mesh(me)
            ev.to_mesh_clear()
            bm.transform(src.matrix_world)
            if ptype == 0:
                bmesh.ops.triangulate(bm, faces=bm.faces[:])
        mesh = bpy.data.meshes.new("nurbsToPolyShape")
        bm.to_mesh(mesh)
        bm.free()
        ob = bpy.data.objects.new("nurbsToPoly", mesh)
        (context.collection or context.scene.collection).objects.link(ob)
        from ..operators import naming, material
        naming.apply_maya_name(ob, "nurbsToPoly")
        _shim.new_rotation_mode(ob)
        if material.maya_materials():
            material.give_default(ob)
        if name:
            _shim.set_name(ob, str(name))
        made.append(ob)
    _shim._view_layer()
    _shim._select_only(made)
    return [o.name for o in made]


# --- textCurves ----------------------------------------------------------------------------------------------------

_FONT_CACHE = {}
MAYA_FONT = "Times New Roman"


def _font_path(family):
    """fontconfig's file for ``family`` (Maya asks the system for its font), or None."""
    if family in _FONT_CACHE:
        return _FONT_CACHE[family]
    path = None
    try:
        out = subprocess.run(["fc-match", "-f", "%{file}", family], capture_output=True, text=True, timeout=5)
        if out.returncode == 0 and os.path.isfile(out.stdout.strip()):
            path = out.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    _FONT_CACHE[family] = path
    return path


def _glyph_curves(text, font):
    """Bezier splines of ``text`` laid out by Blender (font units: one Blender unit per text size)."""
    cu = bpy.data.curves.new("allset_textTmp", 'FONT')
    cu.body = text
    if font is not None:
        cu.font = font
    ob = bpy.data.objects.new("allset_textTmp", cu)
    bpy.context.scene.collection.objects.link(ob)
    try:
        dg = bpy.context.evaluated_depsgraph_get()
        curve = ob.evaluated_get(dg).to_curve(dg)
        out = [[(tuple(p.handle_left), tuple(p.co), tuple(p.handle_right)) for p in sp.bezier_points]
               for sp in curve.splines]
    finally:
        bpy.data.objects.remove(ob)
        bpy.data.curves.remove(cu)
    return out


def _group(name, parent=None, location=(0.0, 0.0, 0.0)):
    from ..operators import create
    ob = create.create(bpy.context, 'EMPTY_GROUP')
    _shim.new_rotation_mode(ob)
    _shim.set_name(ob, name, shape=False)
    if parent is not None:
        ob.parent = parent
    ob.location = location
    return ob


def _unique_suffix(base):
    """Maya's <base>_1, <base>_2 ...: the first number no node has."""
    taken = {o.name for o in bpy.data.objects}
    n = 1
    while f"{base}_{n}" in taken:
        n += 1
    return f"{base}_{n}"


def textCurves(*args, **kwargs):
    """``textCurves -t Hi [-f font]``: Text_Hi_1 holding a Char_<c>_1 group per character (at its advance) with a
    curve per outline (curve1, curve2 ...); selected; returns [top group, makeTextCurves node name]."""
    from ..operators import naming
    f = _Flags("textCurves", kwargs)
    text = f.get("text", "t")
    family = f.get("font", "f")
    f.get("name", "n")
    f.get("object", "o")
    f.get("constructionHistory", "ch")
    f.done()
    if text is None:
        text = " ".join(str(a) for a in _flatten(args)) or "Maya"
    text = str(text)
    family = str(family).split("|", 1)[0] if family else MAYA_FONT
    path = _font_path(family)
    font = bpy.data.fonts.load(path, check_existing=True) if path else None
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    k = _shim.linear_factor()
    full = _glyph_curves(text, font)
    top = _group(_unique_suffix("Text_" + "".join(c if c.isalnum() else "_" for c in text)))
    curves, i = [], 0
    for ch in text:
        if ch.isspace():
            continue
        alone = _glyph_curves(ch, font)
        if not alone:
            continue
        laid = full[i:i + len(alone)]
        i += len(alone)
        # the character's advance: where its first outline sits in the line minus where it sits alone
        dx = (laid[0][0][1][0] - alone[0][0][1][0]) if laid else 0.0
        label = ch if ch.isalnum() else "_"
        grp = _group(_unique_suffix(f"Char_{label}"), top, _shim.from_maya((dx * k, 0.0, 0.0)))
        for spline in alone:
            data = bpy.data.curves.new("curveShape", 'CURVE')
            data.dimensions = '3D'
            sp = data.splines.new('BEZIER')
            sp.bezier_points.add(len(spline) - 1)
            for bp, (hl, co, hr) in zip(sp.bezier_points, spline):
                bp.handle_left_type = bp.handle_right_type = 'FREE'
                bp.handle_left = _shim.from_maya((hl[0] * k, hl[1] * k, 0.0))
                bp.co = _shim.from_maya((co[0] * k, co[1] * k, 0.0))
                bp.handle_right = _shim.from_maya((hr[0] * k, hr[1] * k, 0.0))
            sp.use_cyclic_u = True
            ob = bpy.data.objects.new("curve", data)
            (context.collection or context.scene.collection).objects.link(ob)
            naming.apply_maya_name(ob, "curve")
            _shim.new_rotation_mode(ob)
            ob.parent = grp
            curves.append(ob)
    store = context.scene.get("allset_text_curves_count", 0) + 1
    context.scene["allset_text_curves_count"] = store
    top["allset_text_curves_node"] = f"makeTextCurves{store}"
    _shim._view_layer()
    _shim._select_only([top])
    return [top.name, top["allset_text_curves_node"]]


# --- bakePartialHistory --------------------------------------------------------------------------------------------

def bakePartialHistory(*args, **kwargs):
    """``bakePartialHistory -prePostDeformers`` = Delete Non-Deformer History (all non-deformer history);
    ``-preDeformers`` (and the default) = only the history above the first deformer. Returns the objects' names."""
    from ..operators import history
    f = _Flags("bakePartialHistory", kwargs)
    ppt = f.get("prePostDeformers", "ppt", False)
    f.get("preDeformers", "pre", False)
    f.get("preCache", "pc", False)
    query = f.get("query", "q", False)
    f.done()
    obs = _shim._objects(args)
    if query:
        from ..marking import rmb_nodes
        return [n for ob in obs for n, *_r in rmb_nodes.input_nodes(ob)] or None
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    history.delete_history(context, obs, non_deformer=True, before_only=not ppt, share=True)
    _shim._view_layer()
    return [o.name for o in obs]


__all__ = ["sphere", "cylinder", "cone", "torus", "nurbsPlane", "nurbsCube", "circle", "nurbsSquare",
           "nurbsToPoly", "textCurves", "bakePartialHistory"]
