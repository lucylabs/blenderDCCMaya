# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Maya's Render Settings nodes ``defaultRenderGlobals`` and ``defaultResolution`` (Issue
#101, #123, #345).

- ``defaultResolution`` width / height / pixelAspect are the scene's render resolution (``render.resolution_x`` /
  ``_y`` at 100 %, ``pixel_aspect_x / _y``); deviceAspectRatio is width / height x pixelAspect until set (Maya's
  setAttr width doesn't recompute it), lockDeviceAspectRatio and dotsPerInch are kept.
- ``defaultRenderGlobals`` startFrame / endFrame / byFrameStep / animation are the render frame range Maya keeps
  apart from the playback range (stored on the scene); imageFormat (Maya's codes: 32 PNG, 8 JPEG, 3 TIFF, 19 Targa,
  20 BMP, 51 + imfPluginKey "exr" OpenEXR) sets ``image_settings.file_format``; currentRenderer is the render engine
  under Maya's names (Cycles = arnold, EEVEE = mayaHardware2, Workbench = mayaHardware); setting it switches the
  engine. mayapy without Arnold reports mayaSoftware, which has no Blender counterpart (Cycles is used).
- ``new_scene`` gives a new Maya scene Maya's Render Settings (960 x 540, frames 1-10, PNG).

Values are scene custom properties (``STORE``) when Blender has no setting for them. The shim modules are imported
lazily: ``operators/option_windows.apply_new_scene`` loads this module on its own."""

import bpy

STORE = "allset_render_globals"        # scene: {attribute: value} of the Render Settings without a Blender setting
NODES = {"defaultRenderGlobals": "renderGlobals", "defaultResolution": "resolution"}

# name -> (kind, default); "*" = mapped to Blender (``_get`` / ``_set``)
_GLOBALS = {
    "startFrame": ("float", 1.0), "endFrame": ("float", 10.0), "byFrameStep": ("float", 1.0),
    "byExtension": ("long", 1), "startExtension": ("float", 1.0), "animation": ("bool", False),
    "imageFormat": ("long", 32), "imfPluginKey": ("string", ""), "extensionPadding": ("long", 4),
    "outFormatControl": ("long", 0), "putFrameBeforeExt": ("bool", False), "periodInExt": ("long", 1),
    "imageFilePrefix": ("string", ""), "currentRenderer": ("string", "*"), "modifyExtension": ("bool", False),
    "animationRange": ("long", 1), "skipExistingFrames": ("bool", False), "enableDefaultLight": ("bool", True),
    "outFormatExt": ("string", ""), "useFrameExt": ("bool", False), "useMayaFileName": ("bool", True),
}
_RESOLUTION = {
    "width": ("long", "*"), "height": ("long", "*"), "pixelAspect": ("float", "*"),
    "deviceAspectRatio": ("float", "*"), "lockDeviceAspectRatio": ("bool", False), "dotsPerInch": ("float", 72.0),
    "aspectLock": ("bool", False), "pixelDensityUnits": ("long", 0), "imageSizeUnits": ("long", 0),
}
_SHORT = {"defaultRenderGlobals": {"fs": "startFrame", "ef": "endFrame", "bfs": "byFrameStep", "an": "animation",
                                   "imfkey": "imfPluginKey", "ep": "extensionPadding", "ofc": "outFormatControl",
                                   "pff": "putFrameBeforeExt", "pram": "periodInExt", "ifp": "imageFilePrefix",
                                   "ren": "currentRenderer", "if": "imageFormat"},
          "defaultResolution": {"w": "width", "h": "height", "pa": "pixelAspect", "dar": "deviceAspectRatio",
                                "ldar": "lockDeviceAspectRatio", "dpi": "dotsPerInch", "al": "aspectLock"}}

# Maya imageFormat -> Blender file format
IMAGE_FORMATS = {32: 'PNG', 8: 'JPEG', 3: 'TIFF', 4: 'TIFF', 19: 'TARGA', 20: 'BMP', 11: 'CINEON', 7: 'PNG'}
_EXR = 51
RENDERERS = {'CYCLES': "arnold", 'BLENDER_EEVEE': "mayaHardware2", 'BLENDER_EEVEE_NEXT': "mayaHardware2",
             'BLENDER_WORKBENCH': "mayaHardware"}
_ENGINES = {"arnold": 'CYCLES', "mayaSoftware": 'CYCLES', "mayaHardware2": 'BLENDER_EEVEE',
            "mayaHardware": 'BLENDER_WORKBENCH', "mayaVector": 'BLENDER_WORKBENCH'}


def _table(node):
    return _GLOBALS if node == "defaultRenderGlobals" else _RESOLUTION


def _scene():
    return bpy.context.scene


def _store(scene):
    raw = scene.get(STORE)
    return raw.to_dict() if raw is not None and hasattr(raw, "to_dict") else dict(raw or {})


def _put(scene, key, value):
    data = _store(scene)
    data[key] = value
    scene[STORE] = data


def _engine_name(scene):
    eng = scene.render.engine
    if eng == 'BLENDER_EEVEE' or eng.startswith('BLENDER_EEVEE'):
        return "mayaHardware2"
    return RENDERERS.get(eng, eng)


def _get(node, name):
    scene = _scene()
    r = scene.render
    kind, default = _table(node)[name]
    store = _store(scene)
    key = f"{node}.{name}"
    if node == "defaultResolution":
        if name == "width":
            return int(r.resolution_x)
        if name == "height":
            return int(r.resolution_y)
        if name == "pixelAspect":
            return float(r.pixel_aspect_x / max(r.pixel_aspect_y, 1e-9))
        if name == "deviceAspectRatio":
            if key in store:
                return float(store[key])
            return float(r.resolution_x * r.pixel_aspect_x) / max(r.resolution_y * r.pixel_aspect_y, 1e-9)
    elif name == "currentRenderer":
        stored = store.get(key)
        if stored is not None and _ENGINES.get(stored) == _ENGINES.get(_engine_name(scene), r.engine):
            return str(stored)
        return _engine_name(scene)
    value = store.get(key, default)
    if kind == "bool":
        return bool(value)
    if kind == "long":
        return int(value)
    if kind == "float":
        return float(value)
    return str(value) if value else None if name in ("imageFilePrefix",) else ""


def _set(node, name, values):
    scene = _scene()
    r = scene.render
    kind, _default = _table(node)[name]
    from .cmds_shim import _flatten
    vals = list(_flatten(values))
    if len(vals) != 1:
        raise RuntimeError(f"setAttr: {node}.{name} takes one value")
    v = vals[0]
    key = f"{node}.{name}"
    if node == "defaultResolution":
        if name in ("width", "height"):
            n = max(1, int(v))
            r.resolution_percentage = 100
            if name == "width":
                r.resolution_x = n
            else:
                r.resolution_y = n
            return
        if name == "pixelAspect":
            r.pixel_aspect_x, r.pixel_aspect_y = max(float(v), 1e-3), 1.0
            return
    if name == "currentRenderer":
        engine = _ENGINES.get(str(v))
        if engine is not None:
            try:
                r.engine = engine
            except TypeError:
                r.engine = 'BLENDER_EEVEE_NEXT' if engine == 'BLENDER_EEVEE' else engine
        _put(scene, key, str(v))
        return
    value = bool(v) if kind == "bool" else int(v) if kind == "long" else float(v) if kind == "float" else str(v)
    _put(scene, key, value)
    if node == "defaultRenderGlobals" and name in ("imageFormat", "imfPluginKey"):
        _apply_format(scene)


def _apply_format(scene):
    code = _get("defaultRenderGlobals", "imageFormat")
    key = _get("defaultRenderGlobals", "imfPluginKey") or ""
    fmt = 'OPEN_EXR' if code == _EXR and key.lower() in ("exr", "") else IMAGE_FORMATS.get(code)
    if fmt is not None:
        try:
            scene.render.image_settings.file_format = fmt
        except TypeError:
            pass


def new_scene(scene):
    """Maya's new-scene Render Settings: 960 x 540 at 100 %, square pixels, frames 1-10, PNG."""
    r = scene.render
    r.resolution_x, r.resolution_y, r.resolution_percentage = 960, 540, 100
    r.pixel_aspect_x = r.pixel_aspect_y = 1.0
    if STORE in scene:
        del scene[STORE]
    try:
        r.image_settings.file_format = 'PNG'
    except TypeError:
        pass


def _split(text):
    node, _dot, attr = str(text).rsplit("|", 1)[-1].partition(".")
    if node not in NODES or not attr:
        return None
    attr = _SHORT[node].get(attr, attr)
    return node, attr


def _wrap_get(old):
    def getAttr(attr, **kwargs):
        found = _split(attr)
        if found is None:
            return old(attr, **kwargs)
        node, name = found
        if name not in _table(node):
            raise ValueError(f"No attribute '{name}' on {node}")
        if kwargs.get("type") or kwargs.get("typ"):
            return _table(node)[name][0]
        return _get(node, name)
    return getAttr


def _wrap_set(old):
    def setAttr(attr, *values, **kwargs):
        found = _split(attr)
        if found is None:
            return old(attr, *values, **kwargs)
        node, name = found
        if name not in _table(node):
            raise ValueError(f"No attribute '{name}' on {node}")
        if values:
            _set(node, name, values)
        return None
    return setAttr


def _wrap_list_attr(old):
    from .cmds_shim import _flatten

    def listAttr(*args, **kwargs):
        names = [str(n) for n in _flatten(args)]
        if names and all(n in NODES for n in names):
            return [a for n in names for a in _table(n)]
        return old(*args, **kwargs)
    return listAttr


def _extend_shim():
    from . import cmds_shim as _shim, cmds_nodes as _nodes      # (no top-level import: apply_new_scene loads this)
    _nodes.DEFAULT_NODES.update(NODES)
    for name, wrap in (("getAttr", _wrap_get), ("setAttr", _wrap_set), ("listAttr", _wrap_list_attr)):
        old = getattr(_shim, name)
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = []
