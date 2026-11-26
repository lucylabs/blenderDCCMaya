# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: NURBS primitives, NURBS to polygons, type curves and partial history.

- ``sphere`` / ``cylinder`` / ``cone`` / ``torus`` / ``nurbsPlane`` / ``nurbsCube`` / ``circle`` / ``nurbsSquare`` =
  Create > NURBS Primitives (``prim_history.create_object``, the menu's builder) with the command's flags as the
  makeNurb* node's attributes. The commands' own default axis (sphere / cylinder / cone / torus / nurbsPlane: X;
  circle / nurbsSquare normal: Z) differs from the menu's Y.
- ``nurbsToPoly`` = Modify > Convert > NURBS to Polygons: ``-format 3`` (Control Points) gives the CV hull (one vertex
  per CV, Maya's u-major order, quads or ``-pt 0`` triangles); ``-format 0`` (Count, ``-pc``) and ``-format 2``
  (General: ``-ut`` / ``-vt`` 3 (and 1, Maya's "in 3D" spacing not modelled) = ``-un`` / ``-vn`` segments per span,
  2 = per surface) sample the surface on a
  parameter grid (Maya's counts; poles merged; Maya's vertex order isn't reproduced); ``-format 1`` (Standard fit,
  chord height) gives the surface as Blender tessellates it. New transform nurbsToPolyN.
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
            old = ob.name
            _shim.set_name(ob, str(name))
            if kind == 'NURBS_SQUARE':
                # Maya names the four side curves after the square: nurbsSquare -n sq = topsq / leftsq ...
                for child in list(ob.children):
                    side = next((s for s in ("top", "left", "bottom", "right") if child.name == s + old), None)
                    if side is not None:
                        _shim.set_name(child, side + ob.name)
                        if child.data is not None and child.data.users == 1:
                            child.data.name = side + ob.name + "Shape"
            if ob.data is not None and ob.data.users == 1:
                # Maya names the new shape <name>Shape (circle -n c0: c0Shape, not a rename's cShape0)
                taken = {d.name for d in bpy.data.curves if d is not ob.data}
                shape, n = f"{ob.name}Shape", 1
                while shape in taken:
                    shape, n = f"{ob.name}Shape{n}", n + 1
                ob.data.name = shape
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
    # a periodic direction: Blender's point 0 is Maya's CV 0 (prim_nurbs._finish writes the primitives so)
    su = sv = 0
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


def _spans_breaks(knots, degree):
    a, b = knots[degree - 1], knots[len(knots) - degree]
    return sorted({round(k, 12) for k in knots if a - 1e-12 <= k <= b + 1e-12})


def _iso_params(s, direction, kind, number):
    """Parameters of the tessellation lines along one direction (nurbsToPoly -f 2): uType 3 (and 1) = ``number``
    segments per span (evenly in each span), 2 = ``number`` segments over the whole surface."""
    knots = s.knots_u if direction == "U" else s.knots_v
    degree = s.degree_u if direction == "U" else s.degree_v
    brk = _spans_breaks(knots, degree)
    number = max(1, int(number))
    if kind != 2:
        return [a + (b - a) * i / number for a, b in zip(brk, brk[1:]) for i in range(number)] + [brk[-1]]
    a, b = brk[0], brk[-1]
    return [a + (b - a) * i / number for i in range(number + 1)]


def _count_params(s, quads):
    """nurbsToPoly -f 0 (Count): about ``quads`` quads, split between U and V by the mean isoparm lengths (Maya's
    split: a radius-2 sphere at 200 triangles gives 9 x 11)."""
    import math
    (a, b), (c, d) = s.domain_u(), s.domain_v()

    def mean_length(along_u):
        total = 0.0
        for k in range(9):
            t = (c + (d - c) * k / 8) if along_u else (a + (b - a) * k / 8)
            pts = [s.point(a + (b - a) * i / 48, t) if along_u else s.point(t, c + (d - c) * i / 48)
                   for i in range(49)]
            total += sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
        return total / 9.0
    lu, lv = mean_length(True), mean_length(False)
    nu = max(1, int(round(math.sqrt(quads * lu / lv)))) if lv > 1e-12 else max(1, quads)
    nv = max(1, int(round(quads / nu)))
    return [a + (b - a) * i / nu for i in range(nu + 1)], [c + (d - c) * j / nv for j in range(nv + 1)]


def _has_pole(s, us, vs):
    """True when a boundary line of the grid collapses to a point (a sphere's or cone's pole)."""
    import math
    for line in ([(us[0], v) for v in vs], [(us[-1], v) for v in vs], [(u, vs[0]) for u in us],
                 [(u, vs[-1]) for u in us]):
        p0 = s.point(*line[0])
        if all(math.dist(p0, s.point(*q)) < 1e-6 for q in line[1:]):
            return True
    return False


def _grid_mesh(s, us, vs, triangles):
    """bmesh of Surf ``s`` (world space) sampled on the parameter grid us x vs: a periodic direction drops its last
    line, coinciding points (poles) are merged, quads with a merged edge become triangles."""
    import bmesh
    if s.periodic_u:
        us = us[:-1]
    if s.periodic_v:
        vs = vs[:-1]
    bm = bmesh.new()
    verts, grid = [], []
    for u in us:
        row = []
        for v in vs:
            p = Vector(s.point(u, v))
            hit = next((x for x in (row[-1:] + (grid[-1] if grid else [])) if (x.co - p).length < 1e-6), None)
            if hit is None:
                hit = bm.verts.new(p)
                verts.append(hit)
            row.append(hit)
        grid.append(row)
    nu, nv = len(us), len(vs)
    for i in range(nu if s.periodic_u else nu - 1):
        for j in range(nv if s.periodic_v else nv - 1):
            i1, j1 = (i + 1) % nu, (j + 1) % nv
            quad = [grid[i][j], grid[i1][j], grid[i1][j1], grid[i][j1]]     # Maya's winding
            ring = [x for k, x in enumerate(quad) if x is not quad[k - 1]]
            if len(set(ring)) < 3:
                continue
            faces = [ring] if not triangles or len(ring) == 3 else [ring[:3], [ring[0], ring[2], ring[3]]]
            for fv in faces:
                try:
                    bm.faces.new(fv)
                except ValueError:
                    pass
    return bm


def _quadtree_order(nu, nv):
    """Maya's order of a quad tessellation of an nu x nv grid of an open surface (nurbsToPoly General / Count, quads):
    the whole patch is split recursively along its longer index direction (V on a tie) at the lower half (n // 2);
    a split makes the two end points of the cut (the one on the face's earlier edge first) and keeps the face id on
    the part holding the (max u, max v) corner, the other part becoming the next face id, which is split first.
    Returns (grid points [(i, j)] in creation order, faces as lists of indices into it)."""
    import sys
    pts = [(0, 0), (nu, 0), (nu, nv), (0, nv)]
    index = {c: k for k, c in enumerate(pts)}
    faces = [[0, 1, 2, 3]]

    def vert(c):
        if c not in index:
            index[c] = len(pts)
            pts.append(c)
        return index[c]

    def split(fi):
        f = faces[fi]
        cs = [pts[k] for k in f]
        i0, i1 = min(c[0] for c in cs), max(c[0] for c in cs)
        j0, j1 = min(c[1] for c in cs), max(c[1] for c in cs)
        ni, nj = i1 - i0, j1 - j0
        if ni <= 1 and nj <= 1:
            return
        along_v = nj >= ni
        at = j0 + nj // 2 if along_v else i0 + ni // 2
        axis = 0 if along_v else 1          # a cut edge runs along v (same i) / along u (same j)
        k = next(e for e in range(4) if pts[f[e]][axis] == pts[f[(e + 1) % 4]][axis])

        def mid(e):
            c = pts[f[e]]
            return (c[0], at) if along_v else (at, c[1])
        ma, mb = vert(mid(k)), vert(mid(k + 2))
        a = [f[k], ma, mb, f[(k + 3) % 4]]
        b = [ma, f[k + 1], f[k + 2], mb]
        if k == 1:
            a = a[3:] + a[:3]
        keep, new = (a, b) if any(pts[x] == (i1, j1) for x in a) else (b, a)
        faces[fi] = keep
        faces.append(new)
        split(len(faces) - 1)
        split(fi)

    limit = sys.getrecursionlimit()
    sys.setrecursionlimit(max(limit, 4 * (nu + nv) + 1000))
    try:
        split(0)
    finally:
        sys.setrecursionlimit(limit)
    return pts, faces


def _quadtree_mesh(s, us, vs):
    """bmesh of open Surf ``s`` (world space) on the parameter grid us x vs, vertices and faces in Maya's order
    (``_quadtree_order``); edges in face order."""
    import bmesh
    pts, faces = _quadtree_order(len(us) - 1, len(vs) - 1)
    bm = bmesh.new()
    verts = [bm.verts.new(Vector(s.point(us[i], vs[j]))) for i, j in pts]
    for f in faces:
        fv = [verts[k] for k in f]
        for e in zip(fv, fv[1:] + fv[:1]):
            if bm.edges.get(e) is None:
                bm.edges.new(e)
        bm.faces.new(fv)
    return bm


def nurbsToPoly(*args, **kwargs):
    """``nurbsToPoly nurbsSphere1 -f 3 -pt 1`` = Modify > Convert > NURBS to Polygons: a new mesh nurbsToPolyN (the
    surface stays); returns [transform]."""
    import bmesh
    f = _Flags("nurbsToPoly", kwargs)
    fmt = int(f.get("format", "f", 1))
    ptype = int(f.get("polygonType", "pt", 0))
    name = f.get("name", "n")
    count = int(f.get("polygonCount", "pc", 200))
    ut, un = int(f.get("uType", "ut", 3)), int(f.get("uNumber", "un", 3))
    vt, vn = int(f.get("vType", "vt", 3)), int(f.get("vNumber", "vn", 3))
    for long, short in (("constructionHistory", "ch"), ("object", "o"),
                        ("chordHeight", "cht"), ("chordHeightRatio", "chr"), ("delta", "d"), ("edgeSwap", "es"),
                        ("fractionalTolerance", "ft"), ("minEdgeLength", "mel"), ("matchNormalDir", "mnd"),
                        ("normalsReversed", "nr"), ("useChordHeight", "uch"), ("useChordHeightRatio", "ucr"),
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
        elif fmt in (0, 2):
            from ..operators import surfaces_maya
            srf = surfaces_maya.read_surface(src)
            if fmt == 0:
                us, vs = _count_params(srf, count // 2 if ptype == 0 else count)
            else:
                us, vs = _iso_params(srf, "U", ut, un), _iso_params(srf, "V", vt, vn)
            if ptype == 1 and not (srf.periodic_u or srf.periodic_v) and not _has_pole(srf, us, vs):
                bm = _quadtree_mesh(srf, us, vs)
            else:
                bm = _grid_mesh(srf, us, vs, ptype == 0)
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


def _em_factor(path):
    """Blender lays text out in units of the font's bounding-box height (head yMax - yMin), Maya in ems: the factor
    from Blender's units to ems, read from the TrueType / OpenType ``head`` table (1.0 when it can't be read)."""
    import struct
    try:
        with open(path, "rb") as fh:
            data = fh.read()
        base = struct.unpack(">I", data[12:16])[0] if data[:4] == b"ttcf" else 0     # a collection: its first font
        n = struct.unpack(">H", data[base + 4:base + 6])[0]
        for i in range(n):
            at = base + 12 + 16 * i
            tag, _sum, off, _len = struct.unpack(">4sIII", data[at:at + 16])
            if tag == b"head":
                upem = struct.unpack(">H", data[off + 18:off + 20])[0]
                y_min, y_max = struct.unpack(">h", data[off + 38:off + 40])[0], struct.unpack(">h", data[off + 42:off + 44])[0]
                return (y_max - y_min) / upem if upem and y_max > y_min else 1.0
    except (OSError, TypeError, struct.error):
        pass
    return 1.0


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
    k = _shim.linear_factor() * (_em_factor(path) if path else 1.0)     # glyphs in ems, as Maya's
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
