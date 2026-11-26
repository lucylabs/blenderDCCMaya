"""Compare Maya golden results with the Blender results and write parity/report.md.

    python3 parity/compare.py [-k pattern] [--verbose]

Tolerances (override per scenario in its PARITY["tol"]): pos 1e-4 cm, angle 1e-3 deg, scale / matrix 1e-4,
uv 1e-4, out (query results) 1e-3.
"""

import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

TOL = {"pos": 1e-4, "angle": 1e-3, "scale": 1e-4, "matrix": 1e-4, "uv": 1e-4, "out": 1e-3, "normal": 1e-3,
       "weight": 1e-3}
MAX_LINES = 8


def f4(v):
    if isinstance(v, float):
        return "%.4g" % v if abs(v) < 1e-3 and v != 0 else ("%.4f" % v).rstrip("0").rstrip(".") if v == v else "nan"
    if isinstance(v, (list, tuple)):
        return "(" + ", ".join(f4(x) for x in v) + ")"
    return repr(v)


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def close(a, b, tol):
    """Deep compare with numeric tolerance."""
    if num(a) and num(b):
        return abs(a - b) <= tol
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(close(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(close(a[k], b[k], tol) for k in a)
    return a == b


def angle_close(a, b, tol):
    """Angles equal modulo 360."""
    if num(a) and num(b):
        d = (a - b) % 360.0
        return min(d, 360.0 - d) <= tol
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(angle_close(x, y, tol) for x, y in zip(a, b))
    return a == b


def _euler_xyz(r):
    """Rotation matrix (rows) of Maya xyz Euler angles in degrees."""
    x, y, z = (math.radians(v) for v in r)
    cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    rx = [[1, 0, 0], [0, cx, sx], [0, -sx, cx]]
    ry = [[cy, 0, -sy], [0, 1, 0], [sy, 0, cy]]
    rz = [[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]]

    def mul(a, b):
        return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    return mul(mul(rx, ry), rz)


def same_rotation(a, b, tol=1e-6):
    """Two xyz Euler triples that give the same rotation (e.g. (180-x, 180+y, ...) forms)."""
    try:
        ma, mb = _euler_xyz(a), _euler_xyz(b)
    except Exception:
        return False
    return all(abs(ma[i][j] - mb[i][j]) <= tol for i in range(3) for j in range(3))


def dist(p, q):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(p, q)))


class Report:
    def __init__(self):
        self.lines = []
        self.notes = []

    def diff(self, text):
        self.lines.append(text)

    def note(self, text):
        self.notes.append(text)

    def capped(self, items, head):
        for t in items[:MAX_LINES]:
            self.diff(head + t)
        if len(items) > MAX_LINES:
            self.diff(head + "... %d more" % (len(items) - MAX_LINES))


# --- sections -------------------------------------------------------------------------------------------------------

def cmp_outputs(r, m, b, tol):
    mo, bo = m.get("outputs", {}), b.get("outputs", {})
    for k in mo:
        if k not in bo:
            r.diff("query %s: Maya %s, ours not reached" % (k, f4(mo[k])))
        elif not close(mo[k], bo[k], tol["out"]):
            r.diff("query %s: Maya %s, ours %s" % (k, f4(mo[k]), f4(bo[k])))


def cmp_transforms(r, m, b, tol):
    mt, bt = m.get("transforms", {}), b.get("transforms", {})
    missing = [n for n in mt if n not in bt]
    extra = [n for n in bt if n not in mt]
    if missing:
        r.diff("transforms missing in ours: %s" % ", ".join(missing))
    if extra:
        r.diff("transforms only in ours: %s" % ", ".join(extra))
    for n in mt:
        if n not in bt:
            continue
        a, c = mt[n], bt[n]
        for key in ("parent", "type", "shape", "shape_type", "rotateOrder", "visibility"):
            if a.get(key) != c.get(key):
                r.diff("%s %s: Maya %s, ours %s" % (n, key, f4(a.get(key)), f4(c.get(key))))
        for key, t, fn in (("translate", tol["pos"], close), ("rotate", tol["angle"], angle_close),
                           ("scale", tol["scale"], close), ("rotate_pivot_ws", tol["pos"], close)):
            va, vc = a.get(key), c.get(key)
            if not fn(va, vc, t):
                if isinstance(va, list) and isinstance(vc, list) and len(va) == len(vc) == 3:
                    parts = ["%s%s: Maya %s, ours %s" % (key, "XYZ"[i], f4(va[i]), f4(vc[i]))
                             for i in range(3) if not fn(va[i], vc[i], t)]
                    r.diff("%s %s" % (n, "; ".join(parts)))
                else:
                    r.diff("%s %s: Maya %s, ours %s" % (n, key, f4(va), f4(vc)))
        wa, wc = a.get("world_matrix"), c.get("world_matrix")
        if isinstance(wa, list) and isinstance(wc, list):
            rot_ok = close(wa[:12], wc[:12], tol["matrix"])
            pos_ok = close(wa[12:15], wc[12:15], tol["pos"])
            if not rot_ok:
                r.diff("%s world matrix axes: Maya %s, ours %s" % (n, f4(wa[:11]), f4(wc[:11])))
            if not pos_ok:
                r.diff("%s world position: Maya %s, ours %s" % (n, f4(wa[12:15]), f4(wc[12:15])))
        ja, jc = a.get("joint"), c.get("joint")
        if ja:
            if not jc:
                r.diff("%s: not a joint in ours" % n)
            else:
                if not close(ja["world_position"], jc["world_position"], tol["pos"]):
                    r.diff("%s joint world position: Maya %s, ours %s" % (n, f4(ja["world_position"]),
                                                                         f4(jc["world_position"])))
                if not angle_close(ja["jointOrient"], jc["jointOrient"], tol["angle"]):
                    if same_rotation(ja["jointOrient"], jc["jointOrient"]):
                        r.note("%s jointOrient: Maya %s, ours %s (the same rotation)" % (
                            n, f4(ja["jointOrient"]), f4(jc["jointOrient"])))
                    else:
                        r.diff("%s jointOrient: Maya %s, ours %s" % (n, f4(ja["jointOrient"]), f4(jc["jointOrient"])))
                if not close(ja["radius"], jc["radius"], tol["scale"]):
                    r.diff("%s radius: Maya %s, ours %s" % (n, f4(ja["radius"]), f4(jc["radius"])))
        if c.get("getattr_unsupported"):
            r.diff("kit getAttr can't read %s.%s (cameras: compared from Blender data below)" % (
                c.get("shape"), "/".join(c["getattr_unsupported"])))
        sa, sc = a.get("shape_attrs") or {}, c.get("shape_attrs") or {}
        for k in sa:
            if not close(sa[k], sc.get(k), tol["out"]):
                r.diff("%s.%s: Maya %s, ours %s" % (a.get("shape"), k, f4(sa[k]), f4(sc.get(k))))


def _norm_face(f):
    i = f.index(min(f))
    return tuple(f[i:] + f[:i])


def _match_points(pm, pb, tol):
    """Maya index -> our index by nearest point, or None if some Maya point has no partner within tol."""
    used, mapping = set(), []
    for p in pm:
        best, bd = None, None
        for j, q in enumerate(pb):
            if j in used:
                continue
            d = dist(p, q)
            if bd is None or d < bd:
                best, bd = j, d
        if bd is None or bd > tol:
            return None
        used.add(best)
        mapping.append(best)
    return mapping


def cmp_mesh(r, n, a, c, tol, skip=()):
    for key in ("vertices", "edges", "faces"):
        if a[key] != c[key]:
            r.diff("%s %s: Maya %d, ours %d" % (n, key, a[key], c[key]))
    pm, pb = a["points"], c["points"]
    mapping = None
    if "points" in skip:            # algorithm-dependent vertex placement (reduce, boolean): counts + bounding box
        mapping = _match_points(pm, pb, tol["pos"]) if len(pm) == len(pb) else None
        if mapping is None:
            pm_bb = [min(p[i] for p in pm) for i in range(3)] + [max(p[i] for p in pm) for i in range(3)] if pm else []
            pb_bb = [min(p[i] for p in pb) for i in range(3)] + [max(p[i] for p in pb) for i in range(3)] if pb else []
            if not close(pm_bb, pb_bb, tol["pos"]):
                r.diff("%s bounding box: Maya %s, ours %s" % (n, f4(pm_bb), f4(pb_bb)))
            elif len(pm) == len(pb):
                r.note("%s: same counts and bounding box, other vertex positions (points not compared)" % n)
            _cmp_extras(r, n, a, c, tol, None, None)
            return
    elif len(pm) == len(pb):
        bad = [(i, dist(p, q)) for i, (p, q) in enumerate(zip(pm, pb)) if dist(p, q) > tol["pos"]]
        if bad:
            mapping = _match_points(pm, pb, tol["pos"])
            if mapping is not None:
                moved = [(i, j) for i, j in enumerate(mapping) if i != j]
                r.diff("%s: same shape, different vertex order (%d of %d vertices; Maya->ours %s)" % (
                    n, len(moved), len(pm), ", ".join("%d->%d" % ij for ij in moved[:10])))
            else:
                bad.sort(key=lambda x: -x[1])
                r.diff("%s: %d of %d vertices differ (max %.4g cm)" % (n, len(bad), len(pm), bad[0][1]))
                r.capped(["vertex %d: Maya %s, ours %s" % (i, f4(pm[i]), f4(pb[i])) for i, _ in bad], "  ")
        else:
            mapping = list(range(len(pm)))
    else:
        def bbox(ps):
            return [min(p[i] for p in ps) for i in range(3)] + [max(p[i] for p in ps) for i in range(3)] if ps else []
        ba, bc = bbox(pm), bbox(pb)
        if not close(ba, bc, tol["pos"]):
            r.diff("%s bounding box: Maya %s, ours %s" % (n, f4(ba), f4(bc)))
    fa, fc = a["face_vertices"], c["face_vertices"]
    face_map = None
    if mapping is not None and len(fa) == len(fc):
        fc_m = [[mapping.index(v) if v in mapping else -1 for v in f] for f in fc]
        if fa == fc_m:
            face_map = list(range(len(fa)))
        else:
            na = [_norm_face(f) for f in fa]
            nc = [_norm_face(f) for f in fc_m]
            if sorted(na) == sorted(nc):
                face_map = [nc.index(f) for f in na]
                if na == nc:
                    starts = sum(1 for x, y in zip(fa, fc_m) if x != y)
                    r.diff("%s: same faces in the same order, %d start at another corner" % (n, starts))
                else:
                    moved = sum(1 for i, j in enumerate(face_map) if i != j)
                    r.diff("%s: same faces, different face ids (%d of %d faces; Maya->ours %s)" % (
                        n, moved, len(fa), ", ".join("%d->%d" % (i, j) for i, j in enumerate(face_map)
                                                     if i != j)[:120]))
            else:
                rev = [_norm_face(list(reversed(f))) for f in fc_m]
                if sorted(na) == sorted(rev):
                    r.diff("%s: faces wound the other way (normals flipped)" % n)
                else:
                    bad = [i for i in range(len(fa)) if na[i] != nc[i]]
                    r.diff("%s: %d faces differ in their vertices" % (n, len(bad)))
                    r.capped(["face %d: Maya %s, ours %s" % (i, fa[i], fc_m[i]) for i in bad], "  ")
    ea, ec = a.get("edge_vertices"), c.get("edge_vertices")
    if "edge_ids" not in skip and ea and ec and mapping is not None and len(ea) == len(ec):
        ec_m = [sorted(mapping.index(v) for v in e) for e in ec]
        sa = [sorted(e) for e in ea]
        if sa != ec_m:
            if sorted(sa) == sorted(ec_m):
                bad = sum(1 for x, y in zip(sa, ec_m) if x != y)
                r.diff("%s: same edges, different edge ids (%d of %d edges)" % (n, bad, len(ea)))
            else:
                r.diff("%s: edges differ (different topology)" % n)
    _cmp_extras(r, n, a, c, tol, mapping, face_map)
    # UVs
    if "uvs" in skip:
        return
    if "uv_sets" in skip and a.get("uv_sets") != c.get("uv_sets"):     # opt-in via PARITY["dump"] "uv_sets"
        r.diff("%s UV sets: Maya %s, ours %s" % (n, a.get("uv_sets"), c.get("uv_sets")))
    if a.get("uv_set") != c.get("uv_set"):
        r.diff("%s UV set: Maya %s, ours %s" % (n, a.get("uv_set"), c.get("uv_set")))
    if a.get("uv_count") != c.get("uv_count") and "io" in skip and _corner_uv_count(a) == c.get("uv_count"):
        r.note("%s UV count: Maya %s (with UVs no face uses), %s used by faces like ours" % (
            n, a.get("uv_count"), c.get("uv_count")))
    elif a.get("uv_count") != c.get("uv_count"):
        r.diff("%s UV count: Maya %s, ours %s" % (n, a.get("uv_count"), c.get("uv_count")))
    if face_map is not None:
        bad = []
        for i, j in enumerate(face_map):
            ua, uc = a["face_uvs"][i], c["face_uvs"][j]
            if ua is None or uc is None:
                if (ua is None) != (uc is None):
                    bad.append("face %d: Maya %s UVs, ours %s" % (i, "no" if ua is None else "has",
                                                                    "no" if uc is None else "has"))
                continue
            # the same corners: rotate ours to start at Maya's first vertex
            fv, fo = fa[i], [mapping.index(v) for v in fc[j]]
            if len(fv) != len(fo) or fv[0] not in fo:
                continue
            k = fo.index(fv[0])
            if fo[k:] + fo[:k] != fv:
                continue
            uc = uc[k:] + uc[:k]
            if not close(ua, uc, tol["uv"]):
                bad.append("face %d UVs: Maya %s, ours %s" % (i, f4(ua), f4(uc)))
        if bad:
            r.diff("%s: UVs differ on %d of %d faces" % (n, len(bad), len(fa)))
            r.capped(bad, "  ")


