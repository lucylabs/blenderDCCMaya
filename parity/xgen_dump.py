"""Opt-in "xgen" dump (PARITY["dump"] = ["xgen"]): Interactive Groom spline descriptions (tag groom).

Schema (both sides; Maya axes, centimetres): data["xgen"] = {shape: {
    transform, count (xgmSplineQuery -splineCount), splines: [[cv world xyz, ...] per spline, sorted by root],
    history: [[node, type], ...] (listHistory of the shape, DAG / shading nodes left out, newest first),
    nodes: {node: {attr: value}} (scalar attributes of the xgm* history nodes),
    shape_attrs: {width, widthTaper, widthTaperStart}, bound: [bound mesh shapes]}}

Maya: the spline CVs are read the way an artist exports them, Generate > Cache > Export Cache
(``xgmSplineCache -export``, Alembic) read back with AbcImport into a namespace that is deleted again; the dump runs
last, so the scene change doesn't matter. Blender: the description's evaluated Curves points; history, node values and
shape attributes come from the kit's own cmds (``listHistory`` / ``getAttr``) like the rest of the dump.
"""

import os
import tempfile

SHAPE_ATTRS = ("width", "widthTaper", "widthTaperStart")
_SKIP = {"message", "caching", "frozen", "isHistoricallyInteresting", "nodeState", "binMembership"}


def _round_key(sp):
    return tuple(round(c, 3) for c in sp[0]) if sp else ()


def _short(p):
    return p.rsplit("|", 1)[-1] if p else p


# --- Maya --------------------------------------------------------------------------------------------------------------

def _maya_splines(cmds, tf):
    for plug in ("AbcExport", "AbcImport"):
        if not cmds.pluginInfo(plug, q=True, loaded=True):
            cmds.loadPlugin(plug, quiet=True)
    path = os.path.join(tempfile.mkdtemp(prefix="xgdump"), "c.abc")
    cmds.select(tf)
    cmds.xgmSplineCache(export=True, j=['-file %s -df "ogawa" -fr 1 1 -step 1 -wfw -obj %s' % (path, tf)])
    ns = cmds.namespace(add="xgdump")
    cmds.namespace(set=ns)
    try:
        cmds.AbcImport(path)
    finally:
        cmds.namespace(set=":")
    out = []
    for c in cmds.ls(ns + ":*", type="nurbsCurve", long=True) or []:
        out.append([[float(x) for x in p] for p in cmds.getAttr(c + ".cv[*]")])
    cmds.namespace(removeNamespace=ns, deleteNamespaceContent=True)
    return sorted(out, key=_round_key)


def _maya_value(v):
    if isinstance(v, (bool, int, float, str)):
        return v
    if isinstance(v, list) and len(v) == 1 and isinstance(v[0], tuple) and all(isinstance(x, (int, float))
                                                                              for x in v[0]):
        return [float(x) for x in v[0]]
    return None


def maya(cmds, history):
    out = {}
    for shape in cmds.ls(type="xgmSplineDescription", long=True) or []:
        tf = cmds.listRelatives(shape, parent=True, fullPath=True)[0]
        d = {"transform": _short(tf), "count": cmds.xgmSplineQuery(shape, splineCount=True)}
        d["history"] = history(shape)
        nodes = {}
        for n, t in d["history"]:
            if not t.startswith("xgm"):
                continue
            vals = {}
            for a in cmds.listAttr(n, scalar=True, write=True) or []:
                if a in _SKIP or "." in a:
                    continue
                try:
                    v = _maya_value(cmds.getAttr(n + "." + a))
                except Exception:
                    continue
                if v is not None:
                    vals[a] = v
            nodes[n] = vals
        d["nodes"] = nodes
        d["shape_attrs"] = {a: float(cmds.getAttr(shape + "." + a)) for a in SHAPE_ATTRS}
        d["bound"] = [_short(m) for m in cmds.xgmSplineQuery(shape, listBoundMeshes=True) or []]
        out[_short(shape)] = d
    sel = cmds.ls(sl=True) or []
    for shape, d in out.items():          # last: the Alembic round trip changes the scene
        try:
            d["splines"] = _maya_splines(cmds, d["transform"]) if d["count"] else []
        except Exception as ex:
            d["splines_error"] = repr(ex)
    cmds.select(sel) if sel else cmds.select(clear=True)
    return out


# --- Blender -----------------------------------------------------------------------------------------------------------

def _blender_history(cmds, bpy, shape):
    """The kit's listHistory of the shape minus DAG nodes and shading bookkeeping (like dump_maya._history)."""
    shim = __import__(_kit() + ".command_line.cmds_shim", fromlist=["x"])
    dag = {o.name for o in bpy.context.scene.objects} | {shim.shape_of(o) for o in bpy.context.scene.objects}
    out = []
    for h in cmds.listHistory(shape) or []:
        h = _short(h)
        if h in dag:
            continue
        t = cmds.nodeType(h)
        if t in ("groupId", "groupParts", "shadingEngine"):
            continue
        out.append([h, t])
    return out


def _kit():
    import sys
    for name in sys.modules:
        if name.endswith(".command_line.cmds_shim"):
            return name[:-len(".command_line.cmds_shim")]
    return "allset"


def blender(cmds, bpy, pt):
    """``pt``: Blender world point -> Maya axes / cm (dump_blender._pt)."""
    out = {}
    dg = bpy.context.evaluated_depsgraph_get()
    for ob in bpy.context.scene.objects:
        if ob.type != 'CURVES':
            continue
        try:
            if cmds.nodeType(ob.data.name) != "xgmSplineDescription":
                continue
        except Exception:
            continue
        ev = ob.evaluated_get(dg)
        mw = ev.matrix_world
        cv = ev.data
        pos = [mw @ p.position for p in cv.points]
        splines = []
        for c in cv.curves:
            splines.append([list(pt(pos[i])) for i in range(c.first_point_index, c.first_point_index + c.points_length)])
        shape = ob.data.name
        d = {"transform": ob.name, "count": cmds.xgmSplineQuery(shape, splineCount=True),
             "splines": sorted(splines, key=_round_key)}
        d["history"] = _blender_history(cmds, bpy, shape)
        nodes = {}
        for n, t in d["history"]:
            if not str(t).startswith("xgm"):
                continue
            vals = {}
            for a in cmds.listAttr(n) or []:
                try:
                    v = cmds.getAttr(n + "." + a)
                except Exception:
                    continue
                if isinstance(v, list) and len(v) == 1 and isinstance(v[0], tuple):
                    v = [float(x) for x in v[0]]
                if isinstance(v, (bool, int, float, str, list)):
                    vals[a] = v
            nodes[n] = vals
        d["nodes"] = nodes
        sa = {}
        for a in SHAPE_ATTRS:
            try:
                sa[a] = float(cmds.getAttr(shape + "." + a))
            except Exception as ex:
                sa[a] = "error: %s" % ex
        d["shape_attrs"] = sa
        try:
            d["bound"] = [_short(m) for m in cmds.xgmSplineQuery(shape, listBoundMeshes=True) or []]
        except Exception as ex:
            d["bound"] = ["error: %s" % ex]
        out[shape] = d
    return out
