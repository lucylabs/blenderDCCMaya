# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Maya 2027's skin-layer command ``ngst2Layers`` and its data node.

The kit's layer stack (``operators/skin_layers.py``, Skin > Initialize Skin Layers / the Skin Tools window) read and
edited like Maya's: layer id = the kit layer's ``uid`` (base = 1), ``index`` = Maya's (bottom first; the kit lists top
first). ``-addLayer`` adds an empty layer above the current one and, like Maya's command, leaves the current layer as
it was (the Skin Tools window's Create Layer button makes the new one current, as Maya's window does).

Maya keeps the stack in a ``ngst2SkinLayerData`` node named ``ngSkinToolsData_<skinCluster>``: here a computed node
that exists while the skin's stack is initialized, seen by ``ls`` (by name, ``-type``), ``nodeType`` / ``objectType``
and ``objExists`` (not by ``listHistory``: Maya's history of the mesh leaves it out too). Registered into cmds_shim by
``_extend_shim``.
"""

import json

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

NODE_TYPE = "ngst2SkinLayerData"
NODE_PREFIX = "ngSkinToolsData_"


def _layers():
    from ..operators import skin_layers
    return skin_layers


def _skin(name):
    from .cmds_deform_ops import _skin as skin_of
    return skin_of(str(name))


def data_nodes():
    """[(node name, mesh)] for every skin with an initialized layer stack."""
    sl = _layers()
    out = []
    for ob in bpy.data.objects:
        if ob.type == 'MESH' and sl.is_initialized(ob):
            md = sl.skin.armature_modifier(ob)
            if md is not None:
                out.append((NODE_PREFIX + md.name, ob))
    return out


def data_node(name):
    name = str(name).rsplit("|", 1)[-1]
    return next((ob for n, ob in data_nodes() if n == name), None)


def _layer_dict(st, i, lay):
    return {"id": lay.uid, "name": lay.name, "enabled": bool(lay.enabled), "opacity": float(lay.opacity),
            "index": len(st.layers) - 1 - i}


def _layer(ob, lid):
    lay = _layers().layer_by_uid(ob, int(lid))
    if lay is None:
        raise RuntimeError(f"ngst2Layers: no layer with id {lid}")
    return lay


def ngst2Layers(*args, **kwargs):
    """Skin layers of a skinCluster (or its mesh / data node): -q -listLayers (JSON, bottom first), -q
    -currentLayer, -q -vertexInfluenceWeights -layerId -vertexId; -addLayer [-name]; -e -layerId with -name /
    -opacity / -enabled; -e -currentLayer id; -removeLayer -layerId."""
    f = _Flags("ngst2Layers", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    list_layers = f.get("listLayers", "ll", False)
    add = f.get("addLayer", "add", False)
    remove = f.get("removeLayer", "rm", False)
    name = f.get("name", "n")
    lid = f.get("layerId", "id")
    vid = f.get("vertexId", "vid")
    viw = f.get("vertexInfluenceWeights", "iw", False)
    cur = f.get("currentLayer", "cl")
    opacity = f.get("opacity", "o")
    enabled = f.get("enabled", "en")
    f.done()
    sl = _layers()
    names = [str(n) for n in _flatten(args)] or [o.name for o in _shim._selection()]
    if not names:
        raise RuntimeError("ngst2Layers: no skinCluster given or selected")
    node = data_node(names[0])
    ob = node if node is not None else _skin(names[0])[0]
    if not sl.is_initialized(ob):
        raise RuntimeError(f"ngst2Layers: skin layers are not initialized on {names[0]}")
    st = sl.state(ob)
    if query:
        if list_layers:
            return json.dumps([_layer_dict(st, i, lay) for i, lay in reversed(list(enumerate(st.layers)))])
        if cur:
            lay = sl.active_layer(ob)
            return lay.uid if lay is not None else None
        if viw:
            return [float(x) for x in sl.layer_matrix(ob, _layer(ob, lid), sl.influence_names(ob))[int(vid)]]
        lay = _layer(ob, lid) if lid is not None else None
        if lay is not None:
            if name:
                return lay.name
            if opacity:
                return float(lay.opacity)
            if enabled:
                return bool(lay.enabled)
        raise TypeError("ngst2Layers -q: no query flag")
    if add:
        keep = sl.active_layer(ob)
        keep = keep.uid if keep is not None else None      # (collection items move when the list grows)
        at = sl.add_layer(ob, name=str(name) if name else "Layer")
        uid = st.layers[at].uid
        if keep is not None:          # Maya's command leaves the current layer
            st.active_index = next(i for i, lay in enumerate(st.layers) if lay.uid == keep)
        sl.recomposite(ob)
        return uid
    if remove:
        lay = _layer(ob, lid)
        index = next(i for i, x in enumerate(st.layers) if x.uid == lay.uid)
        if not sl.remove_layer(ob, index):
            raise RuntimeError("ngst2Layers: the last layer can't be removed (use Delete Skin Layers)")
        sl.refresh_after_edit(ob)
        return None
    if edit or lid is not None or cur is not None:
        if cur is not None and not isinstance(cur, bool):
            uid = int(cur)
            _layer(ob, uid)
            st.active_index = next(i for i, x in enumerate(st.layers) if x.uid == uid)
            return None
        lay = _layer(ob, lid)
        if name:
            lay.name = sl.unique_name(st, str(name)) if str(name) != lay.name else lay.name
        if opacity is not None:
            lay.opacity = float(opacity)
        if enabled is not None:
            lay.enabled = bool(enabled)
        sl.recomposite(ob)
        return None
    raise TypeError("ngst2Layers: no flag")


# --- the data node in ls / nodeType / objExists -------------------------------------------------------------------

def _types(kwargs):
    typ = kwargs.get("type", kwargs.get("typ"))
    return [typ] if isinstance(typ, str) else list(typ or [])


def _wrap_ls(old):
    def ls(*args, **kwargs):
        types = _types(kwargs)
        names = [str(n) for n in _flatten(args)]
        if NODE_TYPE in types:
            out = []
            if not kwargs.get("selection", kwargs.get("sl")):
                out = [n for n, _ob in data_nodes() if not names or n in names]
            others = [t for t in types if t != NODE_TYPE]
            if others:
                kw = {k: v for k, v in kwargs.items() if k not in ("type", "typ")}
                kw["type"] = others
                out += [n for n in (old(*args, **kw) or []) if n not in out]
            return out
        nodes = [n for n in names if "." not in n and data_node(n) is not None]
        if nodes and not types:
            rest = [n for n in names if n not in nodes]
            return nodes + ((old(*rest, **kwargs) or []) if rest else [])
        return old(*args, **kwargs)
    return ls


def _wrap_type(old):
    def fn(*args, **kwargs):
        names = [str(n) for n in _flatten(args)]
        if len(names) == 1 and "." not in names[0] and data_node(names[0]) is not None:
            isa = kwargs.get("isAType", kwargs.get("isa"))
            if isa is not None:
                return isa in (NODE_TYPE, "dependNode")
            i = kwargs.get("isType", kwargs.get("i"))
            if i is not None:
                return i == NODE_TYPE
            return NODE_TYPE
        return old(*args, **kwargs)
    return fn


def _wrap_exists(old):
    def objExists(name, **kwargs):
        if "." not in str(name) and data_node(name) is not None:
            return True
        return old(name, **kwargs)
    return objExists


def _extend_shim():
    for name, wrap in (("ls", _wrap_ls), ("nodeType", _wrap_type), ("objectType", _wrap_type),
                       ("objExists", _wrap_exists)):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = ["ngst2Layers"]