def _corner_uv_count(d):
    """Distinct (vertex, uv) pairs over the face corners (how dump_blender counts UVs)."""
    seen = set()
    for f, uvs in zip(d.get("face_vertices") or [], d.get("face_uvs") or []):
        for v, uv in zip(f, uvs or []):
            seen.add((v, round(uv[0], 5), round(uv[1], 5)))
    return len(seen)


def _corner_shift(fa_i, fc_j, mapping):
    """Offset that rotates our face's corners to start at Maya's first vertex, or None if not the same loop."""
    fv, fo = fa_i, [mapping.index(v) if v in mapping else -1 for v in fc_j]
    if len(fv) != len(fo) or fv[0] not in fo:
        return None
    k = fo.index(fv[0])
    return k if fo[k:] + fo[:k] == fv else None


def _cmp_extras(r, n, a, c, tol, mapping, face_map):
    """Opt-in data (PARITY["dump"]): face-corner normals, edge creases, skin weights, blend shape weights."""
    if "face_normals" in a:
        if "face_normals" not in c:
            r.diff("%s: normals not dumped in ours" % n)
        elif face_map is None:
            r.note("%s: normals not compared (faces don't match)" % n)
        else:
            bad = []
            for i, j in enumerate(face_map):
                k = _corner_shift(a["face_vertices"][i], c["face_vertices"][j], mapping)
                if k is None:
                    continue
                na, nc = a["face_normals"][i], c["face_normals"][j]
                nc = nc[k:] + nc[:k]
                if not close(na, nc, tol["normal"]):
                    bad.append("face %d normals: Maya %s, ours %s" % (i, f4(na), f4(nc)))
            if bad:
                r.diff("%s: vertex normals differ on %d of %d faces" % (n, len(bad), len(face_map)))
                r.capped(bad, "  ")
    if "creases" in a:
        ca, cc = a["creases"], c.get("creases")
        if cc is None:
            r.diff("%s: creases not dumped in ours" % n)
        elif mapping is None:
            if sorted(ca.values()) != sorted(round(v, 4) for v in cc.values()):
                r.diff("%s creases: Maya %s, ours %s" % (n, f4(sorted(ca.values())), f4(sorted(cc.values()))))
        else:
            cm = {}
            for key, v in cc.items():
                x, y = (mapping.index(int(t)) for t in key.split("-"))
                cm["%d-%d" % tuple(sorted((x, y)))] = v
            if not close(ca, cm, tol["out"]) or ca.keys() != cm.keys():
                r.diff("%s edge creases (Maya sharpness; ours 10 * crease^2): Maya %s, ours %s" % (
                    n, f4(sorted(ca.items())), f4(sorted(cm.items()))))
    if "skin" in a:
        sa, sc = a["skin"], c.get("skin")
        if sa and not sc:
            r.diff("%s: no skin in ours" % n)
        elif sa and sc:
            if sorted(sa["influences"]) != sorted(sc["influences"]):
                r.diff("%s skin influences: Maya %s, ours %s" % (n, sa["influences"], sc["influences"]))
            wa, wc = sa["weights"], sc["weights"]
            if mapping is not None and len(wa) == len(wc):
                bad = []
                for i, wi in enumerate(wa):
                    wj = wc[mapping[i]]
                    keys = set(wi) | set(wj)
                    if any(abs(wi.get(k, 0.0) - wj.get(k, 0.0)) > tol["weight"] for k in keys):
                        bad.append("vertex %d: Maya %s, ours %s" % (
                            i, f4(sorted(wi.items())), f4(sorted(wj.items()))))
                if bad:
                    r.diff("%s: skin weights differ on %d of %d vertices" % (n, len(bad), len(wa)))
                    r.capped(bad, "  ")
            else:
                r.note("%s: skin weights not compared (vertices don't match)" % n)
    if "blendshape" in a:
        ba, bc = a["blendshape"], c.get("blendshape")
        if bc is None:
            r.diff("%s: blend shapes not dumped in ours" % n)
        elif not close(ba, bc, tol["out"]):
            r.diff("%s blend shape weights: Maya %s, ours %s" % (n, f4(sorted(ba.items())),
                                                                f4(sorted((bc or {}).items()))))


