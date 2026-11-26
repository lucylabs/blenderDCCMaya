# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya ASCII: NURBS surfaces (``nurbsSurface`` shapes), read and written.

- Read: a surface made by a NURBS primitive node (``makeNurbSphere / Plane / Cylinder / Cone / Torus .os ->
  shape.cr``) replays the command (``sphere`` / ``nurbsPlane`` ...) with the node's attributes as flags (the node's
  short attribute names are the command's flags); any other surface is built from its ``.cc`` data:
  ``degreeU degreeV formU formV rational``, the U knots, the V knots, the CV count and the CVs in object space,
  V varying fastest (cv[0][0], cv[0][1] ...), a periodic direction listing its ``degree`` repeated CVs too
  (measured in mayapy 2027.3: nurbsPlane -u 1 -v 2 -> 6 U knots, 7 V knots, 20 CVs; sphere -s 4 -nsp 2 -> form V 2,
  9 knots -2..6, 35 CVs).
- Write: every surface as its ``.cc`` data (the kit's Maya record of the surface, operators/surfaces_maya), so Maya
  reads the same CVs and knots whatever history the kit has.
"""

CREATORS = {"makeNurbSphere": "sphere", "makeNurbPlane": "nurbsPlane", "makeNurbCylinder": "cylinder",
            "makeNurbCone": "cone", "makeNurbTorus": "torus"}
FLAGS = {"r", "s", "nsp", "d", "hr", "ssw", "esw", "w", "lr", "u", "v", "msw", "ax", "p", "tol", "ut"}


def _plug(p):
    n, _, a = p.partition(".")
    return n.lstrip("|").rsplit("|", 1)[-1], a


def parse_cc(values):
    """``-type "nurbsSurface"`` data -> dict (degrees, forms, rational, knots, nu, nv, cvs[u][v])."""
    from . import ma_file as F
    v = [F.num(x) for x in values]
    du, dv, fu, fv, rat = int(v[0]), int(v[1]), int(v[2]), int(v[3]), bool(v[4])
    i = 5
    nk = int(v[i])
    ku = [float(x) for x in v[i + 1:i + 1 + nk]]
    i += 1 + nk
    nk = int(v[i])
    kv = [float(x) for x in v[i + 1:i + 1 + nk]]
    i += 1 + nk
    ncv = int(v[i])
    i += 1
    per = 4 if rat else 3
    pts = [[float(x) for x in v[i + k * per:i + k * per + 3]] for k in range(ncv)]
    nu = len(ku) - du + 1
    nv = len(kv) - dv + 1
    if nu * nv != ncv:
        raise ValueError(f"nurbsSurface: {ncv} CVs for {nu} x {nv}")
    cvs = [[pts[a * nv + b] for b in range(nv)] for a in range(nu)]
    return {"du": du, "dv": dv, "fu": fu, "fv": fv, "rational": rat, "ku": ku, "kv": kv, "cvs": cvs}


def make(b, n, shape):
    """Make transform ``n`` with NURBS surface ``shape`` (``b``: ma_build.Builder)."""
    from . import ma_file as F
    c = b.cmds
    src = b.upstream(shape.name, ("cr", "create"))
    node = b.sc.node(_plug(src)[0]) if src else None
    if node is not None and node.type in CREATORS:
        kw = {}
        for sa in node.attrs:
            if sa.attr in FLAGS:
                vals = [F.num(x) for x in sa.values]
                kw[sa.attr] = tuple(vals) if len(vals) > 1 else vals[0]
        for k in ("s", "nsp", "d", "u", "v"):
            if k in kw:
                kw[k] = int(kw[k])
        kw.pop("tol", None)
        kw.pop("ut", None)
        r = b._call(CREATORS[node.type], (), dict(kw, n=n.name, ch=True))
        obj = r[0] if isinstance(r, (list, tuple)) else r
        b.made[n.name] = obj
        b._rename_shape(obj, shape.name)
        return
    sa = shape.get("cc", "cached")
    if sa is None:
        b.warn(f"nurbsSurface {shape.name}: no surface data")
        b.made[n.name] = c.group(em=True, n=n.name)
        return
    d = parse_cc(sa.values)
    import bpy
    from ..command_line import cmds_shim as shim
    from ..operators import surfaces_maya
    from ..operators import surfaces_math as sm
    k = shim.linear_factor()
    cvs = [[tuple(shim.from_maya([p[0] * k, p[1] * k, p[2] * k])) for p in row] for row in d["cvs"]]
    s = sm.Surf(cvs, d["ku"], d["kv"], d["du"], d["dv"], d["fu"] == 2, d["fv"] == 2)
    ob = surfaces_maya.new_surface(bpy.context, n.name, s, select=False)
    shim.set_name(ob, n.name)
    b.made[n.name] = ob.name
    b._rename_shape(ob.name, shape.name)


def write(w, name, shape, ob):
    """Emit ``shape`` (a SURFACE object ``ob``) as a nurbsSurface with its ``.cc`` data (``w``: ma_writer.Writer)."""
    from .ma_writer import _n, _q
    from ..operators import surfaces_maya
    s = surfaces_maya.read_surface(ob)          # world space
    inv = ob.matrix_world.inverted()
    conv = w._local_maya(ob)
    from mathutils import Vector
    nu, nv = s.num_cvs
    pts = [conv(inv @ Vector(s.cvs[a][b])) for a in range(nu) for b in range(nv)]
    fu = 2 if s.periodic_u else 0
    fv = 2 if s.periodic_v else 0
    w.emit(f"createNode nurbsSurface -n {_q(shape)} -p {_q(name)};")
    w.emit('\tsetAttr -k off ".v";')
    body = [f"{s.degree_u} {s.degree_v} {fu} {fv} no",
            f"{len(s.knots_u)} " + " ".join(_n(x) for x in s.knots_u),
            f"{len(s.knots_v)} " + " ".join(_n(x) for x in s.knots_v), "", str(len(pts))]
    body += [" ".join(_n(x) for x in p) for p in pts]
    w.emit('\tsetAttr ".cc" -type "nurbsSurface" \n\t\t' + "\n\t\t".join(body) + "\n\t\t;")
    w.connects.append(f'connectAttr "{shape}.iog" ":initialShadingGroup.dsm" -na;')
