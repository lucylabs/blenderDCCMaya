# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 15b: caching (parity scenarios 2714-2741; values from Maya 2027.3).

- Keys on a deformer node's attributes: ``setKeyframe bend1 -at curvature -t 5 -v 90`` (or ``bend1.curvature``)
  keys the kit deformer's Channel Box row (``deformers.attrs``; Maya's deformer attributes are keyable); the key
  curve is ``bend1_curvature`` (animCurveTA for an angle, animCurveTU otherwise) in the shape's history.
- Cache > Geometry Cache (MEL ``geometryCache`` = Create New Cache, ``geometryExportCache``,
  ``geometryReplaceCache``, ``geometryMergeCache``, ``deleteGeometryCache``, ``geometryAppendCache``,
  ``geometryReplaceCacheFrames``, ``geometryDeleteCacheFrames``, ``deleteHistoryAheadOfGeomCache``,
  Enable / Disable All Caches On Selected) and nCache (``nClothCache``, ``nClothReplaceCache``,
  ``nClothMergeCache``, ``cacheAppend``, ``replaceCacheFrames``, ``fluidDeleteCacheFrames``, ``fluidDeleteCache``,
  Enable / Disable All Caches on Selected, Transfer Cache To Input Mesh) with default options, on the kit's point
  caches (operators/geometry_cache.py: a PC2 file played by a Mesh Cache modifier). Create plays the time slider range
  and leaves the time at its end, like Maya; the files go to the workspace's ``fileCache`` folder / the scene name
  (``untitled``). ``cacheFile`` (``<shape>CacheN``, an nCloth's ``nClothShapeNCacheN``), ``historySwitch``
  (``cacheSwitchN``, a Geometry Cache's) and ``cacheBlend`` (``cacheBlendN``, Merge Caches: a new cache of the
  enabled caches' frames, the old ones disabled; the cacheBlend is selected) are listed by ``ls -type``, typed by
  ``nodeType``, read by ``getAttr`` (``enable`` also set by ``setAttr``) and in the shape's history. Append writes
  from the current time to the time slider's end; Replace / Delete Cache Frames work on the current frame; Delete
  Cache keeps the files. Delete History Ahead of Cache changes nothing with Maya 2027.3's default options (parity
  2724). An nCloth's cache holds Blender's cloth simulation (not Maya's Nucleus solve).
- nCache > Create New Cache / Merge / Replace > Maya Fluid: the kit's fluid containers hold no simulation (no
  solver), so there is nothing to cache; like Maya with a container that has no dynamics nothing is made.
- nCache > Create Particle Disk Cache (``dynGlobals1``, ``useParticleDiskCache`` on; ``dynGlobals -q -active``),
  Memory Caching > Enable / Disable / Delete (a particle shape's ``cacheData``; Delete clears the cached frames and
  leaves Memory Caching on, like Maya).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import os

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["setKeyframe", "ls", "nodeType", "objExists", "getAttr", "setAttr", "listHistory", "delete", "select"]
_PROCS = ["geometryCache", "geometryExportCache", "geometryReplaceCache", "geometryMergeCache", "deleteGeometryCache",
          "geometryAppendCache", "geometryReplaceCacheFrames", "geometryDeleteCacheFrames",
          "deleteHistoryAheadOfGeomCache", "nClothCache", "nClothReplaceCache", "nClothMergeCache", "cacheAppend",
          "replaceCacheFrames", "fluidDeleteCacheFrames", "fluidDeleteCache", "fluidMergeCache",
          "fluidReplaceCache"]
_RUNTIME = ["EnableAllGeometryCache", "DisableAllGeometryCache", "EnableAllCaches", "DisableAllCaches",
            "MoveCacheToInput", "CreateFluidCache", "CreateParticleDiskCache", "EnableMemoryCaching",
            "DisableMemoryCaching", "DeleteMemoryCaching"]
__all__ = _WRAPPED + _PROCS + _RUNTIME + ["dynGlobals"]
MEL_PROCS = tuple(_PROCS)

_BASE = {}
ATTRS = "allset_r15b_attrs"          # particle object: {Maya attribute: value} (cacheData)
OWNER = "owner"                      # cacheFile record: the nCloth node it caches ("" = a Geometry Cache)
UNSAVED_SCENE = "untitled"


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _gc():
    from ..operators import geometry_cache
    return geometry_cache


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _warn(text):
    print(f"// Warning: {text}")


# --- setKeyframe on deformer attributes ------------------------------------------------------------------------------

def _deformer_plugs(names, attrs):
    """[(node, attribute)] when every name is a kit deformer node (``bend1`` / ``bend1.curvature``), else None."""
    from . import cmds_deform_ops2 as d2
    out = []
    for n in names:
        node, _dot, plug = n.partition(".")
        hit = d2.node_of(node) if bpy.data.objects.get(node) is None else None
        if hit is None or hit[0] != "nonLinear":
            return None          # everything else (blendShape targets ...): the setKeyframe registered before
        want = [plug] if plug else ([attrs] if isinstance(attrs, str) else list(attrs or []))
        if not want:
            return None
        for a in want:
            if not all(md is not None and (d2._kit_attr(md, a) is not None and d2._kit_attr(md, a).paths)
                       for _ob, md in hit[1]):
                return None
        out += [(node, a) for a in want]
    return out or None


def _key_deformer(plugs, kwargs):
    from . import cmds_deform_ops2 as d2
    from ..ui import cb_values
    f = _Flags("setKeyframe", kwargs)
    f.get("attribute", "at")
    t = f.get("time", "t")
    v = f.get("value", "v")
    for name in ("breakdown", "bd", "inTangentType", "itt", "outTangentType", "ott"):
        kwargs.pop(name, None)
    f.done()
    scene = bpy.context.scene
    frames = list(t) if isinstance(t, (list, tuple)) else [scene.frame_current if t is None else t]
    count = 0
    for node, attr in plugs:
        _mtype, pairs = d2.node_of(node)
        for _ob, md in pairs:
            a = d2._kit_attr(md, attr)
            if a is None or not a.paths:
                raise RuntimeError(f"setKeyframe: No attribute '{node}.{attr}' the kit can key")
            if v is not None:
                a.set(md, d2._to_kit(a, v))
            for fr in frames:
                for p, i in a.paths:
                    sub, prop = cb_values.path_struct(md, p)
                    if sub.keyframe_insert(prop, index=i, frame=float(fr)):
                        count += 1
    scene.frame_set(scene.frame_current)
    return count


def setKeyframe(*args, **kwargs):
    """``setKeyframe``; also a kit deformer node's attributes (``setKeyframe bend1 -at curvature -t 5 -v 90``)."""
    names = [str(n) for n in _flatten(args)]
    plugs = _deformer_plugs(names, kwargs.get("attribute", kwargs.get("at"))) if names else None
    if plugs is None:
        return _BASE["setKeyframe"](*args, **kwargs)
    return _key_deformer(plugs, dict(kwargs))


def _deformer_curves(ob):
    """[(curve name, type)] of the keyed kit deformer attributes on ``ob`` (Maya: ``bend1_curvature``)."""
    from . import cmds_deform_ops2 as d2
    from ..ui import cb_values
    from .. import compat
    out = []
    keyed = {}
    for node, (_mtype, pairs) in d2.nodes().items():
        for ob2, md in pairs:
            if ob2 is not ob or md is None:
                continue
            for a in _attrs(md):
                for p, i in a.paths:
                    try:
                        sub, prop = cb_values.path_struct(md, p)
                        path = sub.path_from_id(prop)
                    except (ValueError, AttributeError, TypeError):
                        continue
                    idb = sub.id_data
                    if id(idb) not in keyed:
                        keyed[id(idb)] = {fc.data_path for fc in compat.id_fcurves(idb)}
                    if path in keyed[id(idb)]:
                        out.append((f"{node}_{a.key}", "animCurveTA" if a.kind == "ROTATION" else "animCurveTU"))
                        break
    return out


def _attrs(md):
    from ..operators import deformers
    return deformers.attrs(md) or ()


# --- cache targets -------------------------------------------------------------------------------------------------

def _scene_frames():
    lo = int(round(_shim.playbackOptions(q=True, min=True)))
    hi = int(round(_shim.playbackOptions(q=True, max=True)))
    return lo, hi


def _cache_dir():
    rule = ""
    try:
        rule = _shim.workspace(fileRuleEntry="fileCache") or ""
    except (RuntimeError, TypeError, AttributeError):
        rule = ""
    rule = rule or "cache/nCache"
    if not os.path.isabs(rule):
        try:
            root = _shim.workspace(q=True, rootDirectory=True) or ""
        except (RuntimeError, TypeError):
            root = ""
        rule = os.path.join(root or os.getcwd(), rule)
    scene = os.path.splitext(os.path.basename(bpy.data.filepath))[0] if bpy.data.filepath else UNSAVED_SCENE
    return os.path.join(rule, scene)


def _ncloth_of(ob):
    """The nCloth transform of mesh ``ob`` (or ``ob`` itself when it is one), else None."""
    from ..operators import maya_dynamics as dyn
    if ob.get("allset_shape_type") == "nCloth":
        return ob
    return next((o for o in bpy.data.objects if o.get("allset_shape_type") == "nCloth"
                 and str(o.get(dyn.DYN_INPUT, "")) == ob.name), None)


def _ncloth_mesh(ncloth):
    from ..operators import maya_dynamics as dyn
    return bpy.data.objects.get(str(ncloth.get(dyn.DYN_INPUT, "")))


def _geometry_targets(cmd):
    out = [o for o in _shim._selection() if o.type == 'MESH']
    if not out:
        raise RuntimeError(f"{cmd}: Select the geometry to cache")
    return out


def _ncloth_targets(cmd):
    """[(nCloth transform, its mesh object)] of the selection."""
    out = []
    for o in _shim._selection():
        nc = _ncloth_of(o)
        mesh = _ncloth_mesh(nc) if nc is not None else None
        if mesh is not None and (nc, mesh) not in out:
            out.append((nc, mesh))
    if not out:
        raise RuntimeError(f"{cmd}: Select the nCloth objects to cache")
    return out


def _caches(ob, owner):
    """[(name, record)] of ``ob``'s cacheFile nodes made by the Geometry Cache (``owner`` "") or an nCloth."""
    return [(n, r) for n, r in _gc().ordered(ob, "cacheFile") if r.get(OWNER, "") == owner]


def _active(ob, owner):
    caches = _caches(ob, owner)
    on = [c for c in caches if c[1].get("enable", True)]
    return (on or caches or [(None, None)])[-1]


def _taken():
    from . import cmds_r11b_ops
    return cmds_r11b_ops._taken()


def _new_cache(context, ob, shape, owner, frames, cache_name=None):
    gc = _gc()
    name = gc.next_name(shape + "Cache", _taken())
    rec = {"enable": True, "cachePath": _cache_dir(), "cacheName": cache_name or shape, OWNER: owner}
    gc.write(context, ob, rec, frames, shape)
    gc.add_node(ob, name, "cacheFile", **rec)
    gc.attach(ob, name, gc.records(ob)[name])
    return name


def _create(cmd, owner_of):
    """Create New Cache: (object, shape, owner, select) per target; plays the time slider range."""
    context = bpy.context
    lo, hi = _scene_frames()
    frames = list(range(lo, hi + 1))
    made, select = [], []
    for ob, shape, owner, sel in owner_of:
        adding = not owner and bool(_caches(ob, owner))
        made.append(_new_cache(context, ob, shape, owner, frames))
        if adding:
            # Maya's default "add" mode: a second cache on the object goes through a cacheBlend, not a new switch
            if not _gc().ordered(ob, "cacheBlend"):
                _gc().add_node(ob, _gc().next_name("cacheBlend", _taken()), "cacheBlend", **{OWNER: owner})
        elif not owner:
            _gc().add_node(ob, _gc().next_name("cacheSwitch", _taken()), "historySwitch")
        select.append(sel)
    context.scene.frame_set(hi)
    _shim._select_only(select)
    return made


def _remove(ob, owner):
    """The cache nodes of ``ob`` made by the Geometry Cache (``owner`` "") or that nCloth."""
    gc = _gc()
    for n, r in gc.ordered(ob):
        if r.get(OWNER, "") == owner:
            gc.remove_node(ob, n)


def _merge(ob, shape, owner):
    """Merge Caches: a new cache of the enabled caches' frames (later caches win), the old ones off, a cacheBlend."""
    gc = _gc()
    caches = _caches(ob, owner)
    if not caches:
        raise RuntimeError("Merge Caches: the selection has no cache")
    on = [c for c in caches if c[1].get("enable", True)] or caches
    data = {}
    for _n, r in on:
        data.update(gc.frames_of(r))
    if not data:
        raise RuntimeError("Merge Caches: the caches hold no frames")
    name = gc.next_name(shape + "Cache", _taken())
    rec = {"enable": True, "cachePath": _cache_dir(), "cacheName": name, OWNER: owner,
           "sourceStart": float(min(data)), "sourceEnd": float(max(data)), "last": max(data)}
    rec["originalStart"] = rec["startFrame"] = rec["sourceStart"]
    rec["originalEnd"] = rec["sourceEnd"]
    gc.write_pc2(gc.data_path(rec), min(data), [data[f] if f in data else data[max(data)]
                                                for f in range(min(data), max(data) + 1)])
    fps = bpy.context.scene.render.fps / (bpy.context.scene.render.fps_base or 1.0)
    gc.write_xml(rec, shape, fps)
    for n, _r in caches:
        gc.set_attr(ob, n, "enable", False)
    blend = gc.next_name("cacheBlend", _taken())
    gc.add_node(ob, blend, "cacheBlend", **{OWNER: owner})
    gc.add_node(ob, name, "cacheFile", **rec)
    gc.attach(ob, name, gc.records(ob)[name])
    return blend


def _append(ob, shape, owner):
    """Append to Cache: the current time to the time slider's end, added to the enabled cache."""
    gc = _gc()
    name, rec = _active(ob, owner)
    if name is None:
        raise RuntimeError("Append to Cache: the selection has no cache")
    context = bpy.context
    now = context.scene.frame_current
    _lo, hi = _scene_frames()
    keep = gc.frames_of(rec)
    gc.write(context, ob, rec, list(range(now, max(now, hi) + 1)), shape, keep)
    gc.rewrite(context, ob, name, rec, gc.frames_of(rec) or keep)
    gc.attach(ob, name, rec)


def _replace_frame(ob, shape, owner):
    gc = _gc()
    name, rec = _active(ob, owner)
    if name is None:
        raise RuntimeError("Replace Cache Frames: the selection has no cache")
    context = bpy.context
    now = context.scene.frame_current
    data = gc.frames_of(rec)
    rec["deleted"] = [f for f in rec.get("deleted", ()) if f != now]
    data[now] = gc.sample(context, ob, [now])[0]
    rec["last"] = now
    gc.rewrite(context, ob, name, rec, data)


def _delete_frame(ob, owner):
    gc = _gc()
    name, rec = _active(ob, owner)
    if name is None:
        raise RuntimeError("Delete Cache Frames: the selection has no cache")
    now = bpy.context.scene.frame_current
    data = gc.frames_of(rec)
    rec["deleted"] = sorted(set(rec.get("deleted", ())) | {now})
    data.pop(now, None)
    gc.rewrite(bpy.context, ob, name, rec, data)
    bpy.context.scene.frame_set(now)


def _enable(obs, owner_any, value):
    gc = _gc()
    for ob, owner in obs:
        for n, r in gc.ordered(ob, "cacheFile"):
            if owner_any or r.get(OWNER, "") == owner:
                gc.set_attr(ob, n, "enable", value)
    bpy.context.scene.frame_set(bpy.context.scene.frame_current)


def _geo(cmd):
    return [(ob, _shim.shape_of(ob) or ob.name, "", ob) for ob in _geometry_targets(cmd)]


def _ncl(cmd):
    return [(mesh, _shim.shape_of(nc) or nc.name, nc.name, nc) for nc, mesh in _ncloth_targets(cmd)]


def _proc(cmd, args):
    if args:
        raise TypeError(f"{cmd}: the kit runs it with the default options (no arguments)")


# --- Cache > Geometry Cache ------------------------------------------------------------------------------------------

def geometryCache(*args):
    """Cache > Geometry Cache > Create New Cache (default options) of the selected meshes."""
    _proc("geometryCache", args)
    return _create("geometryCache", _geo("geometryCache"))


def geometryExportCache(*args):
    """Cache > Geometry Cache > Export Cache: the selected meshes' points over the time slider written to the cache
    folder; no node is made."""
    _proc("geometryExportCache", args)
    gc = _gc()
    context = bpy.context
    lo, hi = _scene_frames()
    paths = []
    for ob, shape, _owner, _sel in _geo("geometryExportCache"):
        rec = {"cachePath": _cache_dir(), "cacheName": shape}
        gc.write(context, ob, rec, list(range(lo, hi + 1)), shape)
        paths.append(gc.data_path(rec))
    context.scene.frame_set(hi)
    return paths


def geometryReplaceCache(*args):
    """Cache > Geometry Cache > Replace Cache: the selected meshes' caches made again."""
    _proc("geometryReplaceCache", args)
    targets = _geo("geometryReplaceCache")
    for ob, _shape, owner, _sel in targets:
        _remove(ob, owner)
    return _create("geometryReplaceCache", targets)


def geometryMergeCache(*args):
    """Cache > Geometry Cache > Merge Caches: selects the new cacheBlend."""
    _proc("geometryMergeCache", args)
    from . import cmds_nodes
    blends = [_merge(ob, shape, owner) for ob, shape, owner, _sel in _geo("geometryMergeCache")]
    cmds_nodes.select_nodes(blends)
    return blends


def deleteGeometryCache(*args):
    """Cache > Geometry Cache > Delete Cache: the selected meshes' cache nodes go (the files stay)."""
    _proc("deleteGeometryCache", args)
    for ob, _shape, owner, _sel in _geo("deleteGeometryCache"):
        _remove(ob, owner)
    bpy.context.scene.frame_set(bpy.context.scene.frame_current)


def geometryAppendCache(*args):
    """Cache > Geometry Cache > Append to Cache: from the current time to the time slider's end."""
    _proc("geometryAppendCache", args)
    for ob, shape, owner, _sel in _geo("geometryAppendCache"):
        _append(ob, shape, owner)


def geometryReplaceCacheFrames(*args):
    """Cache > Geometry Cache > Replace Cache Frame: the current frame written again."""
    _proc("geometryReplaceCacheFrames", args)
    for ob, shape, owner, _sel in _geo("geometryReplaceCacheFrames"):
        _replace_frame(ob, shape, owner)


def geometryDeleteCacheFrames(*args):
    """Cache > Geometry Cache > Delete Cache Frames: the current frame."""
    _proc("geometryDeleteCacheFrames", args)
    for ob, _shape, owner, _sel in _geo("geometryDeleteCacheFrames"):
        _delete_frame(ob, owner)


def deleteHistoryAheadOfGeomCache(*args):
    """Cache > Geometry Cache > Delete History Ahead of Cache: with Maya 2027.3's default options the history stays
    (parity 2724)."""
    _proc("deleteHistoryAheadOfGeomCache", args)
    for ob, _shape, owner, _sel in _geo("deleteHistoryAheadOfGeomCache"):
        if not _caches(ob, owner):
            _warn(f"{ob.name} has no geometry cache")


def EnableAllGeometryCache(*args, **kwargs):
    _runtime("EnableAllGeometryCache", args, kwargs)
    _enable([(ob, "") for ob in _geometry_targets("EnableAllGeometryCache")], False, True)


def DisableAllGeometryCache(*args, **kwargs):
    _runtime("DisableAllGeometryCache", args, kwargs)
    _enable([(ob, "") for ob in _geometry_targets("DisableAllGeometryCache")], False, False)


# --- nCache ----------------------------------------------------------------------------------------------------------

def nClothCache(*args):
    """nCache > Create New Cache > nObject (default options): selects the nCloth node."""
    _proc("nClothCache", args)
    return _create("nClothCache", _ncl("nClothCache"))


def nClothReplaceCache(*args):
    _proc("nClothReplaceCache", args)
    targets = _ncl("nClothReplaceCache")
    for ob, _shape, owner, _sel in targets:
        _remove(ob, owner)
    return _create("nClothReplaceCache", targets)


def nClothMergeCache(*args):
    _proc("nClothMergeCache", args)
    from . import cmds_nodes
    blends = [_merge(ob, shape, owner) for ob, shape, owner, _sel in _ncl("nClothMergeCache")]
    cmds_nodes.select_nodes(blends)
    return blends


def cacheAppend(*args):
    _proc("cacheAppend", args)
    for ob, shape, owner, _sel in _ncl("cacheAppend"):
        _append(ob, shape, owner)


def replaceCacheFrames(*args):
    _proc("replaceCacheFrames", args)
    for ob, shape, owner, _sel in _ncl("replaceCacheFrames"):
        _replace_frame(ob, shape, owner)


def fluidDeleteCacheFrames(*args):
    _proc("fluidDeleteCacheFrames", args)
    for ob, _shape, owner, _sel in _ncl("fluidDeleteCacheFrames"):
        _delete_frame(ob, owner)


def fluidDeleteCache(*args):
    """nCache > Delete Cache of the selected nObjects (the files stay)."""
    _proc("fluidDeleteCache", args)
    for ob, _shape, owner, _sel in _ncl("fluidDeleteCache"):
        _remove(ob, owner)
    bpy.context.scene.frame_set(bpy.context.scene.frame_current)


def EnableAllCaches(*args, **kwargs):
    _runtime("EnableAllCaches", args, kwargs)
    _enable([(ob, owner) for ob, _s, owner, _sel in _ncl("EnableAllCaches")], False, True)


def DisableAllCaches(*args, **kwargs):
    _runtime("DisableAllCaches", args, kwargs)
    _enable([(ob, owner) for ob, _s, owner, _sel in _ncl("DisableAllCaches")], False, False)


def MoveCacheToInput(*args, **kwargs):
    """nCache > Transfer Cache To Input Mesh: the nCloth's cache now feeds its input mesh through a historySwitch
    (``cacheSwitchN``)."""
    _runtime("MoveCacheToInput", args, kwargs)
    gc = _gc()
    for ob, _shape, owner, _sel in _ncl("MoveCacheToInput"):
        if not _caches(ob, owner):
            raise RuntimeError("Transfer Cache To Input Mesh: the selection has no cache")
        if not [n for n, r in gc.ordered(ob, "historySwitch") if r.get(OWNER, "") == owner]:
            gc.add_node(ob, gc.next_name("cacheSwitch", _taken()), "historySwitch", **{OWNER: owner})


def _fluids():
    return [o for o in _shim._selection() if o.get("allset_shape_type") == "fluidShape"]


def _fluid_cache(cmd):
    if not _fluids():
        raise RuntimeError(f"{cmd}: Select the fluids to cache")
    _warn(f"{cmd}: the kit's fluid containers hold no simulation; nothing to cache")


def CreateFluidCache(*args, **kwargs):
    _runtime("CreateFluidCache", args, kwargs)
    _fluid_cache("CreateFluidCache")


def fluidMergeCache(*args):
    _proc("fluidMergeCache", args)
    _fluid_cache("fluidMergeCache")


def fluidReplaceCache(*args):
    _proc("fluidReplaceCache", args)
    _fluid_cache("fluidReplaceCache")


# --- particle disk / memory caching ----------------------------------------------------------------------------------

def _dyn_globals(create=False):
    from . import cmds_r11b_ops as r11b
    names = [n for n, d in r11b._nodes().items() if d.get("type") == "dynGlobals"]
    if names or not create:
        return names[0] if names else None
    name = r11b._new_data_node("dynGlobals", "dynGlobals1")
    r11b._nodes()[name]["useParticleDiskCache"] = 1
    return name


def CreateParticleDiskCache(*args, **kwargs):
    """nCache > Create Particle Disk Cache: ``dynGlobals1`` with Use Particle Disk Cache on (Blender writes a
    particle cache to disk when baked next to a saved scene: Physics > Cache > Disk Cache)."""
    _runtime("CreateParticleDiskCache", args, kwargs)
    from . import cmds_r11b_ops as r11b
    name = _dyn_globals(create=True)
    r11b._nodes()[name]["useParticleDiskCache"] = 1
    for o in bpy.context.scene.objects:
        for psys in getattr(o, "particle_systems", ()):
            psys.point_cache.use_disk_cache = bool(bpy.data.filepath)
    return name


def dynGlobals(*args, **kwargs):
    """``dynGlobals -q -active``: the scene's dynGlobals node (made when missing, like Maya)."""
    f = _Flags("dynGlobals", kwargs)
    query = f.get("query", "q", False)
    active = f.get("active", "a", False)
    f.done()
    if not (query and active):
        raise RuntimeError("dynGlobals: the kit answers -query -active")
    return _dyn_globals(create=True)


def _particles(cmd):
    out = [o for o in _shim._selection() if o.get("allset_shape_type") in ("particle", "nParticle")
           or o.type == 'POINTCLOUD']
    if not out:
        raise RuntimeError(f"{cmd}: Select the particle objects")
    return out


def _set_store(ob, key, value):
    v = ob.get(ATTRS)
    d = v.to_dict() if hasattr(v, "to_dict") else {}
    d[key] = value
    ob[ATTRS] = d


def EnableMemoryCaching(*args, **kwargs):
    _runtime("EnableMemoryCaching", args, kwargs)
    for ob in _particles("EnableMemoryCaching"):
        _set_store(ob, "cacheData", True)


def DisableMemoryCaching(*args, **kwargs):
    _runtime("DisableMemoryCaching", args, kwargs)
    for ob in _particles("DisableMemoryCaching"):
        _set_store(ob, "cacheData", False)


def DeleteMemoryCaching(*args, **kwargs):
    """Memory Caching > Delete: the cached frames go; Memory Caching stays as it was (Maya)."""
    _runtime("DeleteMemoryCaching", args, kwargs)
    for ob in _particles("DeleteMemoryCaching"):
        for psys in getattr(ob, "particle_systems", ()):
            psys.point_cache.frame_end = psys.point_cache.frame_end      # tags the cache for a reset


# --- node queries --------------------------------------------------------------------------------------------------

def _node(name):
    return _gc().find(str(name).split(".")[0])


def ls(*args, **kwargs):
    """``ls``; also ``-type cacheFile / historySwitch / cacheBlend / dynGlobals`` (no names given)."""
    typ = kwargs.get("type", kwargs.get("typ"))
    if isinstance(typ, str) and not list(_flatten(args)) and set(kwargs) <= {"type", "typ"}:
        if typ in _gc().TYPES:
            return sorted(n for n, _t, _ob in _gc().scene_nodes(typ))
        if typ == "dynGlobals":
            d = _dyn_globals()
            return [d] if d else []
    return _BASE["ls"](*args, **kwargs)


def _curve_type(name):
    """animCurveTA / animCurveTU of a keyed kit deformer attribute's curve ``name`` (``bend1_curvature``), else
    None."""
    if "_" not in name or bpy.data.objects.get(name) is not None:
        return None
    for ob in bpy.data.objects:
        if getattr(ob, "modifiers", None):
            for n, t in _deformer_curves(ob):
                if n == name:
                    return t
    return None


def nodeType(*args, **kwargs):
    """``nodeType``; also cache nodes and keyed deformer attributes' curves."""
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs:
        name = str(names[0]).split(".")[0]
        _ob, rec = _node(name)
        if rec is not None:
            return rec.get("type")
        t = _curve_type(name)
        if t is not None:
            return t
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    if not kwargs and (_node(name)[1] is not None or _curve_type(str(name).split(".")[0])):
        return True
    return _BASE["objExists"](name, **kwargs)


def _cache_value(rec, attr):
    if attr not in _gc().CACHE_ATTRS:
        raise RuntimeError(f"getAttr: No attribute '{attr}' the kit keeps on a {rec.get('type')} node")
    v = rec.get(attr)
    if attr == "enable":
        return bool(True if v is None else v)
    if attr in ("cachePath", "cacheName"):
        return str(v or "")
    return float(v or 0.0)


def getAttr(*args, **kwargs):
    """``getAttr``; also a cache node's attributes and a particle shape's ``cacheData``."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and "." in names[0] and not kwargs:
        node, _dot, attr = names[0].partition(".")
        _ob, rec = _node(node)
        if rec is not None and rec.get("type") == "cacheFile":
            return _cache_value(rec, attr)
        if attr == "cacheData":
            try:
                ob = _shim._object(node)
            except (ValueError, RuntimeError):
                ob = None
            if ob is not None and (ob.get("allset_shape_type") in ("particle", "nParticle")
                                   or ob.type == 'POINTCLOUD'):
                return bool((ob.get(ATTRS) or {}).get("cacheData", False))
    return _BASE["getAttr"](*args, **kwargs)


def setAttr(*args, **kwargs):
    """``setAttr``; also ``<cacheFile>.enable`` and a particle shape's ``cacheData``."""
    vals = list(_flatten(args))
    if len(vals) == 2 and isinstance(vals[0], str) and "." in vals[0] and not kwargs:
        node, _dot, attr = vals[0].partition(".")
        ob, rec = _node(node)
        if rec is not None and attr == "enable":
            _gc().set_attr(ob, node, "enable", bool(vals[1]))
            bpy.context.scene.frame_set(bpy.context.scene.frame_current)
            return None
        if attr == "cacheData":
            try:
                pt = _shim._object(node)
            except (ValueError, RuntimeError):
                pt = None
            if pt is not None and pt.get("allset_shape_type") in ("particle", "nParticle"):
                _set_store(pt, "cacheData", bool(vals[1]))
                return None
    return _BASE["setAttr"](*args, **kwargs)


def history_extra(ob, entries):
    """The keyed deformer attributes' curves after the deformed shape's history (Maya: ``bend1_curvature``), then the
    cache nodes in Maya's order (operators/geometry_cache.history)."""
    names = {e[0] for e in entries}
    out = list(entries)
    for n, t in _deformer_curves(ob):
        if n not in names:
            names.add(n)
            out.append((n, t, ob, "A:" + n, None, None))
    return _gc().history(ob, out)


def listHistory(*args, **kwargs):
    """``listHistory``; a cached shape's cache nodes and the keyed deformer attributes' curves, in Maya's order."""
    out = _BASE["listHistory"](*args, **kwargs)
    if kwargs.get("future", kwargs.get("f", False)):
        return out
    try:
        obs = _shim._objects(args)
    except (ValueError, RuntimeError):
        return out
    out = list(out or [])
    pdo = kwargs.get("pruneDagObjects", kwargs.get("pdo", False))
    for ob in obs:
        if not hasattr(ob, "modifiers"):
            continue
        shape = _shim.shape_of(ob)
        head = [n for n in out[:1] if n == shape]
        extra = history_extra(ob, [(n, "", ob, "", None, None) for n in out[len(head):]])
        out = head + [e[0] for e in extra]
        if not pdo:
            out = _with_handles(out)
    return out or None


def _with_handles(names):
    """Maya's listHistory goes on from a nonLinear node to its handle (``bend1Handle`` / ``bend1HandleShape``)."""
    from . import cmds_deform_ops2 as d2
    from ..operators import deformers
    out = list(names)
    for n in names:
        hit = d2.node_of(n)
        if hit is None or hit[0] != "nonLinear":
            continue
        for _ob, md in hit[1]:
            handle = deformers.handle_of(md) if md is not None else None
            if handle is None:
                continue
            at = out.index(n) + 1
            add = [x for x in (handle.name, _shim.shape_of(handle)) if x and x not in out]
            out[at:at] = add
    return out


def delete(*args, **kwargs):
    """``delete``; also cache nodes (a cacheFile's Mesh Cache modifier goes with it)."""
    names = [str(n) for n in _flatten(args)]
    mine = [n for n in names if _node(n)[1] is not None]
    if mine and not kwargs:
        for n in mine:
            ob, _rec = _node(n)
            _gc().remove_node(ob, n.rsplit("|", 1)[-1])
        rest = [n for n in names if n not in mine]
        return _BASE["delete"](rest) if rest else None
    return _BASE["delete"](*args, **kwargs)


def select(*args, **kwargs):
    """``select``; also cache nodes (non-DAG nodes, kept beside the object selection)."""
    names = [str(n) for n in _flatten(args)]
    if names and set(kwargs) <= {"replace", "r"} and all(_node(n)[1] is not None for n in names):
        from . import cmds_nodes
        cmds_nodes.select_nodes(names)
        return None
    return _BASE["select"](*args, **kwargs)
