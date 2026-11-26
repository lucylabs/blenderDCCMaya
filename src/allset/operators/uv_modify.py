# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya UV Editor Modify commands.

Distribute UVs, Match Grid, Layout Along, Stack Similar Shells, Map Border, Straighten Border and Unitize, with the
default options. Shells and Maya UVs (points: loops of one vertex sharing one coordinate, ordered by first loop index = Maya's UV
index for meshes built face by face) come from operators/uv_shells.py. Modify > Symmetrize is not here: Maya's
symmetrizeUV only acts after the Symmetrize UV tool's seam pick.
"""

import math

import bmesh
import bpy
from bpy.props import BoolProperty, EnumProperty, FloatProperty, IntProperty
from mathutils import Vector

from .. import compat, undo_steps
from . import uv_shells
from .uv_shells import _index_loops, _meshes, shells, target_shells, uv_points
from .uv_tools import NUDGE, sync, uv_bounds

GRID = 256                 # Match Grid default: 256 x 256
STACK_TOLERANCE = 0.1      # Stack Similar default tolerance 0.1
GAP_TOLERANCE = 5          # Straighten Border default gap tolerance 5


# --- Maya UVs ------------------------------------------------------------------------------------------------

PROJECTED = "allset_uv_projected"    # face int attribute: 1 = the face's UVs were made by a UV projection


def ensure_projected(me):
    """The ``PROJECTED`` face attribute on mesh ``me``: made before a projection takes BMesh references (adding a
    layer later would invalidate them)."""
    if me.attributes.get(PROJECTED) is None:
        me.attributes.new(PROJECTED, 'INT', 'FACE')


def mark_projected(bm, faces, rank=1):
    """Note that ``faces`` got new UVs from a projection (Maya numbers those UVs anew, face corner by face corner;
    ``rank`` > 1: after the faces of lower rank, UV > Automatic's planes); needs the layer made by
    ``ensure_projected``."""
    layer = bm.faces.layers.int.get(PROJECTED)
    if layer is None:
        return
    born = bm.loops.layers.int.get(CUT_BORN)
    for f in faces:
        f[layer] = rank
        if born is not None:
            for lp in f.loops:
                lp[born] = 0


# Cut UV Edges on projected faces (polyMapCut): Maya keeps the projection's UV ids and numbers the UVs the cut makes
# after every other UV, in cut order. A loop int attribute holds that order (0 = not made by a cut); a projection
# clears it again.
CUT_BORN = "allset_uv_cut_born"


def cut_born_layer(bm):
    """The ``CUT_BORN`` loop layer of ``bm`` (made when missing)."""
    return bm.loops.layers.int.get(CUT_BORN) or bm.loops.layers.int.new(CUT_BORN)


# Delete UVs (polyMapDel): Blender keeps a UV on every face corner, so a face without UVs is noted in a face int
# attribute per UV set (its corners collapse to 0,0). A face counts as unmapped while it is noted and its corners
# still sit on one spot: a later projection maps it again.
UNMAPPED = "allset_uv_unmapped_"


def mark_unmapped(bm, uv, faces):
    """Note ``faces`` as having no UVs in UV set ``uv`` (a BMesh UV layer). Adding a layer invalidates BMesh
    references, so the faces are taken by index."""
    name = UNMAPPED + uv.name
    bm.faces.index_update()
    ids = [f.index for f in faces]
    layer = bm.faces.layers.int.get(name) or bm.faces.layers.int.new(name)
    bm.faces.ensure_lookup_table()
    for i in ids:
        bm.faces[i][layer] = 1


def unmapped_faces(me, layer=None):
    """Polygon indices of mesh ``me`` without UVs in ``layer`` (the active UV set)."""
    layer = layer or me.uv_layers.active
    attr = me.attributes.get(UNMAPPED + layer.name) if layer is not None else None
    if attr is None or attr.domain != 'FACE':
        return set()
    data = layer.uv
    out = set()
    for p, d in zip(me.polygons, attr.data):
        if d.value:
            first = data[p.loop_start].vector
            if all((data[li].vector - first).length < 1e-9 for li in p.loop_indices):
                out.add(p.index)
    return out


def maya_order(pts, vert_of, projected=None, corner=None, born=None):
    """Maya's UV-index order of UV groups ``pts`` (already in first-corner order): each vertex's first UV takes the
    vertex's place (a fresh plane / cube: map id = vertex id), the extra seam UVs follow in first-corner order; UVs
    of projected faces (``projected(loop)``: polyPlanarProjection & co. make new UVs) come last, by rank (the
    value ``projected`` gives, ``mark_projected``), then in first-corner order; with ``corner(loop)`` (the face
    corner's place in mesh order) a UV takes the place of its lowest (rank, corner) among its corners. With
    ``born(loop)`` (the ``CUT_BORN`` order), projected UVs a cut made come after all others, in cut order, and the
    UV they split off keeps its place."""
    first = {}
    extra = []
    late = []
    cut = []
    for ls in pts:
        if projected is not None and projected(ls[0]):
            late.append(ls)
            continue
        v = vert_of(ls[0])
        if v in first:
            extra.append(ls)
        else:
            first[v] = ls
    if projected is not None and corner is not None:
        # numbered at its first corner in (rank, face corner) order: a projection that ranks each face
        # (UV > Automatic: Maya's shell and flood-fill order) numbers face by face
        if born is not None:
            cut = [ls for ls in late if all(born(lp) > 0 for lp in ls)]
            late = [ls for ls in late if not all(born(lp) > 0 for lp in ls)]
        split = {}          # (vertex, rank) -> corners of the cut UVs split off there
        for ls in cut:
            split.setdefault((vert_of(ls[0]), projected(ls[0])), []).extend(ls)

        def place(ls):
            own = [lp for lp in ls if projected(lp)]
            more = split.get((vert_of(ls[0]), projected(ls[0])), ())
            return min((projected(lp), corner(lp)) for lp in own + list(more))
        late.sort(key=place)
        cut.sort(key=lambda ls: min(born(lp) for lp in ls))
    elif projected is not None:
        late.sort(key=lambda ls: projected(ls[0]))
    return [first[v] for v in sorted(first)] + extra + late + cut


def all_points(bm, uv):
    """Every Maya UV of the mesh (lists of loops), Maya UV-index order, and loop -> UV index."""
    layer = bm.faces.layers.int.get(PROJECTED)
    loops = [l for f in bm.faces if not f.hide for l in f.loops]
    pos = {l: i for i, l in enumerate(loops)}
    born = bm.loops.layers.int.get(CUT_BORN)
    pts = maya_order(uv_points(bm, uv, loops), lambda l: l.vert.index,
                     (lambda l: l.face[layer]) if layer is not None else None, pos.get,
                     (lambda l: l[born]) if born is not None and layer is not None else None)
    return pts, {l: i for i, ls in enumerate(pts) for l in ls}


def _selected(loop, uv, synced):
    return loop.vert.select if synced else compat.uv_vert_selected(loop, uv)


def selected_ids(bm, uv, synced, pts):
    """Indices of the selected Maya UVs (any of its loops selected, on a face the UV Editor shows)."""
    return [i for i, ls in enumerate(pts)
            if any((synced or l.face.select) and _selected(l, uv, synced) for l in ls)]


def _get(pt, uv):
    return pt[0][uv].uv.copy()


def _set(pt, uv, p):
    for l in pt:
        l[uv].uv = p


# --- Distribute UVs ----------------------------------------------------------------------

def _round_off(value, precision=8):
    """Maya's rounding: scientific-looking values become 0, else round half away from zero."""
    if "e" in _mel_str(value):
        value = 0.0
    sign = (value > 0) - (value < 0)
    return math.trunc(value * 10 ** precision + sign * 0.5) / 10 ** precision


def _mel_str(value):
    """Float -> string as Maya writes it (10 significant digits, 1.0/3 -> "0.3333333333", 14.0 -> "14")."""
    return "%.10g" % value


def distribute_uvs(items, axis=0, distance=0.0):
    """Maya Distribute UVs, default Distance = bounding box: the selected UVs (``items`` = [(name, uv layer, point)]
    in selection order) sorted by position along ``axis`` — Maya sorts the strings "<pos + offset> <name>", so ties
    go by name — keep the first, and step the others by width / (count - 1), or by ``distance`` (Distribution
    Distance Custom) when it is above 0."""
    n = len(items)
    if n < 2:
        return 0
    vals = [_get(p, uv)[axis] for _, uv, p in items]
    step = distance if distance > 0 else (max(vals) - min(vals)) / (n - 1)
    offset = 5.0
    for v in vals:
        if v < offset:
            offset += v
    keyed = []
    for (name, uv, p), v in zip(items, vals):
        s = _mel_str(_round_off(v + offset))
        if "." not in s:
            s += ".0"
        keyed.append((s + " " + name, uv, p))
    order = [(uv, p) for _k, uv, p in sorted(keyed, key=lambda kp: kp[0])]
    if _get(order[0][1], order[0][0])[axis] > _get(order[-1][1], order[-1][0])[axis]:
        order.reverse()
    last = _get(order[0][1], order[0][0])[axis]
    for uv, p in order[1:]:
        q = _get(p, uv)
        q[axis] = last + step
        _set(p, uv, q)
        last = p[0][uv].uv[axis]          # read back (float32)
    return n


# --- Match Grid -------------------------------------------------------------------------------

def _grid_u(x, cell):
    """Match Grid u rule: nearer grid line (the upper one on a tie), then half a cell inward = the cell centre."""
    lo, hi = math.floor(x / cell) * cell, math.ceil(x / cell) * cell
    return lo + cell / 2 if x - lo < hi - x else hi - cell / 2


def _grid_v(y, cell):
    """Match Grid v rule: like u, but an exact tie (y on a grid line) takes the lower line."""
    lo, hi = math.floor(y / cell) * cell, math.ceil(y / cell) * cell
    return lo + cell / 2 if y - lo <= hi - y else hi - cell / 2


def match_grid(points, uv, grid_u=GRID, grid_v=GRID, centre=True):
    """centre False = Maya's Move UVs to Pixel border: the nearest grid line instead of the cell centre."""
    cu, cv = 1.0 / max(1, abs(grid_u)), 1.0 / max(1, abs(grid_v))
    for p in points:
        q = _get(p, uv)
        if centre:
            _set(p, uv, Vector((_grid_u(q.x, cu), _grid_v(q.y, cv))))
        else:
            _set(p, uv, Vector((round(q.x / cu) * cu, round(q.y / cv) * cv)))
    return len(points)


# --- shell borders -----------------------------------------------------------------------------------------------

def _shared(l, island_set, uv):
    """True if another face of the shell continues the UVs across this loop's edge."""
    a, b = l.vert, l.link_loop_next.vert
    pa, pb = l[uv].uv, l.link_loop_next[uv].uv
    for g in l.edge.link_faces:
        if g is l.face or g not in island_set:
            continue
        la = next(m for m in g.loops if m.vert is a)
        lb = next(m for m in g.loops if m.vert is b)
        if (la[uv].uv - pa).length <= 1e-5 and (lb[uv].uv - pb).length <= 1e-5:
            return True
    return False


def border_cycles(island, uv, where):
    """The shell's border loops as lists of Maya UV indices, in face-winding order (counter-clockwise for a shell
    that isn't flipped); ``where`` = loop -> UV index."""
    fs = set(island)
    nxt = {}
    for f in island:
        for l in f.loops:
            if not _shared(l, fs, uv):
                nxt.setdefault(where[l], []).append(where[l.link_loop_next])
    cycles, used = [], set()
    for start in sorted(nxt):
        for first in nxt[start]:
            if (start, first) in used:
                continue
            cyc, a, b = [start], start, first
            while (a, b) not in used:
                used.add((a, b))
                if b == start:
                    break
                cyc.append(b)
                a = b
                b = next((c for c in nxt.get(a, ()) if (a, c) not in used), start)
            cycles.append(cyc)
    return cycles


def outer_cycle(island, uv, where):
    cyc = border_cycles(island, uv, where)
    return max(cyc, key=len) if cyc else []


# --- Map Border (default options like Maya: Square) ---------------------------------------------------------------

def _square(t):
    """Point at perimeter parameter t in [0, 4) on the unit square, counter-clockwise from (0, 0)."""
    t %= 4.0
    if t < 1:
        return Vector((t, 0.0))
    if t < 2:
        return Vector((1.0, t - 1))
    if t < 3:
        return Vector((3 - t, 1.0))
    return Vector((0.0, 4 - t))


def map_border(groups, uv, pts, where):
    """Every border UV of each shell onto the 0-1 square: start = the border UV with the lowest index at (0, 0),
    counter-clockwise along the border, spaced by the 3D lengths of the border edges; inner UVs stay."""
    done = 0
    for g in groups:
        cyc = outer_cycle(g, uv, where)
        if len(cyc) < 3:
            continue
        k = cyc.index(min(cyc))
        cyc = cyc[k:] + cyc[:k]
        co = [pts[i][0].vert.co for i in cyc]
        lens = [(co[(j + 1) % len(co)] - co[j]).length for j in range(len(co))]
        total = sum(lens)
        if total <= 0:
            continue
        acc = 0.0
        for j, i in enumerate(cyc):
            _set(pts[i], uv, _square(4.0 * acc / total))
            acc += lens[j]
        done += 1
    return done


# --- Unitize ----------------------------------------------------------------------------------------------------

def unitize_points(n):
    """UVs of an n-sided face on the 0-1 square's edge, from its first corner: a triangle takes (0, 0), (1, 0),
    (1, 1); four or more corners go counter-clockwise from (0, 0) along the bottom, right, top and left sides, each
    side n // 4 equal steps and the remaining ones added to the right, top and bottom side in that order (Maya
    Unitize)."""
    if n == 3:
        return [Vector((0.0, 0.0)), Vector((1.0, 0.0)), Vector((1.0, 1.0))]
    steps = [n // 4] * 4                 # bottom, right, top, left
    for side in (1, 2, 0)[:n % 4]:
        steps[side] += 1
    out = []
    for side, k in enumerate(steps):
        for j in range(k):
            t = j / k
            out.append(Vector(((t, 0.0), (1.0, t), (1.0 - t, 1.0), (0.0, 1.0 - t))[side]))
    return out


def _joined(a, b):
    """Blender joins two UVs of one vertex closer than 1e-4 on both axes (moved and picked together)."""
    return abs(a.x - b.x) <= NUDGE / 2 and abs(a.y - b.y) <= NUDGE / 2


def unitize(bm, uv, faces):
    """Maya Unitize: each face's UVs on the 0-1 square's edge (``unitize_points``), every face its own shell.
    Blender joins the UVs of one vertex that share a coordinate, so where two such faces (or a face and a neighbour)
    put one vertex on the same spot, the later face's UV steps NUDGE per axis towards its own face's middle (a real
    split that still looks in place, like Cut UVs); the faces' edges become seams, like a cut."""
    faces = [f for f in faces if len(f.loops) >= 3]
    chosen = set(faces)
    for f in faces:
        for loop, p in zip(f.loops, unitize_points(len(f.loops))):
            loop[uv].uv = p
    for f in faces:
        for e in f.edges:
            e.seam = True
    for vert in {v for f in faces for v in f.verts}:
        loops = sorted(vert.link_loops, key=lambda l: (l.face in chosen, l.face.index))
        placed = []
        for loop in loops:
            p = loop[uv].uv.copy()
            if loop.face in chosen and any(_joined(p, q) for q in placed):
                pts = [l[uv].uv for l in loop.face.loops]
                mid = sum(pts, Vector((0.0, 0.0))) / len(pts)
                step = Vector((math.copysign(NUDGE, mid.x - p.x) if abs(mid.x - p.x) > 1e-9 else 0.0,
                               math.copysign(NUDGE, mid.y - p.y) if abs(mid.y - p.y) > 1e-9 else 0.0))
                k = 1
                while any(_joined(p + step * k, q) for q in placed):
                    k += 1
                p = p + step * k
                loop[uv].uv = p
            placed.append(p)
    return len(faces)


def unitize_faces(bm, uv, synced):
    """The faces Unitize maps: the selected faces (with UV Sync Selection off, faces whose UVs are all selected)."""
    if synced:
        return [f for f in bm.faces if f.select and not f.hide]
    return [f for f in bm.faces if f.select and not f.hide and all(compat.uv_vert_selected(l, uv) for l in f.loops)]


# --- Straighten Border (polyStraightenUVBorder -c 0 -pl 1 -bo 0 -gt 5) ----------------------------------------------

def straighten_chains(cycle, chosen, gap=GAP_TOLERANCE):
    """Chains (lists of positions in ``cycle``) to straighten: runs of selected border UVs joined across gaps of up to
    ``gap`` unselected UVs; a chain needs one selected border edge (two adjacent selected UVs); a chain that closes the
    whole border is left alone."""
    n = len(cycle)
    sel = [cycle[j] in chosen for j in range(n)]
    if not any(sel) or all(sel):
        return []
    s0 = next(j for j in range(n) if not sel[j])      # start the walk on an unselected UV
    runs = []                                          # [start, end] positions (cyclic, relative to s0)
    j = 0
    while j < n:
        if sel[(s0 + j) % n]:
            k = j
            while k + 1 < n and sel[(s0 + k + 1) % n]:
                k += 1
            runs.append([j, k])
            j = k + 1
        else:
            j += 1
    merged = [[runs[0][0], runs[0][1], runs[0][1] > runs[0][0]]]
    for a, b in runs[1:]:
        if a - merged[-1][1] - 1 <= gap:
            merged[-1][1] = b
            merged[-1][2] = merged[-1][2] or b > a
        else:
            merged.append([a, b, b > a])
    wrap = (n - merged[-1][1] - 1) + merged[0][0]       # unselected UVs between the last chain and the first
    if wrap <= gap:
        if len(merged) == 1:
            return []                                   # the chain closes the whole border loop
        last = merged.pop()
        merged[0] = [last[0], merged[0][1] + n, last[2] or merged[0][2]]
    return [[(s0 + j) % n for j in range(a, b + 1)] for a, b, has_edge in merged if has_edge and b > a]


def straighten(cycle, chains, pts, uv):
    """Each chain onto the segment between its end UVs, spaced by the chain's own UV lengths (preserve length 1,
    curvature 0, blend 0)."""
    done = 0
    for ch in chains:
        ps = [_get(pts[cycle[j]], uv) for j in ch]
        cum = [0.0]
        for a, b in zip(ps, ps[1:]):
            cum.append(cum[-1] + (b - a).length)
        if cum[-1] <= 0:
            continue
        p0, p1 = ps[0], ps[-1]
        for j, c in zip(ch[1:-1], cum[1:-1]):
            _set(pts[cycle[j]], uv, p0 + (p1 - p0) * (c / cum[-1]))
        done += 1
    return done


# --- Layout Along (default options like Maya) -------------------------------------------------------------------------

def _signed_area(island, uv):
    a = 0.0
    for f in island:
        ps = [l[uv].uv for l in f.loops]
        a += sum(ps[i - 1].x * ps[i].y - ps[i].x * ps[i - 1].y for i in range(len(ps))) / 2
    return a


def _transform(island, uv, fn):
    for ls in uv_points(None, uv, [l for f in island for l in f.loops]):
        _set(ls, uv, fn(_get(ls, uv)))


def layout_along(groups, uv, direction='U'):
    """Maya Layout Along U: flipped shells are flipped back (mirror in v), a shell wider than tall turns 90 degrees
    clockwise, the shells go left to right by height (tallest first; ties by shell order), bottoms on v = 0, no gap,
    one scale for all so the row fits the 0-1 square. V = that row turned 90 degrees counter-clockwise, each shell's
    left side on u = 0."""
    if not groups:
        return 0
    for g in groups:
        if _signed_area(g, uv) < 0:
            _transform(g, uv, lambda p: Vector((p.x, -p.y)))
        lo, hi = uv_bounds(g, uv)
        if hi.x - lo.x > hi.y - lo.y:
            _transform(g, uv, lambda p: Vector((p.y, -p.x)))
    sizes = {id(g): uv_bounds(g, uv) for g in groups}
    order = sorted(groups, key=lambda g: -round(sizes[id(g)][1].y - sizes[id(g)][0].y, 6))
    total_w = sum(sizes[id(g)][1].x - sizes[id(g)][0].x for g in groups)
    max_h = max(sizes[id(g)][1].y - sizes[id(g)][0].y for g in groups)
    big = max(total_w, max_h)
    s = 1.0 / big if big > 1e-12 else 1.0
    u = 0.0
    for g in order:
        lo, hi = sizes[id(g)]
        x0 = u
        _transform(g, uv, lambda p, lo=lo, x0=x0: Vector((x0 + (p.x - lo.x) * s, (p.y - lo.y) * s)))
        u += (hi.x - lo.x) * s
    if direction == 'V':
        for g in groups:
            _transform(g, uv, lambda p: Vector((-p.y, p.x)))
        u_min = min(uv_bounds(g, uv)[0].x for g in groups)
        width = max(uv_bounds(g, uv)[1].x for g in groups) - u_min
        for g in groups:
            d = u_min - uv_bounds(g, uv)[0].x + width
            _transform(g, uv, lambda p, d=d: Vector((p.x + d, p.y)))
    return len(groups)


# --- Stack Similar Shells (default tolerance 0.1) --------------------------------------------------------------------

def _signature(cycle, pts, uv):
    """Border features of a shell (Stack Similar): per border UV the length to the previous one,
    the previous-to-next length and the cross product of the unit vectors to both neighbours."""
    ps = [_get(pts[i], uv) for i in cycle]
    n = len(ps)
    lens, tri, cross = [], [], []
    for j in range(n):
        a, p, b = ps[j - 1], ps[j], ps[(j + 1) % n]
        lens.append((p - a).length)
        tri.append((b - a).length)
        va, vb = a - p, b - p
        if va.length > 0:
            va = va / va.length
        if vb.length > 0:
            vb = vb / vb.length
        cross.append(va.x * vb.y - va.y * vb.x)
    return ps, lens, tri, cross, sum(lens)


def _match_shifts(target, cand, tolerance):
    """Every shift k so cand's border UV (j + k) matches target's UV j (none for a mirror match: Maya leaves
    mirrored shells)."""
    _tp, tl, tt, tc, tper = target
    _cp, cl, ct, cc, cper = cand
    n = len(tl)
    if len(cl) != n or cper <= 0:
        return []
    r = tper / cper
    lim_len, lim_cross = tolerance / 2, tolerance
    out = []
    for k in range(n):
        ok = True
        for j in range(n):
            i = (j + k) % n
            dl = (tl[j] - cl[i] * r) / (tl[j] + cl[i] * r) if tl[j] + cl[i] * r else 0.0
            dt = (tt[j] - ct[i] * r) / (tt[j] + ct[i] * r) if tt[j] + ct[i] * r else 0.0
            if abs(dl) > lim_len or abs(dt) > lim_len or abs(tc[j] - cc[i]) > lim_cross:
                ok = False
                break
        if ok:
            out.append(k)
    return out


def _first_edge_angle(island, uv):
    """UV direction of the shell's lowest-index mesh edge, from its first vertex to its second (None: no edge)."""
    best = None
    for f in island:
        for l in f.loops:
            e = l.edge
            if best is None or e.index < best[0].index:
                best = (e, l)
    if best is None:
        return None
    e, l = best
    a, b = l[uv].uv, l.link_loop_next[uv].uv
    if l.vert is not e.verts[0]:
        a, b = b, a
    d = b - a
    return math.atan2(d.y, d.x) if d.length > 1e-12 else None


def _turn(a):
    return abs(math.remainder(a, 2 * math.pi))


def maya_shell_order(groups, where):
    """Shells in Maya's order: by their lowest Maya UV index."""
    return sorted(groups, key=lambda g: min((where[l] for f in g for l in f.loops if l in where), default=0))


def stack_similar(groups, uv, pts, where, tolerance=STACK_TOLERANCE, stacked=None):
    """Each selected shell whose border matches an earlier selected shell's (Maya shell order: lowest UV index;
    same UV count, lengths within 5 %, corner turns within 0.1 after scaling by the perimeter ratio) moves onto it:
    translate + rotate + uniform scale (perimeter ratio), matched border UVs on each other. Where several turns
    match (a symmetric shell), the one nearest to lining up both shells' lowest-index mesh edge (first vertex to
    second) wins, as in Maya (a cube's square shells: that edge runs along the target's). Returns the shells moved;
    ``stacked`` (a list) gets the shells taking part, in order."""
    stacked = [] if stacked is None else stacked
    if len(groups) < 2:
        return 0
    groups = maya_shell_order(groups, where)
    kept = []
    moved = 0
    for g in groups:
        cyc = outer_cycle(g, uv, where)
        if len(cyc) < 3:
            continue
        sig = _signature(cyc, pts, uv)
        if sig[4] < 1e-4:
            continue
        hit = None
        for tsig, tg, tedge in kept:
            ks = _match_shifts(tsig, sig, tolerance)
            if ks:
                hit = (tsig, tg, tedge, ks)
                break
        if hit is None:
            kept.append((sig, g, _first_edge_angle(g, uv)))
            continue
        tsig, tg, tedge, ks = hit
        n = len(sig[0])
        ta, tb = tsig[0][0], tsig[0][1]

        def angle(k):
            vt, vc = tb - ta, sig[0][(k + 1) % n] - sig[0][k]
            return math.atan2(vt.y, vt.x) - math.atan2(vc.y, vc.x)
        cedge = _first_edge_angle(g, uv)
        if tedge is not None and cedge is not None and len(ks) > 1:
            want = tedge - cedge
            k = min(ks, key=lambda k: _turn(angle(k) - want))
        else:
            k = ks[0]
        ca = sig[0][k]
        scale = tsig[4] / sig[4]
        ang = angle(k)
        c, s = math.cos(ang), math.sin(ang)
        ta = tsig[0][0]

        def fn(p, ca=ca.copy(), ta=ta.copy(), c=c, s=s, scale=scale):
            d = p - ca
            return ta + Vector((c * d.x - s * d.y, s * d.x + c * d.y)) * scale
        _transform(g, uv, fn)
        if tg not in stacked:
            stacked.append(tg)
        stacked.append(g)
        moved += 1
    return moved


def split_joined(groups, uv):
    """Blender joins the UVs of one vertex that share a coordinate, so shells that Maya stacks or lays edge to edge
    would become one: where a later shell (``groups`` order) puts a vertex's UV on an earlier shell's, it steps NUDGE
    per axis towards the middle of its own faces at that vertex (like Cut UVs / Unitize). Returns the UVs moved."""
    owner = {f: i for i, g in enumerate(groups) for f in g}
    moved = 0
    for vert in {v for g in groups for f in g for v in f.verts}:
        placed = []         # (coordinate, shell)
        by_point = {}
        for loop in sorted(vert.link_loops, key=lambda l: (owner.get(l.face, -1), l.face.index)):
            key = (owner.get(loop.face, -1), round(loop[uv].uv.x, 6), round(loop[uv].uv.y, 6))
            by_point.setdefault(key, []).append(loop)
        for (rank, _x, _y), loops in by_point.items():
            p = loops[0][uv].uv.copy()
            if rank >= 0 and any(o != rank and _joined(p, q) for q, o in placed):
                mids = [sum((m[uv].uv for m in l.face.loops), Vector((0.0, 0.0))) / len(l.face.loops)
                        for l in loops]
                mid = sum(mids, Vector((0.0, 0.0))) / len(mids)
                step = Vector((math.copysign(NUDGE, mid.x - p.x) if abs(mid.x - p.x) > 1e-9 else 0.0,
                               math.copysign(NUDGE, mid.y - p.y) if abs(mid.y - p.y) > 1e-9 else 0.0))
                if step.length > 0:
                    k = 1
                    while any(o != rank and _joined(p + step * k, q) for q, o in placed):
                        k += 1
                    p = p + step * k
                    for l in loops:
                        l[uv].uv = p
                    moved += 1
            placed.append((p, rank))
    return moved


# --- Gather Shells / Linear Align / Copy and Paste UVs -----------------------------------------------------------

def gather_shells(groups, uv):
    """Maya Gather Shells: every shell outside the 0-1 tile moves back into it by whole tiles (the tile of its
    lower-left corner goes to 0-1; size and place inside the tile kept). Returns the number of shells moved."""
    moved = 0
    for g in groups:
        lo, _hi = uv_bounds(g, uv)
        d = Vector((-math.floor(lo.x + 1e-6), -math.floor(lo.y + 1e-6)))
        if d.x or d.y:
            uv_shells._move(g, uv, d)
            moved += 1
    return moved


def _far_pair(ps):
    """Two of ``ps`` (nearly) farthest apart: the farthest from the first, then the farthest from that one."""
    a = max(ps, key=lambda p: (p - ps[0]).length)
    b = max(ps, key=lambda p: (p - a).length)
    return a, b


def linear_align(points, uv):
    """Maya Linear Align: the UVs ``points`` onto the line through the centre of their bounding box, along the
    two outermost UVs (each UV to its nearest point on the line). Returns the number of UVs moved."""
    if len(points) < 3:
        return 0
    ps = [_get(pt, uv) for pt in points]
    a, b = _far_pair(ps)
    d = b - a
    if d.length <= 1e-12:
        return 0
    d.normalize()
    c = Vector(((min(p.x for p in ps) + max(p.x for p in ps)) / 2, (min(p.y for p in ps) + max(p.y for p in ps)) / 2))
    for pt, p in zip(points, ps):
        _set(pt, uv, c + d * (p - c).dot(d))
    return len(points)


_CLIPBOARD = {"faces": None, "uvs": None}       # UV Editor > Edit > Copy: per face its corner UVs / UV positions


def copy_uvs(faces, points, uv):
    """Maya UV Editor Copy (polyClipboard -copy -uv): the UVs of ``faces`` corner by corner, else the positions of
    the UVs ``points``. Returns how many were copied."""
    if faces:
        _CLIPBOARD.update(faces=[[l[uv].uv.copy() for l in f.loops] for f in faces], uvs=None)
        return len(faces)
    if points:
        _CLIPBOARD.update(faces=None, uvs=[_get(pt, uv) for pt in points])
        return len(points)
    return 0


def paste_uvs(faces, points, uv):
    """Maya UV Editor Paste (polyClipboard -paste -uv): each target face gets the copied face's UVs corner by corner
    (the copied faces in turn) as UVs of its own; copied UV positions go to the picked UVs in UV order. A face with
    another number of corners is left as is. Returns how many faces / UVs changed."""
    done = 0
    src = _CLIPBOARD["faces"]
    if faces and src:
        for i, f in enumerate(faces):
            uvs = src[i % len(src)]
            if len(uvs) != len(f.loops):
                continue
            for l, p in zip(f.loops, uvs):
                l[uv].uv = p
            done += 1
        return done
    src = _CLIPBOARD["uvs"]
    if points and src:
        for i, pt in enumerate(points):
            _set(pt, uv, src[i % len(src)])
        return len(points)
    return 0


# --- operators -----------------------------------------------------------------------------------------------------

class _ModOp(uv_shells._ShellOp):
    def run_points(self, context, ob, bm, uv, synced, pts, where):
        raise NotImplementedError

    def run(self, context, bm, uv, synced):
        pts, where = all_points(bm, uv)
        return self.run_points(context, self._ob, bm, uv, synced, pts, where)

    def execute(self, context):
        done = 0
        synced = sync(context)
        self._fallback = not uv_shells.uv_tools.picked_anywhere(context)
        for ob in _meshes(context):
            bm = bmesh.from_edit_mesh(ob.data)
            uv = bm.loops.layers.uv.verify()
            _index_loops(bm)
            self._ob = ob
            got = self.run(context, bm, uv, synced)
            if got:
                done += got
                bmesh.update_edit_mesh(ob.data)
        if not done:
            self.report({'WARNING'}, self.empty)
            return {'CANCELLED'}
        return {'FINISHED'}


def picked_shells(bm, uv, synced):
    """Shells with a whole face in the selection (Maya maps / straightens nothing for a lone inner UV)."""
    every = shells(bm, uv)
    if synced:
        picked = {f for f in bm.faces if f.select}
    else:
        picked = {f for f in bm.faces if f.select and all(compat.uv_vert_selected(l, uv) for l in f.loops)}
    return [g for g in every if picked & set(g)]


@undo_steps.no_redo_panel
class ALLSET_OT_uv_distribute_uvs(_ModOp, bpy.types.Operator):
    """Space the selected UVs evenly between the outermost ones (Maya Distribute UVs)"""
    bl_idname = "allset.uv_distribute_uvs"
    bl_label = "Distribute UVs"
    empty = "Select two or more UVs"

    axis: EnumProperty(items=[('U', "U", ""), ('V', "V", "")], default='U', options={'SKIP_SAVE'})
    # Distribution Distance: 0 = Automatic (the selection's width), above 0 = Custom
    distance: FloatProperty(name="Distribution Distance", default=0.0, min=0.0, options={'SKIP_SAVE'})

    def execute(self, context):
        synced = sync(context)
        items, edited = [], []
        for ob in _meshes(context):
            bm = bmesh.from_edit_mesh(ob.data)
            uv = bm.loops.layers.uv.verify()
            _index_loops(bm)
            pts, _where = all_points(bm, uv)
            ids = selected_ids(bm, uv, synced, pts)
            if ids:
                edited.append((ob, bm, uv))
                items += [("%s.map[%d]" % (ob.name, i), uv, pts[i]) for i in ids]
        if len(items) < 2:
            self.report({'WARNING'}, self.empty)
            return {'CANCELLED'}
        distribute_uvs(items, 0 if self.axis == 'U' else 1, self.distance)
        for ob, _bm, _uv in edited:
            bmesh.update_edit_mesh(ob.data)
        return {'FINISHED'}


@undo_steps.no_redo_panel
class ALLSET_OT_uv_match_grid(_ModOp, bpy.types.Operator):
    """Move each selected UV to the centre of its 1/256 grid cell (default 256 x 256, pixel
    centres; Maya Match Grid)"""
    bl_idname = "allset.uv_match_grid"
    bl_label = "Match Grid"
    empty = "Select UVs"

    # Match Grid Options (operators/option_windows_uirest_e.py): Grid U / V, Move UVs to Pixel center / border
    grid_u: IntProperty(default=GRID, min=1, options={'SKIP_SAVE', 'HIDDEN'})
    grid_v: IntProperty(default=GRID, min=1, options={'SKIP_SAVE', 'HIDDEN'})
    centre: BoolProperty(default=True, options={'SKIP_SAVE', 'HIDDEN'})

    def run_points(self, context, ob, bm, uv, synced, pts, where):
        if synced and context.tool_settings.mesh_select_mode[2]:     # faces picked: their UVs only (like Maya)
            return match_grid([p for p in pts if any(l.face.select and not l.face.hide for l in p)], uv,
                              self.grid_u, self.grid_v, self.centre)
        return match_grid([pts[i] for i in selected_ids(bm, uv, synced, pts)], uv, self.grid_u, self.grid_v,
                          self.centre)


@undo_steps.no_redo_panel
class ALLSET_OT_uv_layout_along(_ModOp, bpy.types.Operator):
    """Lay the selected shells out in one row along U, tallest first, scaled to fit the 0-1 square (Maya Layout
    Along)"""
    bl_idname = "allset.uv_layout_along"
    bl_label = "Layout Along"
    empty = "Select UV shells"

    direction: EnumProperty(items=[('U', "U", ""), ('V', "V", "")], default='U', options={'SKIP_SAVE'})

    def run_points(self, context, ob, bm, uv, synced, pts, where):
        groups = target_shells(bm, uv, synced, self._fallback)
        n = layout_along(groups, uv, self.direction)
        split_joined(maya_shell_order(groups, where), uv)      # Maya keeps edge-to-edge shells apart
        return n


@undo_steps.no_redo_panel
class ALLSET_OT_uv_stack_similar(_ModOp, bpy.types.Operator):
    """Stack every selected shell that has the same shape as an earlier one onto it (Maya Stack Similar Shells)"""
    bl_idname = "allset.uv_stack_similar"
    bl_label = "Stack Similar Shells"
    empty = "No similar UV shells in the selection"

    tolerance: FloatProperty(name="Tolerance", default=STACK_TOLERANCE, min=0.0, options={'SKIP_SAVE'})

    def run_points(self, context, ob, bm, uv, synced, pts, where):
        stacked = []
        n = stack_similar(target_shells(bm, uv, synced, self._fallback), uv, pts, where, self.tolerance, stacked)
        split_joined(stacked, uv)
        return n


@undo_steps.no_redo_panel
class ALLSET_OT_uv_map_border(_ModOp, bpy.types.Operator):
    """Put the border UVs of the selected shells on the 0-1 square, spaced by the 3D edge lengths (Maya Map Border,
    default Square)"""
    bl_idname = "allset.uv_map_border"
    bl_label = "Map Border"
    empty = "Select faces of a UV shell"

    def run_points(self, context, ob, bm, uv, synced, pts, where):
        return map_border(picked_shells(bm, uv, synced), uv, pts, where)


@undo_steps.no_redo_panel
class ALLSET_OT_uv_straighten_border(_ModOp, bpy.types.Operator):
    """Line up the selected border UVs between the two end ones (Maya Straighten Border; gaps of up to 5 UVs are
    filled)"""
    bl_idname = "allset.uv_straighten_border"
    bl_label = "Straighten Border"
    empty = "Select a run of border UVs (an open part of a shell border)"

    # Fill gaps in selection + UV gap tolerance (0 = no gaps filled)
    gap: IntProperty(name="UV gap tolerance", default=GAP_TOLERANCE, min=0, options={'SKIP_SAVE'})

    def run_points(self, context, ob, bm, uv, synced, pts, where):
        chosen = set(selected_ids(bm, uv, synced, pts))
        if not chosen:
            return 0
        done = 0
        for g in shells(bm, uv):
            for cyc in border_cycles(g, uv, where):
                done += straighten(cyc, straighten_chains(cyc, chosen, self.gap), pts, uv)
        return done



@undo_steps.no_redo_panel
class ALLSET_OT_uv_unitize(_ModOp, bpy.types.Operator):
    """Map each selected face onto the 0-1 square, every face its own UV shell (Maya Unitize)"""
    bl_idname = "allset.uv_unitize"
    bl_label = "Unitize"
    empty = "Select faces"

    def run(self, context, bm, uv, synced):
        return unitize(bm, uv, unitize_faces(bm, uv, synced))



@undo_steps.no_redo_panel
class ALLSET_OT_uv_gather_shells(_ModOp, bpy.types.Operator):
    """Move the selected shells that lie outside the 0-1 tile back into it by whole tiles (Maya Gather Shells)"""
    bl_idname = "allset.uv_gather_shells"
    bl_label = "Gather Shells"
    empty = "No UV shells outside the 0-1 tile"

    def run_points(self, context, ob, bm, uv, synced, pts, where):
        return gather_shells(target_shells(bm, uv, synced, self._fallback), uv)


@undo_steps.no_redo_panel
class ALLSET_OT_uv_linear_align(_ModOp, bpy.types.Operator):
    """Line the selected UVs up on the line through their bounding-box centre along the two outermost ones (Maya
    Linear Align)"""
    bl_idname = "allset.uv_linear_align"
    bl_label = "Linear Align"
    empty = "Select three or more UVs"

    def run_points(self, context, ob, bm, uv, synced, pts, where):
        return linear_align([pts[i] for i in selected_ids(bm, uv, synced, pts)], uv)


def _clip_faces(bm, uv, synced):
    from .uv_islands import selected_faces
    return sorted(selected_faces(bm, uv, synced), key=lambda f: f.index)


@undo_steps.no_redo_panel
class ALLSET_OT_uv_copy_uvs(_ModOp, bpy.types.Operator):
    """Copy the UVs of the selected faces (else the selected UVs) to the UV clipboard (Maya UV Editor Edit > Copy)"""
    bl_idname = "allset.uv_copy_uvs"
    bl_label = "Copy UVs"
    empty = "Select faces or UVs to copy"

    def execute(self, context):
        for ob in _meshes(context):
            bm = bmesh.from_edit_mesh(ob.data)
            uv = bm.loops.layers.uv.verify()
            _index_loops(bm)
            synced = sync(context)
            faces = _clip_faces(bm, uv, synced)
            pts, _where = all_points(bm, uv)
            if copy_uvs(faces, [pts[i] for i in selected_ids(bm, uv, synced, pts)], uv):
                return {'FINISHED'}
        self.report({'WARNING'}, self.empty)
        return {'CANCELLED'}


@undo_steps.no_redo_panel
class ALLSET_OT_uv_paste_uvs(_ModOp, bpy.types.Operator):
    """Paste the copied UVs onto the selected faces (each its own UVs) or UVs (Maya UV Editor Edit > Paste)"""
    bl_idname = "allset.uv_paste_uvs"
    bl_label = "Paste UVs"
    empty = "Copy UVs first, then select faces (or UVs) to paste onto"

    def run_points(self, context, ob, bm, uv, synced, pts, where):
        faces = _clip_faces(bm, uv, synced) if _CLIPBOARD["faces"] else []
        return paste_uvs(faces, [pts[i] for i in selected_ids(bm, uv, synced, pts)], uv)


classes = (ALLSET_OT_uv_distribute_uvs, ALLSET_OT_uv_match_grid, ALLSET_OT_uv_layout_along, ALLSET_OT_uv_stack_similar,
           ALLSET_OT_uv_map_border, ALLSET_OT_uv_straighten_border, ALLSET_OT_uv_unitize, ALLSET_OT_uv_gather_shells,
           ALLSET_OT_uv_linear_align, ALLSET_OT_uv_copy_uvs, ALLSET_OT_uv_paste_uvs)