def cmp_constraints(r, m, b):
    ca, cb = m.get("constraints"), b.get("constraints")
    if ca is None:
        return
    if cb is None:
        r.diff("constraints not dumped in ours")
        return
    ka = sorted((x["owner"], x["type"]) for x in ca)
    kb = sorted((x["owner"], x["type"]) for x in cb)
    if ka != kb:
        r.diff("constraints (owner, type): Maya %s, ours %s" % (ka, kb))
    na, nb = sorted(x["name"] for x in ca), sorted(x["name"] for x in cb)
    if na != nb:
        r.note("constraint names: Maya %s, ours %s" % (na, nb))


def cmp_meshes(r, m, b, tol, skip=()):
    mm, bm = m.get("meshes", {}), b.get("meshes", {})
    by_tf = {v["transform"]: k for k, v in bm.items()}
    pairs, lost = [], []
    for n, a in mm.items():
        if n in bm:
            pairs.append((n, n))
        elif a["transform"] in by_tf:
            r.diff("Maya names the shape %s, ours %s" % (n, by_tf[a["transform"]]))
            pairs.append((n, by_tf[a["transform"]]))
        else:
            lost.append(n)
    used = {p[1] for p in pairs}
    extra = [n for n in bm if n not in used]
    # a result mesh named differently: pair it by its newest history node (e.g. polyCBoolOp1 on polySurface1 in Maya,
    # on pCube1 in ours)
    hm, hb = m.get("history", {}), b.get("history", {})

    def head(h, n):
        x = (h.get(n) or [None])[0]
        return x[0] if isinstance(x, list) else x
    for n in list(lost):
        hn = head(hm, n)
        cands = [o for o in extra if hn and head(hb, o) == hn]
        if len(cands) == 1:
            r.diff("Maya's mesh %s (%s) is %s (%s) in ours (same newest history node %s)" % (
                n, mm[n]["transform"], cands[0], bm[cands[0]]["transform"], hn))
            pairs.append((n, cands[0]))
            lost.remove(n)
            extra.remove(cands[0])
    if len(lost) == 1 and len(extra) == 1:      # one result mesh each, named differently: compare the geometry
        r.diff("Maya's mesh %s (%s) is %s (%s) in ours" % (lost[0], mm[lost[0]]["transform"], extra[0],
                                                          bm[extra[0]]["transform"]))
        pairs.append((lost[0], extra[0]))
        lost, extra = [], []
    for n in lost:
        r.diff("mesh %s missing in ours" % n)
    for n in extra:
        r.diff("mesh %s only in ours" % n)
    for n, o in pairs:
        cmp_mesh(r, n, mm[n], bm[o], tol, skip)


