# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity coverage batch 14 (parity scenarios 2200-2337; values from Maya 2027.3):

- File > Create Reference and the Reference Editor on the kit's references (operators/references.py: a namespace
  collection of library overrides): ``file -reference -namespace`` (reference node propRN, then propRN1 and
  namespace prop1 for the same file again), ``-loadReference rn [file]`` (load, or Replace Reference with a file),
  ``-unloadReference``, ``-removeReference``, ``-importReference``, ``-cleanReference``, ``-query -reference``;
  ``referenceQuery`` (-referenceNode, -isLoaded, -namespace, -filename, -isNodeReferenced, -nodes, -editNodes /
  -editAttrs of the setAttr edits); ``ls -type reference``; the reference node's ``locked`` (Lock / Unlock
  Reference: setAttr on its nodes then fails). An unloaded reference's objects are left out of ``ls``.
- File > Export All / Export Selection (``file -exportAll / -exportSelected``: a .blend holding those objects) and
  File > Import (``file -import [-namespace ns]``: the file's objects appended, nothing selected after).
- Create > Asset > Create Asset (the new asset is selected) / Create Asset with Transform (``container -type
  dagContainer``: ``<first node>_AST``, an Empty the nodes are parented to), Modify > Asset > Publish / Unpublish
  Attributes (``-publishAndBind``, ``-unbindAndUnpublish``, ``-q -bindAttr / -publishName``), ``-q -findContainer``,
  Set Current Asset (``-current``, ClearCurrentContainer), Edit > Delete (All) by Type > Assets.
- Hypershade > Create > Switch Utilities (single / double / triple / quad shading switch), Glow > Optical FX,
  Rendering > Render Pass / Render Target, Time Function, Color Profile: data nodes (``shadingNode``, selected like
  Maya's); ``ls -lights / -cameras`` (Select / Delete All by Type in the Hypershade).
- Display > Polygons > Non-planar Faces (``polyOptions -displayWarp``), Component IDs > UVs (``-displayItemNumbers``
  bits), Display > NURBS > Custom / Custom Smoothness (``displaySmoothness`` -divisionsU / -divisionsV / -pointsWire
  / -pointsShaded kept per NURBS object), Normals / Patch Centers (``toggle -normal / -surfaceFace``), Display >
  Animation > Highlight Affected (``displayPref -displayAffected``), Object Display > Geometry / No Geometry, the
  shape's ``ignoreHwShader`` (Ignore / Use Hardware Shader).
- Playback > Enable Stepped Preview (``playbackOptions -blockingAnim``), Graph Editor / Dope Sheet > Remove Key >
  Unsnapped (``cutKey -animation keys``: the selected keys), Channel Box > Break Connections (``delete`` of an
  animCurve name), ``addAttr -softMinValue / -softMaxValue / -usedAsColor`` (``attributeQuery``), Texturing >
  Select / Delete Texture Reference Object, display layer members' drawing overrides (``getAttr`` of
  overrideColor / overrideDisplayType / overrideVisibility: the layer's), render layer members with their shapes,
  ``animLayer`` defaults (animLayerN, ``-removeAttribute`` of one plug).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import os

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["file", "ls", "getAttr", "setAttr", "select", "container", "shadingNode", "createNode", "nodeType",
            "camera", "polyOptions",
            "displaySmoothness", "toggle", "playbackOptions", "cutKey", "delete", "addAttr", "attributeQuery",
            "animLayer", "editDisplayLayerMembers", "editRenderLayerMembers", "createRenderLayer", "ikSystem",
            "polySelect"]
_RUNTIME = ["DeleteAllContainers", "DeleteSelectedContainers", "ClearCurrentContainer", "CustomNURBSSmoothness",
            "HideObjectGeometry", "ShowObjectGeometry", "PlaybackSteppedPreview", "SelectTextureReferenceObject",
            "DeleteTextureReferenceObject", "ToggleOriginAxis"]
__all__ = _WRAPPED + _RUNTIME + ["referenceQuery", "displayPref", "toggleAxis", "pose"]
MEL_PROCS = ()

_BASE = {}
DISPLAY_PROP = "allset_cov14_display"     # object: {"divisionsU", ..., "normal", "surfaceFace", "ignoreHwShader"}
SCENE_PROP = "allset_cov14_scene"         # scene: {"blockingAnim", "displayAffected", "current_container"}
ATTR_PROP = "allset_cov14_attrs"          # object: {attr: {"softMin", "softMax", "usedAsColor"}}
DAG_CONTAINER = "allset_dag_container"    # Empty: Maya dagContainer, its member names
SHADING_TYPES = ("singleShadingSwitch", "doubleShadingSwitch", "tripleShadingSwitch", "quadShadingSwitch",
                 "opticalFX", "renderPass", "renderTarget", "timeFunction", "colorProfile", "sampler")
POSES_PROP = "allset_cov14_poses"         # scene: {character set: {pose: {plug: value}}}
# displayItemNumbers bits (Maya 2027; vertex / edge / face as in cmds_r11a_ops.py)
_ID_BITS = (1 << 25, 1 << 26, 1 << 27, 1 << 28)
# Display > NURBS > Custom Smoothness with the menu's defaults
_CUSTOM_SMOOTHNESS = {"divisionsU": 0, "divisionsV": 0, "pointsWire": 4, "pointsShaded": 1}
_SMOOTH_FLAGS = (("divisionsU", "du"), ("divisionsV", "dv"), ("pointsWire", "pw"), ("pointsShaded", "ps"))
_EDIT_ATTRS = {"location": "translate", "rotation_euler": "rotate", "scale": "scale"}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _scene_rec():
    scene = bpy.context.scene
    rec = scene.get(SCENE_PROP)
    return rec.to_dict() if hasattr(rec, "to_dict") else dict(rec or {})


def _set_scene(key, value):
    rec = _scene_rec()
    rec[key] = value
    bpy.context.scene[SCENE_PROP] = rec


def _ob_rec(ob, prop):
    rec = ob.get(prop)
    return rec.to_dict() if hasattr(rec, "to_dict") else dict(rec or {})


def _r11b():
    from . import cmds_r11b_ops
    return cmds_r11b_ops


def _kw(kwargs, *names):
    """Pop the first of ``names`` present in ``kwargs`` (long and short flag names)."""
    for n in names:
        if n in kwargs:
            return kwargs.pop(n)
    return None


# --- references ---------------------------------------------------------------------------------------------------

def _refs():
    from ..operators import references
    return references


def _norm(path):
    return os.path.normcase(os.path.abspath(bpy.path.abspath(str(path))))


def _ref_by_path(path):
    from .cmds_file import blend_path
    want = _norm(blend_path(str(path).split("{", 1)[0]))
    return next((r for r in _refs().references() if _norm(_refs().path_of(r)) == want), None)


def _ref_of_object(name):
    ob = bpy.data.objects.get(str(name).rsplit("|", 1)[-1])
    if ob is None:
        return None
    return next((r for r in _refs().references() if ob.name in r.all_objects), None)


def _ref(target):
    """The kit reference of a reference node name, a file path or a referenced node."""
    target = str(target)
    ref = _refs().find(target)
    if ref is None and ("/" in target or "\\" in target or target.endswith((".ma", ".mb", ".blend"))):
        ref = _ref_by_path(target)
    if ref is None:
        ref = _ref_of_object(target)
    if ref is None:
        raise RuntimeError(f"Reference node '{target}' not found")
    return ref


def _unloaded_names():
    """Names of the objects (and their shapes) of unloaded references: Maya has no such nodes."""
    out = set()
    refs = _refs()
    for ref in refs.references():
        if not refs.is_loaded(ref):
            for ob in ref.all_objects:
                out.add(ob.name)
                shape = _shim.shape_of(ob)
                if shape:
                    out.add(shape)
    return out


def _locked_ref_object(name):
    ref = _ref_of_object(str(name).split(".", 1)[0])
    return ref is not None and _refs().is_locked(ref)


def _create_reference(path, ns):
    from ..operators import project
    from .cmds_file import blend_path
    refs = _refs()
    path = blend_path(path)
    if not os.path.isfile(path):
        raise RuntimeError(f"File not found: {path}")
    ns = (str(ns).strip() if ns else os.path.splitext(os.path.basename(path))[0]).replace(":", "_")
    scene = bpy.context.scene
    node = refs.new_node_name(ns, scene)
    order = refs.next_order(scene)
    ns = project.unique_namespace(ns, scene)
    group = project.reference(path, ns, bpy.context, True)
    group[refs.NODE], group[refs.ORDER] = node, order
    _namespace_shapes(group.all_objects, ns)
    _shim._view_layer()
    _shim.select(clear=True)
    return path.replace("\\", "/")


def _namespace_shapes(obs, ns):
    """Maya names a referenced / imported shape ``ns:<shape>`` like its transform (the kit's referenced mesh is the
    library's, named as in the file: the name goes on the object)."""
    for ob in obs:
        shape = _shim.shape_of(ob)
        if not shape or shape.startswith(f"{ns}:"):
            continue
        base = shape.rsplit(".", 1)[0] if shape[-4:-3] == "." and shape[-3:].isdigit() else shape
        if ob.data is not None and ob.data.library is None and ob.data.users == 1:
            ob.data.name = f"{ns}:{base}"
        else:
            ob["allset_shape_name"] = f"{ns}:{base}"


def _namespace_history(obs, ns):
    """An imported shape's creation node is ``ns:polyCube1`` like Maya's (local data only)."""
    from ..operators import prim_history
    for ob in obs:
        owner = prim_history.owner_of(ob)
        node = prim_history.node_dict(owner)
        if node is None or getattr(owner, "library", None) is not None or str(node.get("name", "")).startswith(f"{ns}:"):
            continue
        node["name"] = f"{ns}:{node['name']}"
        owner[prim_history.KEY] = node


def _clean_up(ref):
    """Clean Up Reference: every edited value back to the file's, then the edits dropped."""
    refs = _refs()
    for idb in refs.ids(ref):
        ov = idb.override_library
        if ov is None or ov.reference is None:
            continue
        ov.operations_update()
        for prop in list(ov.properties):
            try:
                refs.set_path(idb, prop.rna_path, ov.reference.path_resolve(prop.rna_path))
            except (ValueError, AttributeError, TypeError, KeyError, IndexError):
                pass
    refs.clean_up(ref)


def _export(path, selected):
    from .cmds_file import blend_path
    path = blend_path(path)
    if selected:
        roots = list(_shim._selection())
        if not roots:
            raise RuntimeError("file -exportSelected: nothing is selected")
        obs = set()
        for ob in roots:
            obs.add(ob)
            obs.update(ob.children_recursive)
    else:
        obs = {o for o in bpy.context.scene.objects if o.name not in _shim.DEFAULT_CAMERAS}
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    bpy.data.libraries.write(path, obs, fake_user=False)
    return path.replace("\\", "/")


def _import(path, ns):
    from .cmds_file import blend_path
    path = blend_path(path)
    if not os.path.isfile(path):
        raise RuntimeError(f"File not found: {path}")
    with bpy.data.libraries.load(path, link=False) as (src, dst):
        dst.objects = list(src.objects)
    scene = bpy.context.scene
    coll = bpy.context.collection or scene.collection
    new = [ob for ob in dst.objects if ob is not None]
    names = {ob: ob.name.rsplit(".", 1)[0] if ob.name[-4:-3] == "." and ob.name[-3:].isdigit() else ob.name
             for ob in new}
    for ob in new:
        if ob.name not in scene.objects:
            coll.objects.link(ob)
    if ns:
        ns = str(ns).replace(":", "_")
        for ob in new:
            ob.name = f"{ns}:{names[ob]}"
        _namespace_shapes(new, ns)
        _namespace_history(new, ns)
    _shim._view_layer()
    _shim.select(clear=True)
    return path.replace("\\", "/")


def file(*args, **kwargs):  # noqa: A001 - Maya's command name
    """``file``; also -reference / -loadReference / -unloadReference / -removeReference / -importReference /
    -cleanReference / -query -reference, -exportAll / -exportSelected and -import (``-namespace``)."""
    kw = dict(kwargs)
    query = kw.get("query") or kw.get("q")
    refs = _refs()
    names = [str(a) for a in _flatten(args)]
    if query and (kw.get("reference") or kw.get("r")):
        out = []
        seen = {}
        for ref in refs.references():
            p = refs.path_of(ref)
            n = seen.get(p, 0)
            seen[p] = n + 1
            out.append(p + (f"{{{n}}}" if n else ""))
        return out
    if query:
        return _BASE["file"](*args, **kwargs)
    ns = _kw(kw, "namespace", "ns")
    if _kw(kw, "reference", "r"):
        for k in ("force", "f", "type", "typ", "options", "op", "prompt", "pmt", "ignoreVersion", "iv",
                  "mergeNamespacesOnClash", "mnc", "returnNewNodes", "rnn"):
            kw.pop(k, None)
        _Flags("file", kw).done()
        if len(names) != 1:
            raise RuntimeError("file -reference needs one file name")
        return _create_reference(names[0], ns)
    for flag, short in (("loadReference", "lr"), ("unloadReference", "ur"), ("cleanReference", "cr")):
        rn = _kw(kw, flag, short)
        if rn is None:
            continue
        for k in ("force", "f", "type", "typ", "options", "op", "prompt", "pmt", "loadReferenceDepth", "lrd"):
            kw.pop(k, None)
        _Flags("file", kw).done()
        ref = _ref(rn)
        if flag == "loadReference":
            if names and _norm(refs.path_of(ref)) != _norm(_file_blend(names[0])):
                ns = ref.name
                ref = refs.replace(ref, _file_blend(names[0]), bpy.context)[0]
                _namespace_shapes(ref.all_objects, ns)
                _shim.select(clear=True)
            else:
                refs.set_loaded(ref, True)
        elif flag == "unloadReference":
            for ob in ref.all_objects:        # Maya: the unloaded nodes leave the selection
                if ob.name in bpy.context.view_layer.objects:
                    ob.select_set(False)
            refs.set_loaded(ref, False)
        else:
            if refs.is_loaded(ref):
                raise RuntimeError(f"Clean Up Reference: unload {refs.node_name(ref)} first")
            _clean_up(ref)
            _namespace_shapes(ref.all_objects, ref.name)
        _shim._view_layer()
        return refs.path_of(ref)
    for flag, short in (("removeReference", "rr"), ("importReference", "ir")):
        if not _kw(kw, flag, short):
            continue
        rn = _kw(kw, "referenceNode", "rfn")
        for k in ("force", "f", "prompt", "pmt"):
            kw.pop(k, None)
        _Flags("file", kw).done()
        ref = _ref(rn if rn else (names[0] if names else ""))
        path = refs.path_of(ref)
        if flag == "removeReference":
            refs.remove(ref, bpy.context.scene)
            _shim.select(clear=True)
        else:
            obs = list(ref.all_objects)
            refs.import_objects(ref, bpy.context.scene)
            _namespace_history(obs, ref.name)
        _shim._view_layer()
        return path
    export_all = _kw(kw, "exportAll", "ea")
    export_sel = _kw(kw, "exportSelected", "es")
    if export_all or export_sel:
        for k in ("force", "f", "type", "typ", "options", "op", "prompt", "pmt", "preserveReferences", "pr"):
            kw.pop(k, None)
        _Flags("file", kw).done()
        if len(names) != 1:
            raise RuntimeError("file -export needs one file name")
        return _export(names[0], bool(export_sel))
    if _kw(kw, "import", "i"):
        for k in ("force", "f", "type", "typ", "options", "op", "prompt", "pmt", "ignoreVersion", "iv",
                  "mergeNamespacesOnClash", "mnc", "preserveReferences", "pr", "returnNewNodes", "rnn"):
            kw.pop(k, None)
        _Flags("file", kw).done()
        if len(names) != 1:
            raise RuntimeError("file -import needs one file name")
        return _import(names[0], ns)
    if ns is not None:
        kwargs = dict(kwargs)
        kwargs.pop("namespace", None)
        kwargs.pop("ns", None)
    return _BASE["file"](*args, **kwargs)


def _file_blend(path):
    from .cmds_file import blend_path
    return blend_path(path)


def referenceQuery(*args, **kwargs):
    """``referenceQuery`` of a reference node, a referenced file or a referenced node: -referenceNode, -isLoaded,
    -namespace, -filename, -isNodeReferenced, -nodes, -editNodes / -editAttrs (setAttr edits of translate / rotate
    / scale)."""
    f = _Flags("referenceQuery", kwargs)
    rfn = f.get("referenceNode", "rfn", False)
    loaded = f.get("isLoaded", "il", False)
    ns = f.get("namespace", "ns", False)
    fname = f.get("filename", "f", False)
    inr = f.get("isNodeReferenced", "inr", False)
    nodes = f.get("nodes", "n", False)
    enodes = f.get("editNodes", "en", False)
    eattrs = f.get("editAttrs", "ea", False)
    f.get("editStrings", "es", False)
    cmd = f.get("editCommand", "ec")
    f.get("shortName", "shn", False)
    f.get("withoutCopyNumber", "wcn", False)
    f.get("successfulEdits", "scs", True)
    f.get("failedEdits", "fld", False)
    f.done()
    names = [str(a) for a in _flatten(args)]
    if len(names) != 1:
        raise RuntimeError("referenceQuery: give one reference node, file or node")
    refs = _refs()
    if inr:
        try:
            return _ref_of_object(names[0]) is not None
        except RuntimeError:
            return False
    ref = _ref(names[0])
    if rfn:
        return refs.node_name(ref)
    if loaded:
        return refs.is_loaded(ref)
    if ns:
        return ":" + ref.name
    if fname:
        return refs.path_of(ref).replace("\\", "/")
    if nodes:
        out = []
        for ob in ref.all_objects:
            out.append(ob.name)
            shape = _shim.shape_of(ob)
            if shape and shape != ob.name:
                out.append(shape)
        return out or None
    if enodes or eattrs:
        if cmd not in (None, "setAttr"):
            return None
        out = []
        for src, kind, path, _value in refs.edits(ref):
            attr = _EDIT_ATTRS.get(path)
            if kind != "Object" or attr is None:
                continue
            out.append(f"|{ref.name}:{src}" if enodes else attr)
        return out or None
    raise RuntimeError("referenceQuery: give a query flag")


# --- ls / getAttr / setAttr / select -------------------------------------------------------------------------------

def ls(*args, **kwargs):
    """``ls``; also -type reference / the batch-14 shading data nodes / dagContainer, -lights, -cameras, and the
    objects of an unloaded reference left out."""
    typ = kwargs.get("type", kwargs.get("typ"))
    plain = not list(_flatten(args))
    if isinstance(typ, str) and plain and set(kwargs) <= {"type", "typ"}:
        if typ == "reference":
            return [_refs().node_name(r) for r in _refs().references()]
        if typ in SHADING_TYPES:
            return sorted(n for n, d in _r11b()._nodes().items() if d.get("type") == typ)
        if typ == "dagContainer":
            return sorted(o.name for o in bpy.context.scene.objects if DAG_CONTAINER in o)
    for flag, short, kind in (("lights", "lt", 'LIGHT'), ("cameras", "ca", 'CAMERA')):
        if (kwargs.get(flag) or kwargs.get(short)) and plain and set(kwargs) <= {flag, short}:
            obs = [o for o in bpy.context.scene.objects if o.type == kind]
            return sorted(s for s in (_shim.shape_of(o) for o in obs) if s)
    res = _BASE["ls"](*args, **kwargs)
    if isinstance(res, list) and _refs().references():
        gone = _unloaded_names()
        if gone:
            res = [n for n in res if str(n).rsplit("|", 1)[-1] not in gone]
    return res


def _layer_override(ob, attr):
    """A display layer member's drawing override (Maya connects the layer to it), else None."""
    from ..ui import display_layers
    coll = display_layers.layer_of(ob, bpy.context.scene)
    if coll is None:
        return None
    if attr == "overrideColor":
        return _BASE["getAttr"](coll.name + ".color")
    if attr == "overrideDisplayType":
        return _BASE["getAttr"](coll.name + ".displayType")
    if attr == "overrideVisibility":
        return bool(_BASE["getAttr"](coll.name + ".visibility"))
    return None


def _split(plug):
    s = str(plug)
    if "." not in s:
        return s, ""
    node, attr = s.split(".", 1)
    return node, attr


def getAttr(*args, **kwargs):
    """``getAttr``; also a reference node's ``locked``, a shape's ``ignoreHwShader`` and a display layer member's
    drawing override."""
    names = [str(a) for a in _flatten(args)]
    if len(names) == 1 and not kwargs:
        node, attr = _split(names[0])
        if attr == "locked":
            ref = next((r for r in _refs().references() if _refs().node_name(r) == node), None)
            if ref is not None:
                return _refs().is_locked(ref)
        if attr in ("ignoreHwShader", "ihs"):
            ob = _shim._object(node) if _shim.objExists(node) else None
            if ob is not None:
                return bool(_ob_rec(ob, DISPLAY_PROP).get("ignoreHwShader", False))
        if attr in ("overrideColor", "overrideDisplayType", "overrideVisibility"):
            ob = bpy.data.objects.get(node)
            if ob is not None:
                v = _layer_override(ob, attr)
                if v is not None:
                    return v
    return _BASE["getAttr"](*args, **kwargs)


def setAttr(*args, **kwargs):
    """``setAttr``; also a reference node's ``locked`` (Lock / Unlock Reference) and a shape's ``ignoreHwShader``;
    an attribute of a locked reference's node can't change."""
    flat = list(_flatten(args))
    if flat and not kwargs:
        node, attr = _split(flat[0])
        if attr == "locked" and len(flat) == 2:
            ref = next((r for r in _refs().references() if _refs().node_name(r) == node), None)
            if ref is not None:
                _refs().set_locked(ref, bool(flat[1]))
                return None
        if attr in ("ignoreHwShader", "ihs") and len(flat) == 2:
            ob = _shim._object(node) if _shim.objExists(node) else None
            if ob is not None:
                rec = _ob_rec(ob, DISPLAY_PROP)
                rec["ignoreHwShader"] = bool(flat[1])
                ob[DISPLAY_PROP] = rec
                return None
    if flat and _refs().references() and _locked_ref_object(flat[0]) and not (
            set(kwargs) & {"lock", "l", "keyable", "k", "channelBox", "cb"}):
        raise RuntimeError(f"The attribute '{flat[0]}' is from a locked referenced file, and cannot be changed")
    return _BASE["setAttr"](*args, **kwargs)


def _data_node(name):
    return _r11b()._node(str(name)) is not None


def select(*args, **kwargs):
    """``select``; also Maya data nodes alone (assets, the batch-14 shading nodes)."""
    names = [str(a) for a in _flatten(args)]
    if names and set(kwargs) <= {"replace", "r"} and all(_data_node(n) and bpy.data.objects.get(n) is None
                                                          for n in names):
        from . import cmds_nodes
        cmds_nodes.select_nodes(names)
        return None
    return _BASE["select"](*args, **kwargs)


def nodeType(*args, **kwargs):
    """``nodeType``; also Create Asset with Transform's dagContainer."""
    names = [str(a) for a in _flatten(args)]
    if len(names) == 1 and not kwargs:
        ob = bpy.data.objects.get(names[0].split(".", 1)[0].rsplit("|", 1)[-1])
        if ob is not None and DAG_CONTAINER in ob:
            return "dagContainer"
    return _BASE["nodeType"](*args, **kwargs)


def camera(*args, **kwargs):
    """``camera``; also ``-q -startupCamera`` (persp / top / front / side and their shapes)."""
    if (kwargs.get("query") or kwargs.get("q")) and (kwargs.get("startupCamera") or kwargs.get("sc")) and \
            set(kwargs) <= {"query", "q", "startupCamera", "sc"}:
        names = [str(a).rsplit("|", 1)[-1] for a in _flatten(args)]
        if len(names) != 1:
            raise RuntimeError("camera -q -startupCamera: give one camera")
        return names[0] in _shim.DEFAULT_CAMERAS or names[0] in {c + "Shape" for c in _shim.DEFAULT_CAMERAS}
    return _BASE["camera"](*args, **kwargs)


# --- assets ---------------------------------------------------------------------------------------------------------

def _containers():
    return {n: d for n, d in _r11b()._nodes().items() if d.get("type") == "container"}


def _dag_containers():
    return [o for o in bpy.context.scene.objects if DAG_CONTAINER in o]


def _members(name):
    ob = bpy.data.objects.get(name)
    if ob is not None and DAG_CONTAINER in ob:
        return list(ob[DAG_CONTAINER])
    rec = _r11b()._node(name)
    return list(rec.get("members", ())) if rec else []


def _dag_container(nodes, name=None):
    from . import cmds_nodes
    r11b = _r11b()
    first = nodes[0] if nodes else "container"
    cname = r11b._unique(str(name) if name else f"{first.rsplit('|', 1)[-1]}_AST")
    ob = bpy.data.objects.new(cname, None)
    ob.empty_display_size = 0.0
    (bpy.context.collection or bpy.context.scene.collection).objects.link(ob)
    _shim.new_rotation_mode(ob)
    ob[DAG_CONTAINER] = [str(n) for n in nodes]
    _shim._view_layer()
    for n in nodes:
        if bpy.data.objects.get(str(n)) is not None:
            _shim.parent(str(n), cname)
    cmds_nodes.select_nodes([cname])
    return cname


def container(*args, **kwargs):
    """``container``; also -type dagContainer, -publishAndBind / -unbindAndUnpublish / -q -bindAttr /
    -publishName, -q -findContainer, -current; a new asset is selected."""
    from . import cmds_nodes
    kw = dict(kwargs)
    query = kw.get("query") or kw.get("q")
    edit = kw.get("edit") or kw.get("e")
    names = [str(a) for a in _flatten(args)]
    typ = kw.get("type", kw.get("typ"))
    if query:
        find = _kw(kw, "findContainer", "fc")
        if find is not None:
            want = {str(n) for n in _flatten([find])}
            for n in sorted(_containers()) + [o.name for o in _dag_containers()]:
                if want & set(_members(n)):
                    return n
            return None
        cur = _kw(kw, "current", "c")
        if cur is not None and not names:
            return _scene_rec().get("current_container", "")
        if names and bpy.data.objects.get(names[0]) is not None and DAG_CONTAINER in bpy.data.objects[names[0]]:
            if kw.get("nodeList") or kw.get("nl"):
                return _members(names[0]) or None
        bind = _kw(kw, "bindAttr", "ba")
        pub = _kw(kw, "publishName", "pn")
        if (bind or pub) and len(names) == 1 and names[0] in _containers():
            pairs = list(_r11b()._node(names[0]).get("bind", ()))
            if bind:
                return [x for p in pairs for x in p] or None
            return [p[1] for p in pairs] or None
        return _BASE["container"](*args, **kwargs)
    if edit and len(names) == 1:
        pb = _kw(kw, "publishAndBind", "pb")
        ub = _kw(kw, "unbindAndUnpublish", "ubp")
        cur = _kw(kw, "current", "c")
        if pb is not None or ub is not None or cur is not None:
            _Flags("container", {k: v for k, v in kw.items() if k not in ("edit", "e")}).done()
            if cur is not None:
                _set_scene("current_container", names[0] if cur else "")
                return None
            nodes = _r11b()._nodes()
            if names[0] not in nodes:
                raise RuntimeError(f"container: {names[0]} is not an asset")
            rec = _r11b()._node(names[0])
            pairs = [list(p) for p in rec.get("bind", ())]
            if pb is not None:
                plug, pname = [str(x) for x in _flatten([pb])]
                if not _shim.objExists(plug.split(".", 1)[0]):
                    raise RuntimeError(f"container: No object matches name: {plug}")
                pairs = [p for p in pairs if p[1] != pname] + [[plug, pname]]
            if ub is not None:
                pairs = [p for p in pairs if p[0] != str(ub)]
            rec["bind"] = pairs
            nodes[names[0]] = rec
            return None
    if typ == "dagContainer" and not (query or edit):
        add = _kw(kw, "addNode", "an")
        name = _kw(kw, "name", "n")
        kw.pop("type", None)
        kw.pop("typ", None)
        for k in ("force", "f", "includeHierarchyBelow", "ihb", "includeShapes", "ish", "includeTransform", "it"):
            kw.pop(k, None)
        _Flags("container", kw).done()
        return _dag_container([str(n) for n in _flatten([add])] if add is not None else [], name)
    out = _BASE["container"](*args, **kwargs)
    if not (query or edit) and isinstance(out, str):
        cmds_nodes.select_nodes([out])
    return out


def _delete_containers(names):
    nodes = _r11b()._nodes()
    for n in names:
        ob = bpy.data.objects.get(n)
        if ob is not None and DAG_CONTAINER in ob:
            for ch in list(ob.children):
                _shim.parent(ch.name, world=True)
            bpy.data.objects.remove(ob, do_unlink=True)
        elif n in nodes:
            del nodes[n]
    if _scene_rec().get("current_container") in names:
        _set_scene("current_container", "")
    _shim.select(clear=True)


def DeleteAllContainers(*args, **kwargs):
    """Edit > Delete All by Type > Assets: every asset goes, its members stay."""
    _runtime("DeleteAllContainers", args, kwargs)
    _delete_containers(sorted(_containers()) + [o.name for o in _dag_containers()])
    return None


def DeleteSelectedContainers(*args, **kwargs):
    """Edit > Delete by Type > Assets: the selected assets go, their members stay."""
    _runtime("DeleteSelectedContainers", args, kwargs)
    sel = [str(n) for n in (_shim.ls(selection=True) or [])]
    mine = [n for n in sel if n in _containers() or (bpy.data.objects.get(n) is not None
                                                     and DAG_CONTAINER in bpy.data.objects[n])]
    _delete_containers(mine)
    return None


def ClearCurrentContainer(*args, **kwargs):
    """Modify > Asset > Advanced Assets > Set Current Asset > None."""
    _runtime("ClearCurrentContainer", args, kwargs)
    _set_scene("current_container", "")
    return None


# --- Hypershade data nodes -----------------------------------------------------------------------------------------

def _shading_data_node(typ, name=None):
    from . import cmds_nodes
    r11b = _r11b()
    node = r11b._unique(str(name)) if name else r11b._next(typ)
    r11b._nodes(create=True)[node] = {"type": typ, "members": []}
    cmds_nodes.select_nodes([node])
    return node


def shadingNode(*args, **kwargs):
    """``shadingNode``; also the batch-14 utility / glow / rendering node types (data nodes)."""
    types = [str(t) for t in _flatten(args)]
    if len(types) == 1 and types[0] in SHADING_TYPES:
        f = _Flags("shadingNode", kwargs)
        name = f.get("name", "n")
        for long, short in (("asUtility", "au"), ("asRendering", "ar"), ("asShader", "asShader"),
                            ("asTexture", "at"), ("asLight", "al"), ("asPostProcess", "app"),
                            ("skipSelect", "ss"), ("shared", "s")):
            f.get(long, short, False)
        f.done()
        return _shading_data_node(types[0], name)
    return _BASE["shadingNode"](*args, **kwargs)


def createNode(*args, **kwargs):
    """``createNode``; also the batch-14 shading data node types."""
    types = [str(t) for t in _flatten(args)]
    if len(types) == 1 and types[0] in SHADING_TYPES:
        f = _Flags("createNode", kwargs)
        name = f.get("name", "n")
        f.get("skipSelect", "ss", False)
        f.get("shared", "s", False)
        f.done()
        return _shading_data_node(types[0], name)
    return _BASE["createNode"](*args, **kwargs)


# --- Display ----------------------------------------------------------------------------------------------------------

def polyOptions(*args, **kwargs):
    """``polyOptions``; also -displayWarp (Non-planar Faces: the shape's displayNonPlanar) and
    -displayItemNumbers vertex edge face uv (the shape's displayItemNumbers bits)."""
    kw = dict(kwargs)
    warp = _kw(kw, "displayWarp", "dw")
    din = _kw(kw, "displayItemNumbers", "din")
    query = kw.get("query") or kw.get("q")
    if (warp is None and din is None) or query:
        return _BASE["polyOptions"](*args, **kwargs)
    from . import cmds_display_ops as disp
    if kw.get("relative") or kw.get("r"):
        kw.pop("relative", None)
        kw.pop("r", None)
    rest = {k: v for k, v in kw.items() if k not in ("global", "gl", "activeObjects", "ao")}
    if rest:
        _BASE["polyOptions"](*args, **rest)
    for ob in disp._mesh_targets(args):
        if warp is not None:
            disp.set_value(ob, True, "displayNonPlanar", [bool(warp)])
        if din is not None:
            bits = [bool(v) for v in _flatten([din])]
            cur = int(disp.value(ob, True, "displayItemNumbers"))
            for on, bit in zip(bits, _ID_BITS):
                cur = (cur | bit) if on else (cur & ~bit)
            disp.set_value(ob, True, "displayItemNumbers", [cur])
    return None


def _nurbs(args):
    return [o for o in _shim._objects(args) if o.type in ('SURFACE', 'CURVE')]


def displaySmoothness(*args, **kwargs):
    """``displaySmoothness``; on NURBS objects -divisionsU / -divisionsV / -pointsWire / -pointsShaded are kept
    (Display > NURBS > Custom) and given back by -query ([value])."""
    obs = _nurbs(args)
    if not obs:
        return _BASE["displaySmoothness"](*args, **kwargs)
    kw = dict(kwargs)
    query = _kw(kw, "query", "q")
    vals = {}
    for long, short in _SMOOTH_FLAGS:
        v = _kw(kw, long, short)
        if v is not None:
            vals[long] = v
    if query:
        _Flags("displaySmoothness", kw).done()
        rec = _ob_rec(obs[0], DISPLAY_PROP)
        for long, _short in _SMOOTH_FLAGS:
            if long in vals:
                return [int(rec.get(long, _NURBS_DEFAULTS[long]))]
        return None
    for k in ("polygonObject", "po", "hull", "hl", "full", "f", "boundary", "bn", "simplifyU", "su", "simplifyV",
              "sv", "renderTessellation", "rt", "all", "all"):
        kw.pop(k, None)
    _Flags("displaySmoothness", kw).done()
    for ob in obs:
        rec = _ob_rec(ob, DISPLAY_PROP)
        rec.update({k: int(v) for k, v in vals.items()})
        ob[DISPLAY_PROP] = rec
    return None


# Maya's NURBS display defaults (Display > NURBS > Medium)
_NURBS_DEFAULTS = {"divisionsU": 1, "divisionsV": 1, "pointsWire": 4, "pointsShaded": 1}


def CustomNURBSSmoothness(*args, **kwargs):
    """Display > NURBS > Custom Smoothness with the menu's defaults on the selected NURBS objects."""
    _runtime("CustomNURBSSmoothness", args, kwargs)
    obs = _nurbs([])
    if obs:
        displaySmoothness([o.name for o in obs], **_CUSTOM_SMOOTHNESS)
    return None


def toggle(*args, **kwargs):
    """``toggle``; also -normal (Display > NURBS > Normals), -surfaceFace (Patch Centers) and -geometry (Object
    Display > Geometry / No Geometry; on unless turned off), kept per object."""
    kw = dict(kwargs)
    flag = None
    for long, short in (("normal", "nr"), ("surfaceFace", "sf"), ("geometry", "g")):
        if _kw(kw, long, short):
            flag = long
    if flag is None:
        return _BASE["toggle"](*args, **kwargs)
    query = _kw(kw, "query", "q")
    state = _kw(kw, "state", "st")
    _Flags("toggle", kw).done()
    obs = list(_shim._objects(args))
    if query:
        return bool(_ob_rec(obs[0], DISPLAY_PROP).get(flag, flag == "geometry")) if obs else None
    for ob in obs:
        rec = _ob_rec(ob, DISPLAY_PROP)
        rec[flag] = (not rec.get(flag, flag == "geometry")) if state is None else bool(state)
        ob[DISPLAY_PROP] = rec
    return None


def displayPref(*args, **kwargs):
    """``displayPref -displayAffected on|off`` = Display > Animation > Highlight Affected (kept in the scene)."""
    f = _Flags("displayPref", kwargs)
    query = f.get("query", "q", False)
    affected = f.get("displayAffected", "da")
    f.done()
    if list(_flatten(args)):
        raise TypeError("displayPref takes no arguments")
    if query:
        if affected is not None:
            return bool(_scene_rec().get("displayAffected", True))
        raise RuntimeError("displayPref: -query works with -displayAffected")
    if affected is not None:
        _set_scene("displayAffected", bool(affected))
    return None


def HideObjectGeometry(*args, **kwargs):
    """Display > Object Display > No Geometry (toggle -state off -geometry) on the selection."""
    _runtime("HideObjectGeometry", args, kwargs)
    _shim.toggle(state=False, geometry=True)
    return None


def ShowObjectGeometry(*args, **kwargs):
    """Display > Object Display > Geometry (toggle -state on -geometry) on the selection."""
    _runtime("ShowObjectGeometry", args, kwargs)
    _shim.toggle(state=True, geometry=True)
    return None


# --- Playback / keys / attributes ----------------------------------------------------------------------------------

def playbackOptions(*args, **kwargs):
    """``playbackOptions``; also -blockingAnim (Playback > Enable Stepped Preview, kept in the scene)."""
    kw = dict(kwargs)
    blocking = _kw(kw, "blockingAnim", "ba")
    if blocking is None:
        return _BASE["playbackOptions"](*args, **kwargs)
    if kw.get("query") or kw.get("q"):
        return bool(_scene_rec().get("blockingAnim", False))
    _set_scene("blockingAnim", bool(blocking))
    if set(kw) - {"edit", "e"}:
        return _BASE["playbackOptions"](*args, **kw)
    return None


def PlaybackSteppedPreview(*args, **kwargs):
    """Playback > Enable Stepped Preview: playbackOptions -blockingAnim toggled."""
    _runtime("PlaybackSteppedPreview", args, kwargs)
    _set_scene("blockingAnim", not _scene_rec().get("blockingAnim", False))
    return None


def cutKey(*args, **kwargs):
    """``cutKey``; ``-animation keys`` with no names cuts the selected keys (selectKey) only."""
    kw = dict(kwargs)
    anim = _kw(kw, "animation", "an")
    if anim is None:
        return _BASE["cutKey"](*args, **kwargs)
    if str(anim) != "keys" or list(_flatten(args)):
        return _BASE["cutKey"](*args, **kw)
    kw.pop("clear", None)
    kw.pop("cl", None)
    _Flags("cutKey", kw).done()
    from .cmds_key_ops2 import scene_curves
    n = 0
    for _ob, _key, fc in scene_curves():
        doomed = [kp for kp in fc.keyframe_points if kp.select_control_point]
        for kp in reversed(doomed):
            fc.keyframe_points.remove(kp)
            n += 1
        if doomed:
            fc.update()
    bpy.context.view_layer.update()
    return n


def _curve_channels(names):
    """{curve name: (object, channel key)} of the scene's anim curves among ``names``."""
    from .cmds_anim import curve_name
    from .cmds_key_ops2 import scene_curves
    want = set(names)
    out = {}
    for ob, key, _fc in scene_curves():
        nm = curve_name(ob, key)
        if nm in want:
            out[nm] = (ob, key)
    return out


def delete(*args, **kwargs):
    """``delete``; also an animCurve by name (Channel Box > Break Connections: the channel's keys go)."""
    names = [str(n) for n in _flatten(args)]
    if names and not kwargs and not any(bpy.data.objects.get(n) is not None for n in names):
        curves = _curve_channels(names)
        if curves:
            from .cmds_anim import long_attr
            for ob, key in curves.values():
                _shim.cutKey(ob.name, attribute=long_attr(key), clear=True)
            rest = [n for n in names if n not in curves]
            return _BASE["delete"](rest) if rest else None
    return _BASE["delete"](*args, **kwargs)


def addAttr(*args, **kwargs):
    """``addAttr``; also -softMinValue / -softMaxValue and -usedAsColor (kept for attributeQuery)."""
    kw = dict(kwargs)
    smn = _kw(kw, "softMinValue", "smn")
    smx = _kw(kw, "softMaxValue", "smx")
    color = _kw(kw, "usedAsColor", "uac")
    nice = kw.get("niceName", kw.get("nn"))
    out = _BASE["addAttr"](*args, **kw)
    if smn is None and smx is None and not color and nice is None:
        return out
    ln = kw.get("longName", kw.get("ln"))
    obs = list(_shim._objects(args)) if ln else []
    for ob in obs:
        rec = _ob_rec(ob, ATTR_PROP)
        a = dict(rec.get(str(ln), {}))
        if smn is not None:
            a["softMin"] = float(smn)
        if smx is not None:
            a["softMax"] = float(smx)
        if color:
            a["usedAsColor"] = True
        if nice is not None:
            a["niceName"] = str(nice)
        rec[str(ln)] = a
        ob[ATTR_PROP] = rec
    return out


def attributeQuery(*args, **kwargs):
    """``attributeQuery``; also -softMin / -softMax / -usedAsColor / -niceName of addAttr's attributes."""
    kw = dict(kwargs)
    soft_min = _kw(kw, "softMin", "smn")
    soft_max = _kw(kw, "softMax", "smx")
    color = _kw(kw, "usedAsColor", "uac")
    nice = kw.get("niceName", kw.get("nn"))
    if soft_min is None and soft_max is None and color is None and not nice:
        return _BASE["attributeQuery"](*args, **kwargs)
    node = kw.get("node", kw.get("n"))
    attr = str(list(_flatten(args))[0])
    ob = _shim._object(str(node)) if node is not None and _shim.objExists(str(node)) else None
    rec = dict(_ob_rec(ob, ATTR_PROP).get(attr, {})) if ob is not None else {}
    if nice and soft_min is None and soft_max is None and color is None:
        return rec["niceName"] if "niceName" in rec else _BASE["attributeQuery"](*args, **kwargs)
    if color is not None:
        return bool(rec.get("usedAsColor", False))
    key = "softMin" if soft_min is not None else "softMax"
    if key in rec:
        return [rec[key]]
    return _BASE["attributeQuery"](attr, node=node, minimum=True) if key == "softMin" else \
        _BASE["attributeQuery"](attr, node=node, maximum=True)


# --- layers ---------------------------------------------------------------------------------------------------------

def animLayer(*args, **kwargs):
    """``animLayer``; a new layer without a name is animLayerN (Maya's), -attribute / -removeAttribute take one
    plug too."""
    kw = dict(kwargs)
    for long, short in (("attribute", "at"), ("removeAttribute", "ra")):
        for k in (long, short):
            if isinstance(kw.get(k), str):
                kw[k] = [kw[k]]
    names = list(_flatten(args))
    if not names and not any(kw.get(k) for k in ("query", "q", "edit", "e")):
        from ..operators import naming
        taken = {e.name for e in getattr(bpy.context.scene, "allset_anim_layers", ())} | \
            {o.name for o in bpy.data.objects}
        try:
            existing = {str(n) for n in (_BASE["ls"](type="animLayer") or [])}
        except (RuntimeError, ValueError, TypeError):
            existing = set()
        taken |= existing
        args = (f"animLayer{naming.next_number('animLayer', taken)}",)
    return _BASE["animLayer"](*args, **kw)


def _with_shapes(names):
    out = []
    for n in names:
        out.append(n)
        ob = bpy.data.objects.get(str(n))
        shape = _shim.shape_of(ob) if ob is not None else None
        if shape and shape != n and shape not in names:
            out.append(shape)
    return out


def editDisplayLayerMembers(*args, **kwargs):
    """``editDisplayLayerMembers``; ``defaultLayer -q`` also lists the members' shapes, like Maya's."""
    res = _BASE["editDisplayLayerMembers"](*args, **kwargs)
    names = [str(a) for a in _flatten(args)]
    if (kwargs.get("query") or kwargs.get("q")) and names == ["defaultLayer"] and res:
        return _with_shapes(list(res))
    return res


def _note_shallow(layer, members, kwargs):
    """Render layer members added without -noRecurse bring their shapes (Maya lists them as members too)."""
    rec = _scene_rec()
    deep = dict(rec.get("rl_deep", {}))
    names = set(deep.get(str(layer), []))
    if kwargs.get("noRecurse") or kwargs.get("nr"):
        names -= set(members)
    else:
        names |= set(members)
    deep[str(layer)] = sorted(names)
    _set_scene("rl_deep", deep)


def createRenderLayer(*args, **kwargs):
    """``createRenderLayer``; remembers which members came in with their shapes (no -noRecurse)."""
    out = _BASE["createRenderLayer"](*args, **kwargs)
    members = [str(a) for a in _flatten(args)]
    if not members and not (kwargs.get("empty") or kwargs.get("e")):
        members = [o.name for o in _shim._selection()]
    if out:
        _note_shallow(out, members, kwargs)
    return out


def editRenderLayerMembers(*args, **kwargs):
    """``editRenderLayerMembers``; ``-q`` lists the shapes of members added without -noRecurse too, like Maya's."""
    res = _BASE["editRenderLayerMembers"](*args, **kwargs)
    names = [str(a) for a in _flatten(args)]
    if (kwargs.get("query") or kwargs.get("q")) and res:
        deep = set(_scene_rec().get("rl_deep", {}).get(names[0] if names else "", []))
        return _with_shapes([n for n in res if n in deep]) + [n for n in res if n not in deep]
    if names and not (kwargs.get("remove") or kwargs.get("r")):
        _note_shallow(names[0], names[1:], kwargs)
    return res


# --- Texturing --------------------------------------------------------------------------------------------------------

def _reference_objects():
    from .cmds_r9def_c_ops import REFERENCE
    out = []
    for ob in _shim._selection():
        ref = ob.get(REFERENCE)
        if isinstance(ref, bpy.types.Object) and ref.name in bpy.context.scene.objects:
            out.append((ob, ref))
    return out


def SelectTextureReferenceObject(*args, **kwargs):
    """Texturing > Select Texture Reference Object: the selected meshes' texture reference objects."""
    _runtime("SelectTextureReferenceObject", args, kwargs)
    refs = [r for _o, r in _reference_objects()]
    if refs:
        _shim._select_only(refs)
    return None


def DeleteTextureReferenceObject(*args, **kwargs):
    """Texturing > Delete Texture Reference Object: the reference object's shape goes (Maya keeps its transform,
    an empty one) and the link with it."""
    from .cmds_r9def_c_ops import REFERENCE
    _runtime("DeleteTextureReferenceObject", args, kwargs)
    for ob, ref in _reference_objects():
        name, parent, mw = ref.name, ref.parent, ref.matrix_world.copy()
        colls = list(ref.users_collection)
        me = ref.data
        bpy.data.objects.remove(ref, do_unlink=True)
        if me is not None and me.users == 0:
            bpy.data.meshes.remove(me)
        empty = bpy.data.objects.new(name, None)
        for c in colls or [bpy.context.scene.collection]:
            c.objects.link(empty)
        empty.parent = parent
        empty.matrix_world = mw
        empty.empty_display_size = 0.0
        _shim.new_rotation_mode(empty)
        del ob[REFERENCE]
    _shim._view_layer()
    return None


# --- origin axis / IK solve / poses / shells ----------------------------------------------------------------------------

def _set_origin_axis(on):
    """The 3D Views' world axes (Blender's overlay X / Y axis lines; Z too when it is the floor's depth axis)."""
    _set_scene("originAxis", bool(on))
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            if area.type == 'VIEW_3D':
                ov = area.spaces.active.overlay
                ov.show_axis_x = ov.show_axis_y = bool(on)


def toggleAxis(*args, **kwargs):
    """``toggleAxis -origin on|off`` = Display > Heads Up Display > Origin Axis; ``-q -origin``."""
    f = _Flags("toggleAxis", kwargs)
    query = f.get("query", "q", False)
    origin = f.get("origin", "o")
    f.get("view", "v")
    f.done()
    if query:
        return bool(_scene_rec().get("originAxis", True))
    if origin is not None:
        _set_origin_axis(origin)
    return None


def ToggleOriginAxis(*args, **kwargs):
    """Display > Heads Up Display > Origin Axis."""
    _runtime("ToggleOriginAxis", args, kwargs)
    _set_origin_axis(not _scene_rec().get("originAxis", True))
    return None


def ikSystem(*args, **kwargs):
    """``ikSystem``; also ``-solve on|off`` (Key > IK/FK Keys > Enable IK Solver: every IK constraint muted while
    off)."""
    kw = dict(kwargs)
    sol = _kw(kw, "solve", "sol")
    if sol is None:
        return _BASE["ikSystem"](*args, **kwargs)
    if kw.get("query") or kw.get("q"):
        return bool(_scene_rec().get("ikSolve", True))
    muted = list(_scene_rec().get("ikMuted", []))      # the constraints this switch muted ("ob/bone/constraint")
    for ob in bpy.context.scene.objects:
        if ob.type != 'ARMATURE':
            continue
        for pb in ob.pose.bones:
            for c in pb.constraints:
                key = f"{ob.name}/{pb.name}/{c.name}"
                if c.type not in ('IK', 'SPLINE_IK'):
                    continue
                if not sol and not c.mute:
                    c.mute = True
                    muted.append(key)
                elif sol and key in muted:
                    c.mute = False
    _set_scene("ikSolve", bool(sol))
    _set_scene("ikMuted", [] if sol else muted)
    bpy.context.view_layer.update()
    rest = {k: v for k, v in kw.items() if k not in ("edit", "e")}
    return _BASE["ikSystem"](*args, **rest) if rest else None


def polySelect(*args, **kwargs):
    """``polySelect``; also ``-extendToShell <face>`` (the faces connected to that face are selected)."""
    kw = dict(kwargs)
    shell = _kw(kw, "extendToShell", "ets")
    if shell is None:
        return _BASE["polySelect"](*args, **kwargs)
    add = _kw(kw, "add", "add")
    for k in ("replace", "r", "noSelection", "ns"):
        kw.pop(k, None)
    _Flags("polySelect", kw).done()
    import bmesh
    out = []
    for ob in [o for o in _shim._objects(args) if o.type == 'MESH']:
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bm.faces.ensure_lookup_table()
        first = [int(i) for i in _flatten([shell])]
        seen = set()
        todo = [bm.faces[i] for i in first if i < len(bm.faces)]
        while todo:
            fa = todo.pop()
            if fa.index in seen:
                continue
            seen.add(fa.index)
            todo += [g for e in fa.edges for g in e.link_faces if g.index not in seen]
        bm.free()
        out += [f"{ob.name}.f[{i}]" for i in sorted(seen)]
    if out:
        if add:
            _shim.select(out, add=True)
        else:
            _shim.select(out)
    return [int(n.rsplit("[", 1)[1][:-1]) for n in out] or None


def _poses():
    rec = bpy.context.scene.get(POSES_PROP)
    return rec.to_dict() if hasattr(rec, "to_dict") else dict(rec or {})


def pose(*args, **kwargs):
    """``pose char -name p`` = Trax Editor > Create > Pose (the character set's current values kept);
    ``-apply -name p``; ``-q -allPoses``."""
    f = _Flags("pose", kwargs)
    query = f.get("query", "q", False)
    name = f.get("name", "n")
    apply_ = f.get("apply", "a", False)
    every = f.get("allPoses", "ap", False)
    f.done()
    chars = [str(a) for a in _flatten(args)]
    if len(chars) != 1:
        raise RuntimeError("pose: give one character set")
    ch = chars[0]
    poses = _poses()
    mine = dict(poses.get(ch, {}))
    if query:
        if every:
            return list(mine) or None
        raise RuntimeError("pose: -query works with -allPoses")
    if apply_:
        if name not in mine:
            raise RuntimeError(f"pose: {ch} has no pose '{name}'")
        for plug, value in dict(mine[name]).items():
            _shim.setAttr(plug, value)
        return None
    plugs = [str(p) for p in (_shim.character(ch, q=True) or [])]
    taken = set(mine)
    pname = str(name) if name else "pose"
    if pname in taken or not name:
        n = 1
        while f"{pname}{n}" in taken:
            n += 1
        pname = f"{pname}{n}" if (pname in taken or not name) else pname
    mine[pname] = {p: float(_shim.getAttr(p)) for p in plugs}
    poses[ch] = mine
    bpy.context.scene[POSES_PROP] = poses
    return pname
