# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's public XGen Python API (``import xgenm as xg``) for legacy XGen collections and descriptions (tag groom;
parity scenarios 4050-4058, values from Maya 2027.3).

A collection (palette) is an empty object of node type ``xgmPalette``; a description is an empty parented to it whose
shape is ``<description>Shape`` (``xgmDescription``). Their XGen attributes (string values, like XGen's) live in the
scene (``LEGACY_PROP``, JSON): the palette's, the description's and its objects' (renderer, primitive, generator, GL
preview renderer, FX modules), with Maya's defaults (xgen_legacy_data.py).

- ``createDescription(palette, description, primitive, generator, renderer, method)``: primitive Spline / Card /
  Sphere / Archive, generator Random / Uniform, renderer Renderman, method Guides (XGen rejects others: "Invalid
  interpolation method given", the call returns ""); the palette is made when missing; bound to the selected meshes.
- ``palettes``, ``descriptions``, ``objects``, ``allAttrs``, ``getAttr``, ``setAttr``, ``addFXModule`` (the module's
  type name, e.g. "NoiseFXModule"; returns "Noise1"; XGen lists Clumping modules first), ``fxModules``,
  ``fxModuleType``, ``exportPalette`` (a .xgen file: Palette, Description, object and Patches sections),
  ``deleteDescription``, ``deletePalette``, ``setProjectPath`` / ``getProjectPath``.

Primitive placement (the generated hairs) is not built: Blender has no XGen generator (parity rows TODO)."""

import datetime
import json
import os

import bpy

from . import xgen_legacy_data as _data

LEGACY_PROP = "allset_xgen_legacy"
PALETTE_TYPE = "xgmPalette"
DESCRIPTION_TYPE = "xgmDescription"
PRIMITIVES = {"Spline": "SplinePrimitive", "Card": "CardPrimitive", "Sphere": "SpherePrimitive",
              "Archive": "ArchivePrimitive"}
GENERATORS = {"Random": "RandomGenerator", "Uniform": "UniformGenerator"}
RENDERERS = {"Renderman": "RendermanRenderer"}
METHODS = ("Guides",)
_PROJECT = {"path": ""}


def _store():
    try:
        data = json.loads(bpy.context.scene.get(LEGACY_PROP, "{}"))
    except (TypeError, ValueError):
        data = {}
    return data if isinstance(data, dict) else {}


def _save(data):
    bpy.context.scene[LEGACY_PROP] = json.dumps(data)


def _log(msg):
    print("Error: XGen:  %s " % msg)


def setProjectPath(path):
    _PROJECT["path"] = str(path)
    return True


def getProjectPath():
    return _PROJECT["path"]


def _palette_object(name):
    ob = bpy.data.objects.get(name)
    if ob is None:
        ob = bpy.data.objects.new(name, None)
        bpy.context.scene.collection.objects.link(ob)
        ob["allset_node_type"] = PALETTE_TYPE
        from . import cmds_shim
        cmds_shim.new_rotation_mode(ob)
    return ob


def createPalette(name, *args):
    data = _store()
    if name not in data:
        data[name] = {"attrs": {"name": name, "parent": "", "xgDataPath": "${PROJECT}xgen/collections/" + name,
                                "xgProjectPath": _PROJECT["path"], "xgDogTag": ""}, "descs": {}}
        _save(data)
        _palette_object(name)
    return True


def createDescription(palette, description, primitive, generator, renderer, method, *args):
    """Create a new description with the selected objects (XGen API); "" when an argument is invalid."""
    prim, gen, ren = PRIMITIVES.get(primitive), GENERATORS.get(generator), RENDERERS.get(renderer)
    if prim is None:
        _log("Trying to use the %sPrimitive module but it is not registered." % primitive)
        _log("Invalid primitive specified for creating description.")
        return ""
    if gen is None or ren is None:
        _log("Invalid generator or renderer specified for creating description.")
        return ""
    if method not in METHODS:
        _log("Invalid interpolation method given.")
        return ""
    createPalette(palette)
    data = _store()
    from . import cmds_shim
    meshes = [o.name for o in cmds_shim._selection() if o.type == 'MESH']
    order = _data.OBJECT_ORDER.get("%s/%s" % (primitive, generator))
    if order is None:
        order = [ren, prim, gen, "GLRenderer"]
    objects = {o: dict(_data.OBJECT_ATTRS.get(o, {})) for o in order}
    attrs = {"name": description}
    attrs.update(_data.DESCRIPTION_ATTRS)
    pal = data[palette]
    attrs["descriptionId"] = str(pal.get("next_id", 0))      # 0, 1, ... per collection (parity 4056)
    pal["next_id"] = pal.get("next_id", 0) + 1
    data[palette]["descs"][description] = {"attrs": attrs, "order": order, "objects": objects, "fx": [],
                                           "meshes": meshes, "primitive": prim}
    _save(data)
    ob = bpy.data.objects.new(description, None)
    bpy.context.scene.collection.objects.link(ob)
    ob["allset_shape_type"] = DESCRIPTION_TYPE
    ob.parent = _palette_object(palette)
    cmds_shim.new_rotation_mode(ob)
    return description


def palettes():
    return tuple(_store())


def descriptions(palette=None):
    data = _store()
    if palette is None:
        return tuple(d for p in data.values() for d in p["descs"])
    return tuple(data.get(palette, {}).get("descs", {}))


def _desc(palette, description):
    d = _store().get(palette, {}).get("descs", {}).get(description)
    if d is None:
        raise ValueError("XGen: no description %s in %s" % (description, palette))
    return d


def objects(palette, description, *args):
    d = _desc(palette, description)
    return tuple(d["order"])


def fxModules(palette, description):
    return tuple(name for name, _t, _a in _desc(palette, description)["fx"])


def fxModuleType(palette, description, module):
    for name, t, _a in _desc(palette, description)["fx"]:
        if name == module:
            return t
    return ""


def addFXModule(palette, description, module_type, name=""):
    """Add an FX module (its type name, e.g. "NoiseFXModule"); returns its name ("Noise1")."""
    if not module_type.endswith("FXModule"):
        _log("Trying to use the %s module but it is not registered." % module_type)
        _log("Could not add Modifier [%s, %s, ] " % (palette, description))
        return ""
    data = _store()
    d = data[palette]["descs"][description]
    base = module_type[:-len("FXModule")]
    taken = {n for n, _t, _a in d["fx"]}
    i = 1
    while not name and "%s%d" % (base, i) in taken:
        i += 1
    name = name or "%s%d" % (base, i)
    attrs = dict(_data.FX_ATTRS.get(module_type, {"active": "true", "mask": "1.0", "name": ""}))
    attrs["name"] = name
    entry = [name, module_type, attrs]
    if module_type == "ClumpingFXModule":     # XGen keeps clumping modules ahead of the others
        at = sum(1 for _n, t, _a in d["fx"] if t == "ClumpingFXModule")
        d["fx"].insert(at, entry)
    else:
        d["fx"].append(entry)
    _save(data)
    return name


def _attrs(palette, description=None, obj=None):
    data = _store()
    if palette not in data:
        raise ValueError("XGen: no palette %s" % palette)
    if description is None:
        return data, data[palette]["attrs"]
    d = data[palette]["descs"][description]
    if not obj:
        return data, d["attrs"]
    if obj in d["objects"]:
        return data, d["objects"][obj]
    for name, _t, attrs in d["fx"]:
        if name == obj:
            return data, attrs
    raise ValueError("XGen: no object %s in %s" % (obj, description))


def allAttrs(palette, description=None, obj=None):
    return tuple(_attrs(palette, description, obj)[1])


def attrs(palette, description=None, obj=None):
    return allAttrs(palette, description, obj)


def getAttr(attr, palette, description=None, obj=None):
    return str(_attrs(palette, description, obj)[1].get(attr, ""))


def setAttr(attr, value, palette, description=None, obj=None):
    data, table = _attrs(palette, description, obj)
    table[attr] = str(value)
    _save(data)
    return True


def attrExists(attr, palette, description=None, obj=None):
    try:
        return attr in _attrs(palette, description, obj)[1]
    except (ValueError, KeyError):
        return False


def deleteDescription(palette, description):
    data = _store()
    if description not in data.get(palette, {}).get("descs", {}):
        return False
    del data[palette]["descs"][description]
    _save(data)
    ob = bpy.data.objects.get(description)
    if ob is not None:
        bpy.data.objects.remove(ob)
    return True


def deletePalette(palette):
    data = _store()
    if palette not in data:
        return False
    for d in list(data[palette]["descs"]):
        deleteDescription(palette, d)
    data = _store()
    del data[palette]
    _save(data)
    ob = bpy.data.objects.get(palette)
    if ob is not None:
        bpy.data.objects.remove(ob)
    return True


def _block(name, table):
    lines = [name]
    for k, v in table.items():
        tabs = "\t" * max(1, 3 - (len(k) + 1) // 8)
        lines.append("\t%s%s%s" % (k, tabs, v))
    lines.append("\tendAttrs")
    return lines


def exportPalette(palette, path):
    """Generate > Export Collections: the collection as a .xgen file."""
    data = _store()
    pal = data[palette]
    lines = ["# XGen Palette File", "#", "# Version:  LucyBridge", "# Author:   %s" % os.environ.get("USER", ""),
             "# Date:     %s" % datetime.datetime.now().strftime("%a %b %d %H:%M:%S %Y"), "FileVersion 18"]
    lines += _block("Palette", pal["attrs"])
    for name, d in pal["descs"].items():
        attrs = dict(d["attrs"])
        attrs["xgDataPath"] = "${PROJECT}xgen/collections/%s/" % palette
        attrs["xgProjectPath"] = _PROJECT["path"]
        lines += _block("Description", attrs)
        for obj in d["order"]:
            lines += _block(obj, d["objects"][obj])
        for fx_name, t, fx_attrs in d["fx"]:
            lines += _block(t, fx_attrs)
        lines.append("\tActive\t%s" % d["primitive"])
        lines.append("\tPreview\tGLRenderer")
        lines += ["Patches", "endPatches"]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    return True


def nodes_of_type(maya_type):
    """``ls -type xgmPalette / xgmDescription`` names."""
    data = _store()
    if maya_type == PALETTE_TYPE:
        return [p for p in data if bpy.data.objects.get(p) is not None]
    if maya_type == DESCRIPTION_TYPE:
        return ["%sShape" % d for p in data.values() for d in p["descs"] if bpy.data.objects.get(d) is not None]
    return []