def cmp_nurbs(r, m, b, tol):
    """Opt-in "nurbs": degree, spans, form, CV counts and CV world positions per curve / surface shape."""
    mn, bn = m.get("nurbs"), b.get("nurbs")
    if mn is None:
        return
    bn = bn or {}
    by_tf = {}
    for k, v in bn.items():
        by_tf.setdefault(v["transform"], k)
    used = set()
    for n, a in mn.items():
        o = n if n in bn else by_tf.get(a["transform"])
        if o is None:
            r.diff("NURBS %s (%s) missing in ours" % (n, a["transform"]))
            continue
        used.add(o)
        c = bn[o]
        if o != n:
            r.note("Maya names the NURBS shape %s, ours %s" % (n, o))
        if (a.get("type") == c.get("type") == "nurbsSurface" and a["cv_counts"] != c["cv_counts"]
                and a["cv_counts"] == c["cv_counts"][::-1]):
            nu, nv = c["cv_counts"]     # ours runs the other way: read our V as Maya's U
            c = dict(c, degree=c["degree"][::-1], spans=c["spans"][::-1], form=c["form"][::-1],
                     cv_counts=[nv, nu], cvs=[c["cvs"][u * nv + v] for v in range(nv) for u in range(nu)])
            r.diff("%s: U and V swapped (Maya U = our V; compared transposed)" % n)
        for key in ("type", "degree", "spans", "form", "cv_counts"):
            if a.get(key) != c.get(key):
                r.diff("%s %s: Maya %s, ours %s" % (n, key, f4(a.get(key)), f4(c.get(key))))
        pa, pc = a["cvs"], c["cvs"]
        if len(pa) != len(pc):
            continue
        bad = [(i, dist(p, q)) for i, (p, q) in enumerate(zip(pa, pc)) if dist(p, q) > tol["pos"]]
        if not bad:
            continue
        mapping = _match_points(pa, pc, tol["pos"])
        if mapping is not None:
            r.diff("%s: same CVs, different CV order (%d of %d)" % (n, sum(1 for i, j in enumerate(mapping) if i != j),
                                                                     len(pa)))
        else:
            bad.sort(key=lambda x: -x[1])
            r.diff("%s: %d of %d CVs differ (max %.4g cm)" % (n, len(bad), len(pa), bad[0][1]))
            r.capped(["cv %d: Maya %s, ours %s" % (i, f4(pa[i]), f4(pc[i])) for i, _ in bad], "  ")
    extra = [k for k in bn if k not in used]
    if extra:
        r.diff("NURBS shapes only in ours: %s" % ", ".join(extra))


def cmp_history(r, m, b):
    mh, bh = m.get("history", {}), b.get("history", {})
    for n, ha in mh.items():
        hb = bh.get(n)
        if hb is None:
            continue
        if ha == hb:
            continue
        na, nb = [x[0] for x in ha], [x[0] if isinstance(x, list) else x for x in hb]
        if na != nb:
            r.diff("%s history: Maya %s, ours %s" % (n, ", ".join(na) or "(none)", ", ".join(nb) or "(none)"))
        else:
            ta, tb = [x[1] for x in ha], [x[1] for x in hb]
            r.diff("%s history node types: Maya %s, ours %s" % (n, ", ".join(ta), ", ".join(tb)))


def cmp_anim(r, m, b, tol, io=False):
    ma, ba = m.get("anim", {}), b.get("anim", {})
    for k in ma:
        if k not in ba:
            r.diff("animation %s missing in ours" % k)
            continue
        a, c = ma[k], ba[k]
        if not close(a["times"], c["times"], 1e-6):
            r.diff("%s key times: Maya %s, ours %s" % (k, f4(a["times"]), f4(c["times"])))
        if not close(a["values"], c["values"], tol["out"]):
            r.diff("%s key values: Maya %s, ours %s" % (k, f4(a["values"]), f4(c["values"])))
        frames = [f for f in a["samples"] if not io or f in c["samples"]]    # io: our dump may sample other frames
        bad = [(f, a["samples"][f], c["samples"].get(f)) for f in frames
               if not close(a["samples"][f], c["samples"].get(f), tol["out"])]
        if bad:
            worst = max(bad, key=lambda x: abs(x[1] - x[2]) if num(x[2]) else 1e9)
            r.diff("%s in-between values differ on %d frames (worst frame %s: Maya %s, ours %s)" % (
                k, len(bad), worst[0], f4(worst[1]), f4(worst[2])))
        if a.get("tangents_in") and c.get("tangents_in"):
            r.note("%s tangents: Maya %s/%s, ours %s/%s" % (k, a["tangents_in"][0], a["tangents_out"][0],
                                                          c["tangents_in"][0], c["tangents_out"][0]))
    only = [k for k in ba if k not in ma]
    if only and io:     # exchange files key every channel of an animated transform / joint
        r.note("animation only in ours (file keys every channel): %s" % ", ".join(only))
    elif only:
        for k in only:
            r.diff("animation %s only in ours" % k)


def cmp_selection(r, m, b):
    if m.get("selection_objects") != b.get("selection_objects"):
        r.diff("selection: Maya %s, ours %s" % (m.get("selection_objects"), b.get("selection_objects")))
    elif m.get("selection") != b.get("selection"):
        r.note("ls -sl: Maya %s, ours %s" % (m.get("selection"), b.get("selection")))
    ta, tb = m.get("scene", {}).get("time"), b.get("scene", {}).get("time")
    if ta != tb:
        r.diff("current time: Maya %s, ours %s" % (ta, tb))


# file interop rows (scenarios 300+, see common.py): sections left out of "<name>@<fmt>" / "<name>@re-<fmt>" rows.
# Exchange files carry no construction history, no query results and no selection; OBJ has no transforms (world-space
# points under one group per mesh) and no animation; Alembic animation is a cache (Maya AlembicNode, Blender
# Transform/Mesh Sequence Cache), not key frames.
IO_SKIP = {"*": ["history", "outputs", "selection"], "obj": ["transforms", "anim", "constraints"],
           "abc": ["anim"]}


# a Maya ASCII file keeps construction history: the kit's .ma import replays it (history compared); its export bakes
IO_KEEP_IMPORT = {"ma": ["history"]}


def io_skip(fmt, parity):
    extra = (parity or {}).get("io_skip") or {}
    return set(IO_SKIP["*"]) | set(IO_SKIP.get(fmt, ())) | set(extra.get("*", ())) | set(extra.get(fmt, ()))


def compare(name, m, b, parity=None, sections_skip=()):
    r = Report()
    if parity is not None:          # the scenario file's current header wins over the one recorded with the golden
        m = dict(m, parity=parity)
    tol = dict(TOL, **(m.get("parity", {}).get("tol") or {}))
    acc = m.get("parity", {}).get("accepted_skip") or {}   # Maya-side artefacts (see the header's "accepted")
    if acc and b is not None:
        drop = set(acc.get("outputs", ()))
        m = dict(m, outputs={k: v for k, v in m.get("outputs", {}).items() if k not in drop})
        m["meshes"] = {n: ({k: v for k, v in d.items() if k != "face_normals"} if n in acc.get("normals", ()) else d)
                       for n, d in m.get("meshes", {}).items()}
        # "anim_samples": [curve keys]: Maya's in-between samples of those curves not compared (key times / values are)
        if acc.get("anim_samples"):
            m["anim"] = {k: (dict(v, samples={}) if k in acc["anim_samples"] else v)
                         for k, v in m.get("anim", {}).items()}
        # "face_uvs": {mesh: [face ids]}: those faces' corner UVs (and the UV count) taken as ours (Maya rounding noise)
        for n, faces in (acc.get("face_uvs") or {}).items():
            md, bd = m["meshes"].get(n), b.get("meshes", {}).get(n)
            if md and bd and len(md.get("face_uvs", ())) == len(bd.get("face_uvs", ())):
                fu = list(md["face_uvs"])
                for fi in faces:
                    fu[fi] = bd["face_uvs"][fi]
                m["meshes"][n] = dict(md, face_uvs=fu, uv_count=bd.get("uv_count"))
        # "parents": {transform: [our parent, Maya parent]}: a parent Blender can't have (Maya's curve on surface sits
        # under the surface *shape*; Blender parents to the surface object), compared as Maya's
        for t, (ours, theirs) in (acc.get("parents") or {}).items():
            bt = b.get("transforms", {}).get(t)
            if bt is not None and bt.get("parent") == ours:
                b = dict(b, transforms=dict(b["transforms"], **{t: dict(bt, parent=theirs)}))
        # "unevaluated": [transforms]: Maya left their animated channels un-evaluated (a key set at another time keeps
        # the value until the time changes); Blender evaluates animation at once. Their channel values, world matrix,
        # pivot and mesh points are taken as ours; keys and query results are still compared
        for t in acc.get("unevaluated") or ():
            mt, bt = m.get("transforms", {}).get(t), b.get("transforms", {}).get(t)
            if mt is not None and bt is not None:
                live = ("translate", "rotate", "scale", "world_matrix", "rotate_pivot_ws")
                m = dict(m, transforms=dict(m["transforms"], **{t: dict(mt, **{k: bt[k] for k in live if k in bt})}))
            for n, md in list(m.get("meshes", {}).items()):
                bd = b.get("meshes", {}).get(n)
                if md.get("transform") == t and bd is not None and "points" in bd:
                    m["meshes"] = dict(m["meshes"], **{n: dict(md, points=bd["points"])})
        # "shape_names": {our shape: Maya shape}: Maya let two transforms keep shapes of one name (its dump keeps the
        # last one under that name); Blender names are unique, so our shape is compared as Maya's under Maya's name
        for ours, theirs in (acc.get("shape_names") or {}).items():
            b = dict(b, transforms={k: (dict(v, shape=theirs) if v.get("shape") == ours else v)
                                    for k, v in b.get("transforms", {}).items()})
            for sec in ("meshes", "history"):
                d = dict(b.get(sec, {}))
                if ours in d:
                    d[theirs] = d.pop(ours)
                b[sec] = d
    if b is None:
        r.diff("no Blender result (run run_blender.py)")
        return r
    if b.get("status") == "unsupported":
        for u in b.get("unsupported", []):
            r.diff("unsupported: %s" % u)
    elif b.get("status") == "error":
        r.diff("error in ours: %s" % b.get("error"))
    if m.get("status") != "ok":
        r.diff("Maya run status %s: %s" % (m.get("status"), m.get("error")))
    if b.get("app") == "maya-reimport":
        r.note("Maya File > Import of the kit's %s export; scene built by %s" % (b.get("format"), b.get("source")))
    for cmd, how in b.get("adapted") or []:
        r.note("%s is not in the kit's cmds shim: run through the harness stand-in %s" % (cmd, how))
    if b.get("dump_error"):
        r.diff("Blender dump error: %s" % b["dump_error"].strip().splitlines()[-1])
    sk = set(sections_skip)
    # header "skip" sections (a runtime command that changes nothing from a script in Maya; 1437, 1445)
    hs = {k for k in (m.get("parity", {}).get("skip") or ()) if k in ("meshes", "history", "outputs", "selection")}
    if hs:
        r.note("not compared (scenario header): %s" % ", ".join(sorted(hs)))
    if "outputs" not in sk | hs:
        cmp_outputs(r, m, b, tol)
    if "transforms" not in sk:
        cmp_transforms(r, m, b, tol)
    else:
        missing = [n for n in m.get("transforms", {}) if m["transforms"][n].get("shape_type") == "mesh"
                   and n not in b.get("transforms", {})]
        if missing:
            r.note("mesh transforms named differently in ours: %s (ours: %s)" % (
                ", ".join(missing), ", ".join(b.get("transforms", {}))))
    skip = tuple(m.get("parity", {}).get("skip") or ()) + (
        ("uv_sets",) if "uv_sets" in (m.get("parity", {}).get("dump") or ()) else ()) + (
        ("edge_ids", "io") if sk else ())   # exchange files don't store edge ids (readers number edges themselves)
    if "meshes" not in hs:
        cmp_meshes(r, m, b, tol, skip)
    cmp_nurbs(r, m, b, tol)
    if "mash" in m:                 # opt-in MASH per-point output (mash_dump.py)
        import mash_dump
        mash_dump.compare(r, m, b, tol, f4, close, angle_close)
    if "xgen" in m:                 # opt-in interactive groom descriptions (xgen_dump.py, compare_xgen.py)
        import compare_xgen
        compare_xgen.compare(r, m, b, tol, f4)
    if "history" not in sk | hs:
        cmp_history(r, m, b)
    if "constraints" not in sk:
        cmp_constraints(r, m, b)
    if "anim" not in sk:
        cmp_anim(r, m, b, tol, io=bool(sk))
    if "selection" not in sk | hs:
        cmp_selection(r, m, b)
    if "materials" in (m.get("parity", {}).get("dump") or ()):
        cmp_materials(r, m, b)
    if "layers" in (m.get("parity", {}).get("dump") or ()):
        cmp_layers_sets(r, m, b)
    if sk:
        r.note("file interop row: not compared: %s" % ", ".join(sorted(sk)))
    return r


