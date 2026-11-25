# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya point caches (Cache > Geometry Cache, nCache > nObject) on Blender's Mesh Cache modifier.

Maya caches a shape's points per frame into a description file (``<shape>.xml``) and a data file, and plays them
back through a ``cacheFile`` node (``<shape>CacheN``; ``enable``, ``cachePath``, ``cacheName``, ``startFrame`` /
``sourceStart`` / ``sourceEnd`` / ``originalStart`` / ``originalEnd``): a Geometry Cache sits behind a
``historySwitch`` (``cacheSwitchN``) at the top of the shape's history, an nCloth cache drives the nCloth node. Merge
Caches adds a ``cacheBlend`` (``cacheBlendN``) over the caches.

The kit writes the points of the evaluated mesh (object space, the kit's own cache modifiers left out) as a PC2 file
(``<cacheName>.pc2``, the point-cache format Blender's Mesh Cache modifier reads; Maya's own ``.mc`` data is
Autodesk's) beside a Maya-like ``<cacheName>.xml``, and plays it with a Mesh Cache modifier named like the
cacheFile node at the end of the mesh's modifiers (off when ``enable`` is off). The nodes are records on the cached
mesh object (``PROP``): ``{node name: {"type": Maya type, "order": n, attributes...}}``. A frame deleted from a
cache (Delete Cache Frames) has no data: like Maya the shape keeps the points it showed last (the last frame
written).
"""

import array
import os
import struct

import bpy

PROP = "allset_cache_nodes"          # cached mesh object: {node name: {"type", "order", Maya attributes}}
TYPES = ("cacheFile", "cacheBlend", "historySwitch")
PC2_MAGIC = b"POINTCACHE2\0"
CACHE_ATTRS = ("enable", "cachePath", "cacheName", "startFrame", "sourceStart", "sourceEnd", "originalStart",
               "originalEnd")


# --- records -------------------------------------------------------------------------------------------------------

def records(ob):
    v = ob.get(PROP) if ob is not None else None
    return v.to_dict() if hasattr(v, "to_dict") else dict(v or {})


def _save(ob, recs):
    if recs:
        ob[PROP] = recs
    elif PROP in ob:
        del ob[PROP]


def ordered(ob, kind=None):
    """[(name, record)] of ``ob``'s cache nodes in creation order (``kind``: only that Maya type)."""
    recs = records(ob)
    out = sorted(recs.items(), key=lambda kv: kv[1].get("order", 0))
    return [(n, r) for n, r in out if kind is None or r.get("type") == kind]


def scene_nodes(kind=None):
    """[(name, type, object)] of every cache node in the scene, in creation order."""
    out = []
    for ob in bpy.data.objects:
        for n, r in ordered(ob, kind):
            out.append((r.get("order", 0), n, r.get("type"), ob))
    return [(n, t, ob) for _o, n, t, ob in sorted(out, key=lambda e: e[0])]


def find(name):
    """(object, record) of cache node ``name``, else (None, None)."""
    short = str(name).rsplit("|", 1)[-1]
    for ob in bpy.data.objects:
        rec = records(ob).get(short)
        if rec is not None:
            return ob, rec
    return None, None


def _next_order():
    return 1 + max((r.get("order", 0) for ob in bpy.data.objects for r in records(ob).values()), default=0)


def taken():
    return {n for ob in bpy.data.objects for n in records(ob)}


def next_name(base, other=()):
    """``<base>N``: Maya's first free number (base ``boxShapeCache`` -> boxShapeCache1); ``other``: more names
    taken."""
    used = taken() | {o.name for o in bpy.data.objects} | set(other)
    n = 1
    while f"{base}{n}" in used:
        n += 1
    return f"{base}{n}"


def add_node(ob, name, kind, **attrs):
    recs = records(ob)
    recs[name] = dict(attrs, type=kind, order=_next_order())
    _save(ob, recs)
    return name


def remove_node(ob, name):
    recs = records(ob)
    recs.pop(name, None)
    _save(ob, recs)
    md = ob.modifiers.get(name) if hasattr(ob, "modifiers") else None
    if md is not None and md.type == 'MESH_CACHE':
        ob.modifiers.remove(md)


def set_attr(ob, name, attr, value):
    recs = records(ob)
    if name not in recs:
        return
    recs[name][attr] = value
    _save(ob, recs)
    if attr == "enable":
        md = ob.modifiers.get(name)
        if md is not None:
            md.show_viewport = md.show_render = bool(value)


# --- files ---------------------------------------------------------------------------------------------------------

def data_path(rec):
    return os.path.join(rec.get("cachePath", ""), rec.get("cacheName", "") + ".pc2")


def write_pc2(path, start, samples):
    """``samples``: one flat [x, y, z, ...] list per frame from ``start``."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    npts = len(samples[0]) // 3 if samples else 0
    with open(path, "wb") as fh:
        fh.write(struct.pack("<12siiffi", PC2_MAGIC, 1, npts, float(start), 1.0, len(samples)))
        for s in samples:
            fh.write(array.array("f", s).tobytes())


def read_pc2(path):
    """(start frame, [flat point lists]) of a PC2 file."""
    with open(path, "rb") as fh:
        head = fh.read(32)
        magic, _ver, npts, start, _rate, count = struct.unpack("<12siiffi", head)
        if magic != PC2_MAGIC:
            raise RuntimeError(f"not a point cache file: {path}")
        out = []
        for _i in range(count):
            a = array.array("f")
            a.frombytes(fh.read(npts * 12))
            out.append(list(a))
    return start, out


def write_xml(rec, channel, fps):
    """The cache's description file (Maya's layout: one file, one positions channel; times in Maya ticks)."""
    tick = int(round(6000 / fps)) if fps else 250
    s, e = int(rec["sourceStart"]), int(rec["sourceEnd"])
    path = os.path.join(rec["cachePath"], rec["cacheName"] + ".xml")
    os.makedirs(rec["cachePath"], exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0"?>\n<Autodesk_Cache_File>\n'
                 '  <cacheType Type="OneFile" Format="pc2"/>\n'
                 f'  <time Range="{s * tick}-{e * tick}"/>\n'
                 f'  <cacheTimePerFrame TimePerFrame="{tick}"/>\n'
                 '  <cacheVersion Version="2.0"/>\n'
                 '  <Channels>\n'
                 f'    <channel0 ChannelName="{channel}_positions" ChannelType="FloatVectorArray" '
                 f'ChannelInterpretation="positions" SamplingType="Regular" SamplingRate="{tick}" '
                 f'StartTime="{s * tick}" EndTime="{e * tick}"/>\n'
                 '  </Channels>\n</Autodesk_Cache_File>\n')
    return path


# --- sampling / playback -------------------------------------------------------------------------------------------

def _own_modifiers(ob):
    names = set(records(ob))
    return [md for md in ob.modifiers if md.type == 'MESH_CACHE' and md.name in names]


def sample(context, ob, frames):
    """The evaluated points of ``ob`` (object space, flat) at each frame, played in order (simulations step on);
    the kit's cache modifiers are left out."""
    mods = [(md, md.show_viewport) for md in _own_modifiers(ob)]
    for md, _on in mods:
        md.show_viewport = False
    scene = context.scene
    out = []
    try:
        for f in frames:
            scene.frame_set(int(f))
            dg = context.evaluated_depsgraph_get()
            me = ob.evaluated_get(dg).to_mesh()
            co = [0.0] * (len(me.vertices) * 3)
            me.vertices.foreach_get("co", co)
            ob.evaluated_get(dg).to_mesh_clear()
            out.append(co)
    finally:
        for md, on in mods:
            md.show_viewport = on
    return out


def attach(ob, name, rec):
    """The Mesh Cache modifier ``name`` playing ``rec``'s file, last in the stack."""
    md = ob.modifiers.get(name)
    if md is None or md.type != 'MESH_CACHE':
        md = ob.modifiers.new(name, 'MESH_CACHE')
    md.cache_format = 'PC2'
    md.filepath = data_path(rec)
    md.time_mode = 'FRAME'
    md.play_mode = 'SCENE'
    md.interpolation = 'NONE'
    md.deform_mode = 'OVERWRITE'
    md.frame_scale = 1.0
    md.frame_start = float(rec["sourceStart"])
    md.show_viewport = md.show_render = bool(rec.get("enable", True))
    at = list(ob.modifiers).index(md)
    if at != len(ob.modifiers) - 1:
        ob.modifiers.move(at, len(ob.modifiers) - 1)
    return md


def write(context, ob, rec, frames, channel, keep=None):
    """Write ``rec``'s cache: ``frames`` sampled now, the other frames of ``keep`` ({frame: points}) kept."""
    data = dict(keep or {})
    for f, pts in zip(frames, sample(context, ob, frames)):
        data[int(f)] = pts
    lo, hi = min(data), max(data)
    last = data[int(frames[-1])] if frames else data[hi]
    samples = [data.get(f, last) for f in range(lo, hi + 1)]
    rec["sourceStart"] = rec["originalStart"] = rec["startFrame"] = float(lo)
    rec["sourceEnd"] = rec["originalEnd"] = float(hi)
    rec["last"] = int(frames[-1]) if frames else hi
    write_pc2(data_path(rec), lo, samples)
    fps = context.scene.render.fps / (context.scene.render.fps_base or 1.0)
    write_xml(rec, channel, fps)


def frames_of(rec):
    """{frame: points} of a cache (deleted frames left out)."""
    try:
        start, samples = read_pc2(data_path(rec))
    except OSError:
        return {}
    gone = set(rec.get("deleted", ()))
    return {int(start) + i: s for i, s in enumerate(samples) if int(start) + i not in gone}


def rewrite(context, ob, name, rec, data):
    """Write ``data`` ({frame: points}) back to ``rec``'s file; a missing frame keeps the last frame written."""
    if not data:
        return
    lo, hi = min(data), max(data)
    lo = min(lo, int(rec.get("sourceStart", lo)))
    hi = max(hi, int(rec.get("sourceEnd", hi)))
    hold = data.get(int(rec.get("last", hi))) or data[max(data)]
    write_pc2(data_path(rec), lo, [data.get(f, hold) for f in range(lo, hi + 1)])
    recs = records(ob)
    recs[name] = rec
    _save(ob, recs)


# --- history -------------------------------------------------------------------------------------------------------

def history(ob, entries):
    """Maya ``listHistory`` order of ``entries`` (rmb_nodes tuples) of a cached mesh: the cache modifiers go; the
    historySwitch comes first (after an nCloth's ``time1``), then the shape's history, the cacheBlend, the cache files
    with ``time1`` after the first one."""
    recs = ordered(ob)
    if not recs:
        return entries
    names = {n for n, _r in recs}
    out = [e for e in entries if e[0] not in names]
    have = {e[0] for e in out}
    switch = [n for n, r in recs if r.get("type") == "historySwitch"]
    if switch:
        at = 1 if out and out[0][0] == "time1" else 0
        out.insert(at, (switch[0], "historySwitch", ob, "A:" + switch[0], None, None))
    for n, r in recs:
        if r.get("type") == "cacheBlend":
            out.append((n, "cacheBlend", ob, "A:" + n, None, None))
    for n, r in recs:
        if r.get("type") == "cacheFile":
            out.append((n, "cacheFile", ob, "A:" + n, None, None))
            if "time1" not in have:
                have.add("time1")
                out.append(("time1", "time", ob, "A:time1", None, None))
    return out
