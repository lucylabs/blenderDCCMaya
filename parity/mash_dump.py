"""Opt-in "mash" dump (PARITY["dump"]): every MASH network's per-point output, in Maya axes / centimetres / degrees.

    PARITY = {"dump": ["mash"]}                 # the current frame
    PARITY = {"dump": ["mash@1,12,24"]}         # those frames (the time is restored afterwards)

data["mash"] = {waiter: {"output": node type of the output node ("MASH_Repro" / "instancer"), "frames": {frame:
{"count": n, "position": [[x, y, z] ...], "rotation": [...] (degrees), "scale": [...], "id": [...],
"visibility": [...], "objectIndex": [...], "color": [[r, g, b] ...]}}}}

Maya side (mayapy): the waiter's ``outputPoints`` array data (public ``MFnArrayAttrsData``; read through the API 1
module ``maya.OpenMaya`` because the MASH plug-in rebinds ``maya.api.OpenMaya`` in its package scope).
Blender side: the kit's MASH evaluation of the network's Geometry Nodes point stream
(``operators/mash_nodes.points``), which is what its Instancer / Repro output instances.
"""

KEYS_VEC = ("position", "rotation", "scale", "color")
KEYS_NUM = ("id", "visibility", "objectIndex", "frame")


def frames_of(extras, current):
    for e in extras or ():
        if isinstance(e, str) and e.startswith("mash@"):
            return [float(x) for x in e[5:].split(",") if x.strip()]
    return [float(current)]


def wanted(extras):
    return any(isinstance(e, str) and (e == "mash" or e.startswith("mash@")) for e in extras or ())


def _r(v):
    return round(float(v), 6)


def dump_maya(extras):
    import maya.cmds as cmds
    import maya.OpenMaya as om1
    try:
        waiters = cmds.ls(type="MASH_Waiter") or []
    except Exception:
        return {}
    out = {}
    now = cmds.currentTime(q=True)
    frames = frames_of(extras, now)
    for w in waiters:
        outs = cmds.listConnections(w + ".instancerMessage", s=False, d=True) or []
        d = {"output": cmds.nodeType(outs[0]) if outs else None, "output_node": outs[0] if outs else None,
             "frames": {}}
        for f in frames:
            cmds.currentTime(f)
            sel = om1.MSelectionList()
            sel.add(w + ".outputPoints")
            plug = om1.MPlug()
            sel.getPlug(0, plug)
            fn = om1.MFnArrayAttrsData(plug.asMObject())
            fr = {}
            for k in KEYS_VEC:
                ok = fn.checkArrayExist(k)
                if ok[0] if isinstance(ok, (list, tuple)) else ok:
                    v = fn.vectorArray(k)
                    fr[k] = [[_r(v[i].x), _r(v[i].y), _r(v[i].z)] for i in range(v.length())]
            for k in [n for n in fn.list() if n.startswith("cs_")]:      # Color node: colour set arrays
                v = fn.vectorArray(k)
                fr[k] = [[_r(v[i].x), _r(v[i].y), _r(v[i].z)] for i in range(v.length())]
            for k in KEYS_NUM:
                ok = fn.checkArrayExist(k)
                if ok[0] if isinstance(ok, (list, tuple)) else ok:
                    try:
                        v = fn.doubleArray(k)
                    except Exception:
                        v = fn.intArray(k)
                    fr[k] = [_r(v[i]) for i in range(v.length())]
            fr["count"] = len(fr.get("position", ()))
            d["frames"]["%g" % f] = fr
        out[w] = d
    cmds.currentTime(now)
    return out


def dump_blender(extras):
    import bpy
    from importlib import import_module
    try:
        mn = import_module("bl_ext.user_default.allset.operators.mash_nodes")
    except ImportError:
        return {}
    scene = bpy.context.scene
    now = scene.frame_current + scene.frame_subframe
    frames = frames_of(extras, now)
    out = {}
    for w in mn.waiters():
        d = {"output": mn.output_type(w), "output_node": mn.output_node(w), "frames": {}}
        for f in frames:
            fr = mn.points(w, frame=f)
            fr = {k: ([[_r(c) for c in p] for p in v] if k in KEYS_VEC or k.startswith("cs_") else [_r(x) for x in v])
                  for k, v in fr.items() if k in KEYS_VEC + KEYS_NUM or k.startswith("cs_")}
            fr["count"] = len(fr.get("position", ()))
            d["frames"]["%g" % f] = fr
        out[w] = d
    scene.frame_set(int(now), subframe=now - int(now))
    return out


def compare(r, m, b, tol, f4, close, angle_close):
    """Report differences of the "mash" sections (both dumps have the same schema)."""
    mm = m.get("mash")
    if mm is None:
        return
    bm = (b or {}).get("mash") or {}
    for w, a in mm.items():
        c = bm.get(w)
        if c is None:
            r.diff("MASH network %s missing in ours" % w)
            continue
        if a.get("output") != c.get("output"):
            r.diff("MASH %s output: Maya %s, ours %s" % (w, a.get("output"), c.get("output")))
        if a.get("output_node") != c.get("output_node"):
            r.diff("MASH %s output node: Maya %s, ours %s" % (w, a.get("output_node"), c.get("output_node")))
        for f, fa in a["frames"].items():
            fc = c["frames"].get(f)
            if fc is None:
                r.diff("MASH %s frame %s missing in ours" % (w, f))
                continue
            if fa["count"] != fc["count"]:
                r.diff("MASH %s frame %s: %d points in Maya, %d in ours" % (w, f, fa["count"], fc["count"]))
                continue
            vis = fa.get("visibility") or [1] * fa["count"]
            for k, t in (("position", tol["pos"]), ("rotation", tol["angle"]), ("scale", tol["scale"]),
                         ("color", 1e-4), ("id", 1e-6), ("visibility", 1e-6), ("objectIndex", 1e-6),
                         ("frame", 1e-4)) + tuple((k, 1e-4) for k in sorted(fa) if k.startswith("cs_")):
                va, vc = fa.get(k), fc.get(k)
                if va is None:
                    continue
                if vc is None:
                    r.diff("MASH %s frame %s: no %s in ours" % (w, f, k))
                    continue
                bad = []
                for i, (p, q) in enumerate(zip(va, vc)):
                    if k not in ("visibility",) and not vis[i]:
                        continue          # a hidden point's other channels don't show
                    if k == "rotation":
                        ok = all(angle_close(x, y, t) for x, y in zip(p, q))
                    elif isinstance(p, list):
                        ok = all(close(x, y, t) for x, y in zip(p, q))
                    else:
                        ok = close(p, q, t)
                    if not ok:
                        bad.append(i)
                if bad:
                    r.diff("MASH %s frame %s %s: %d of %d points differ" % (w, f, k, len(bad), len(va)))
                    r.capped(["point %d: Maya %s, ours %s" % (i, f4(va[i]), f4(vc[i])) for i in bad], "  ")
    for w in bm:
        if w not in mm:
            r.diff("MASH network %s only in ours" % w)