def cmp_materials(r, m, b):
    """Opt-in "materials": per mesh, the material of every face (by face id) and each material's colour."""
    mm, bm = m.get("materials") or {}, b.get("materials") or {}
    for n, a in mm.items():
        c = bm.get(n)
        if c is None:
            r.diff("materials of %s: Maya %s, ours not dumped" % (n, sorted(set(a.get("faces") or []))))
            continue
        fa, fc = a.get("faces") or [], c.get("faces") or []
        if fa != fc:
            bad = [i for i, (x, y) in enumerate(zip(fa, fc)) if x != y]
            if len(fa) != len(fc):
                r.diff("%s material per face: Maya %d faces, ours %d" % (n, len(fa), len(fc)))
            else:
                r.diff("%s material differs on %d of %d faces (face %d: Maya %s, ours %s)" % (
                    n, len(bad), len(fa), bad[0], fa[bad[0]], fc[bad[0]]))
        for mat, col in (a.get("colors") or {}).items():
            cc = (c.get("colors") or {}).get(mat)
            if cc is not None and not close(col, cc, 1e-3):
                r.diff("material %s colour: Maya %s, ours %s" % (mat, f4(col), f4(cc)))


def cmp_layers_sets(r, m, b):
    """Opt-in "layers": display layers (members, visibility, displayType) and object sets (members)."""
    for key in ("display_layers", "sets"):
        a, c = m.get(key) or {}, b.get(key)
        if c is None:
            r.diff("%s not dumped in ours" % key)
            continue
        for n in a:
            if n not in c:
                r.diff("%s %s missing in ours" % (key[:-1].replace("_", " "), n))
            elif not close(a[n], c[n], 1e-6):
                r.diff("%s %s: Maya %s, ours %s" % (key[:-1].replace("_", " "), n, a[n], c[n]))
        for n in c:
            if n not in a:
                r.diff("%s %s only in ours" % (key[:-1].replace("_", " "), n))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-k")
    ap.add_argument("--report", default=os.path.join(common.HERE, "report.md"))
    args = ap.parse_args()
    rows, sections = [], []
    jobs = []
    for name, path in common.scenario_files(args.k):
        parity = common.header(path)[1]
        if not parity.get("io_only"):
            jobs.append((name, name, path, os.path.join(common.OUT, name + ".json"), ()))
        for fmt in common.import_formats(parity):
            jobs.append(("%s@%s" % (name, fmt), name, path, os.path.join(common.OUT, "%s@%s.json" % (name, fmt)),
                         io_skip(fmt, parity) - set(IO_KEEP_IMPORT.get(fmt, ()))))
        for fmt in common.reexport_formats(parity):
            jobs.append(("%s@re-%s" % (name, fmt), name, path,
                         os.path.join(common.OUT_REIMPORT, "%s@%s.json" % (name, fmt)), io_skip(fmt, parity)))
    for row, name, path, op, sk in jobs:
        gp = os.path.join(common.GOLDEN, name + ".json")
        if not os.path.exists(gp):
            rows.append((row, "NO GOLDEN", 0, "", ""))
            continue
        with open(gp) as fh:
            m = json.load(fh)
        b = None
        if os.path.exists(op):
            with open(op) as fh:
                b = json.load(fh)
        r = compare(row, m, b, common.header(path)[1], sk)
        if sk:
            # differences Maya's own round trip of the same format has too are the format's, not the kit's
            fmt = row.rsplit("@", 1)[1].replace("re-", "")
            cp = os.path.join(common.OUT_REIMPORT, "%s@ctl-%s.json" % (name, fmt))
            if os.path.exists(cp):
                with open(cp) as fh:
                    cd = json.load(fh)
                ctl = compare(row, m, cd, common.header(path)[1], sk)
                same = set(ctl.lines)
                # also an item Maya's round trip gets wrong the same way, within tolerance (float noise makes the
                # lines differ): it differs from the golden in both, and ours matches the control there
                if b is not None:
                    vs = compare(row, cd, b, common.header(path)[1], sk)

                    def keys(lines):
                        return {ln.split(":")[0] for ln in lines if not ln.startswith("  ")}
                    ck, vk = keys(ctl.lines), keys(vs.lines)
                    block = None
                    for ln in r.lines:
                        if not ln.startswith("  "):
                            k = ln.split(":")[0]
                            block = k if k in ck and k not in vk else None
                        if block is not None:
                            same.add(ln)
                kept = [ln for ln in r.lines if ln not in same]
                gone = [ln for ln in r.lines if ln in same]
                r.lines = kept
                if gone:
                    r.note("%d difference(s) also in Maya's own %s round trip (format limits, not counted): %s" % (
                        len(gone), fmt.upper(), " | ".join(g for g in gone if not g.startswith("  "))[:600]))
            else:
                r.note("no control (Maya's own %s round trip): run run_maya.py --reimport" % fmt.upper())
        name = row
        ok = not r.lines
        status = "PASS" if ok else "FAIL"
        hdr = common.header(path)[1] if path else {}
        limit = hdr.get("limit")
        if hdr.get("unverified"):
            # no valid Maya recording for this row yet: never counted as PASS
            status = "UNVERIFIED"
            r.note("unverified: %s" % hdr["unverified"])
        elif not ok and hdr.get("todo"):
            # Maya recorded ahead (trial window); the kit side is not built yet: counted apart, never PASS
            status = "TODO"
            r.note("todo: %s" % hdr["todo"])
        elif not ok and limit:
            # a documented Blender limit (CLAUDE.md "Known Blender limits"): still a difference, counted apart
            status = "LIMIT"
            r.note("known limit: %s" % limit)
        via = "adapter" if b and b.get("adapted") else ("unsupported" if b and b.get("status") == "unsupported"
                                                         else "")
        issues = ", ".join("#%s" % i for i in (m.get("parity", {}).get("issues") or []))
        rows.append((name, status, len(r.lines), via, issues))
        sec = ["### %s: %s" % (name, status), "", m.get("description", ""), ""]
        if issues:
            sec += ["Issues: %s" % issues, ""]
        sec += ["- " + line for line in r.lines]
        if r.notes:
            sec += [""] + ["- note: " + n for n in r.notes]
        sections.append("\n".join(sec))
        print("%-28s %s  %d difference(s) %s" % (name, status, len(r.lines), via))
    with open(args.report, "w", encoding="utf-8") as fh:
        maya_ver = ""
        g0 = os.path.join(common.GOLDEN, rows[0][0] + ".json") if rows else None
        if g0 and os.path.exists(g0):
            with open(g0) as gh:
                gd = json.load(gh)
            maya_ver = "%s (recorded %s)" % (gd.get("installed", gd.get("version")), gd.get("date"))
        fh.write("# Maya parity report\n\nGenerated %s. Maya golden: %s.\n\n" % (common.now(), maya_ver))
        fh.write("Tolerances: %s. \"adapter\" = the command is missing from the kit's cmds shim and was run "
                 "through the matching kit menu operator (blender_adapters.py).\n\n" % TOL)
        fh.write("| Scenario | Result | Differences | Path | Issues |\n|---|---|---|---|---|\n")
        for row in rows:
            fh.write("| %s | %s | %d | %s | %s |\n" % row)
        fh.write("\n## Details\n\n" + "\n\n".join(sections) + "\n")
    npass = sum(1 for r in rows if r[1] == "PASS")
    nlimit = sum(1 for r in rows if r[1] == "LIMIT")
    nunv = sum(1 for r in rows if r[1] == "UNVERIFIED")
    ntodo = sum(1 for r in rows if r[1] == "TODO")
    extra = ", ".join(t for t in ("%d LIMIT: documented Blender limits" % nlimit if nlimit else "",
                                  "%d UNVERIFIED: no valid Maya recording" % nunv if nunv else "",
                                  "%d TODO: Maya recorded ahead, kit not built yet" % ntodo if ntodo else "") if t)
    print("\n%d / %d PASS%s; report: %s" % (npass, len(rows), " (%s)" % extra if extra else "", args.report))


if __name__ == "__main__":
    main()
