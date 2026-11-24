# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's Render Setup Python API, the everyday part: what ``import maya.app.renderSetup.model.renderSetup as
renderSetup`` gives a script in the kit (Script Editor ``runner`` rewrites that import to this module).

- ``renderSetup.instance()``: the scene's render setup; ``createRenderLayer(name)`` = a Blender View Layer of that
  name; ``getRenderLayers()``, ``getRenderLayer(name)``, ``getDefaultRenderLayer()`` (the scene's first View Layer,
  Maya's defaultRenderLayer), ``switchToLayer(layer)`` / ``getVisibleRenderLayer()``.
- ``layer.createCollection(name)`` -> a collection whose ``getSelector()`` takes ``setPattern("ball*")`` (fnmatch on
  transform names; ``names()`` = their long names) or ``staticSelection.set([...])``.
- ``collection.createAbsoluteOverride(node, attr)`` / ``createRelativeOverride``: ``setAttrValue(v)``. While a layer is
  visible its overrides hold on the attribute of every collection member (a shape attribute on each member's shape),
  set through the cmds shim's ``setAttr``; switching to another layer puts the values back.
The setup lives in the scene (``PROP``), so it survives saving; the objects found by a pattern are found again on
every switch, like Maya.
"""

import fnmatch

import bpy

PROP = "allset_render_setup"      # Scene: {"layers": {name: {"collections": {name: {...}}}}, "visible": name}
DEFAULT = "defaultRenderLayer"


def _cmds():
    from . import cmds_shim
    return cmds_shim


def _scene():
    return bpy.context.scene


def _data():
    raw = _scene().get(PROP)
    d = raw.to_dict() if raw is not None and hasattr(raw, "to_dict") else {}
    d.setdefault("layers", {})
    d.setdefault("visible", DEFAULT)
    return d


def _save(d):
    _scene()[PROP] = d


class Selector:
    def __init__(self, layer, coll):
        self._layer, self._coll = layer, coll

    def _entry(self):
        return _data()["layers"][self._layer]["collections"][self._coll]

    def _set(self, **kw):
        d = _data()
        d["layers"][self._layer]["collections"][self._coll].update(kw)
        _save(d)

    def setPattern(self, pattern):
        self._set(pattern=str(pattern))

    def getPattern(self):
        return self._entry().get("pattern", "")

    def staticSelection(self):
        return _Static(self)

    def members(self):
        e = self._entry()
        cmds = _cmds()
        obs = [o for o in _scene().objects if not cmds.internal(o)]
        out = []
        pats = [p for p in str(e.get("pattern", "")).replace(",", " ").split() if p]
        for o in obs:
            if any(fnmatch.fnmatchcase(o.name, p) for p in pats) or o.name in e.get("static", []):
                out.append(o)
        return out

    def names(self):
        cmds = _cmds()
        return {cmds._long_name(o) for o in self.members()}


class _Static:
    def __init__(self, selector):
        self._sel = selector

    def set(self, names):
        self._sel._set(static=[str(n).rsplit("|", 1)[-1] for n in names])

    def add(self, names):
        cur = list(self._sel._entry().get("static", []))
        self._sel._set(static=cur + [str(n).rsplit("|", 1)[-1] for n in names if n not in cur])

    def names(self):
        return set(self._sel._entry().get("static", []))


class Override:
    def __init__(self, layer, coll, name):
        self._layer, self._coll, self._name = layer, coll, name

    def name(self):
        return self._name

    def _entry(self):
        return _data()["layers"][self._layer]["collections"][self._coll]["overrides"][self._name]

    def setAttrValue(self, value):
        d = _data()
        d["layers"][self._layer]["collections"][self._coll]["overrides"][self._name]["value"] = value
        _save(d)
        if _data()["visible"] == self._layer:
            _apply(self._layer)

    def getAttrValue(self):
        return self._entry().get("value")

    def attributeName(self):
        return self._entry()["attr"]


class Collection:
    def __init__(self, layer, name):
        self._layer, self._name = layer, name

    def name(self):
        return self._name

    def getSelector(self):
        return Selector(self._layer, self._name)

    def _override(self, node, attr, kind):
        d = _data()
        ovs = d["layers"][self._layer]["collections"][self._name].setdefault("overrides", {})
        n = 1
        while f"{attr}{'' if n == 1 else n}" in ovs:
            n += 1
        name = f"{attr}{'' if n == 1 else n}"
        ovs[name] = {"node": str(node), "attr": str(attr), "kind": kind, "value": None}
        _save(d)
        return Override(self._layer, self._name, name)

    def createAbsoluteOverride(self, node, attr):
        return self._override(node, attr, "absolute")

    def createRelativeOverride(self, node, attr):
        return self._override(node, attr, "relative")


class RenderLayer:
    def __init__(self, name):
        self._name = name

    def name(self):
        return self._name

    def __eq__(self, other):
        return isinstance(other, RenderLayer) and other._name == self._name

    def __hash__(self):
        return hash(self._name)

    def createCollection(self, name):
        d = _data()
        colls = d["layers"][self._name].setdefault("collections", {})
        colls.setdefault(str(name), {"pattern": "", "static": [], "overrides": {}})
        _save(d)
        return Collection(self._name, str(name))

    def getCollections(self):
        return [Collection(self._name, n) for n in _data()["layers"].get(self._name, {}).get("collections", {})]

    def isVisible(self):
        return _data()["visible"] == self._name


class _DefaultLayer(RenderLayer):
    def __init__(self):
        super().__init__(DEFAULT)

    def createCollection(self, name):
        raise RuntimeError("The default render layer has no collections")

    def getCollections(self):
        return []


def _plug(ob, node, attr):
    """The member's plug for an override written on ``node``: a shape attribute goes on each member's shape."""
    cmds = _cmds()
    shape = cmds.shape_of(ob)
    short = str(node).rsplit("|", 1)[-1]
    on_shape = bpy.data.objects.get(short) is None and any(cmds.shape_of(o) == short for o in _scene().objects)
    return f"{shape}.{attr}" if shape and on_shape else f"{ob.name}.{attr}"


def _apply(layer):
    """Hold the layer's overrides (the values before are kept to put back)."""
    d = _data()
    entry = d["layers"].get(layer)
    if entry is None:
        return
    cmds = _cmds()
    saved = d.setdefault("saved", {})
    # Blender drops hidden objects from the selection (Maya keeps them): remembered, put back by _restore
    d["selected"] = [o.name for o in cmds._selection()]
    for cname, c in entry.get("collections", {}).items():
        members = Selector(layer, cname).members()
        for oname, ov in c.get("overrides", {}).items():
            if ov.get("value") is None:
                continue
            for ob in members:
                plug = _plug(ob, ov["node"], ov["attr"])
                try:
                    cur = cmds.getAttr(plug)
                except Exception:
                    continue
                if plug not in saved:
                    saved[plug] = cur if not isinstance(cur, bool) else int(cur)
                value = ov["value"]
                if ov.get("kind") == "relative" and isinstance(cur, (int, float)):
                    value = saved[plug] + value
                cmds.setAttr(plug, value)
    d["saved"] = saved
    _save(d)


def _restore():
    d = _data()
    cmds = _cmds()
    for plug, v in (d.get("saved") or {}).items():
        try:
            cmds.setAttr(plug, v)
        except Exception:
            pass
    sel = [bpy.data.objects.get(n) for n in d.get("selected") or []]
    sel = [o for o in sel if o is not None and o.visible_get()]
    if sel and not any(o.select_get() for o in sel):
        for o in sel:
            o.select_set(True)
    d["saved"], d["selected"] = {}, []
    _save(d)


class RenderSetup:
    def createRenderLayer(self, name):
        scene = _scene()
        name = str(name)
        d = _data()
        if name in d["layers"] or name == DEFAULT:
            raise RuntimeError(f"A render layer named '{name}' already exists")
        if scene.view_layers.get(name) is None:
            scene.view_layers.new(name)
        d["layers"][name] = {"collections": {}}
        _save(d)
        return RenderLayer(name)

    def getRenderLayers(self):
        return [RenderLayer(n) for n in _data()["layers"]]

    def getRenderLayer(self, name):
        if name == DEFAULT:
            return _DefaultLayer()
        if name not in _data()["layers"]:
            raise RuntimeError(f"No render layer named '{name}'")
        return RenderLayer(name)

    def getDefaultRenderLayer(self):
        return _DefaultLayer()

    def getVisibleRenderLayer(self):
        return self.getRenderLayer(_data()["visible"])

    def switchToLayer(self, layer):
        name = layer.name() if isinstance(layer, RenderLayer) else str(layer)
        if name != DEFAULT and name not in _data()["layers"]:
            raise RuntimeError(f"No render layer named '{name}'")
        cmds = _cmds()
        if _data()["visible"] == DEFAULT:
            d = _data()
            d["default_selected"] = [o.name for o in cmds._selection()]
            _save(d)
        _restore()
        d = _data()
        d["visible"] = name
        _save(d)
        scene = _scene()
        vl = scene.view_layers[0] if name == DEFAULT else scene.view_layers.get(name)
        win = bpy.context.window
        if win is not None and vl is not None:
            win.view_layer = vl
        if name != DEFAULT:
            _apply(name)
        else:
            # Blender drops objects hidden by an override from the selection; Maya's selection stays
            sel = [bpy.data.objects.get(n) for n in _data().get("default_selected") or []]
            sel = [o for o in sel if o is not None]
            if sel and not cmds._selection():
                cmds._select_only(sel)

    def clearAll(self):
        self.switchToLayer(DEFAULT)
        scene = _scene()
        for n in list(_data()["layers"]):
            vl = scene.view_layers.get(n)
            if vl is not None and len(scene.view_layers) > 1:
                scene.view_layers.remove(vl)
        _save({"layers": {}, "visible": DEFAULT})


def instance():
    return RenderSetup()
