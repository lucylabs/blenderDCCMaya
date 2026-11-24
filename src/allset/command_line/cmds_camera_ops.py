# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: ``camera -q`` / ``camera -e`` on an existing camera (the shape attributes of
``cmds_shape_attrs.CAMERA``, plus Maya's derived aspectRatio / horizontalFieldOfView / verticalFieldOfView), and
``setKeyframe`` on camera shape attributes (``setKeyframe cameraShape1 -at focalLength``: a key on the Blender camera
data's property, e.g. Focal Length = ``lens``). Loaded by cmds_shim.py after the other modules (wraps their
``camera`` / ``setKeyframe``)."""

import math

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from . import cmds_shape_attrs as _sa

# Maya camera shape attribute -> (Blender camera data path, data value per Maya value) for keys; lengths are scaled
# by the scene's Maya unit, film apertures are inches (Blender: mm)
_KEY_PATHS = {
    "focalLength": ("lens", lambda v: v),
    "horizontalFilmAperture": ("sensor_width", lambda v: v * _sa.MM_PER_INCH),
    "verticalFilmAperture": ("sensor_height", lambda v: v * _sa.MM_PER_INCH),
    "nearClipPlane": ("clip_start", lambda v: v * _shim.linear_factor()),
    "farClipPlane": ("clip_end", lambda v: v * _shim.linear_factor()),
    "orthographicWidth": ("ortho_scale", lambda v: v * _shim.linear_factor()),
    "fStop": ("dof.aperture_fstop", lambda v: v),
    "focusDistance": ("dof.focus_distance", lambda v: v * _shim.linear_factor()),
}
_SHORT = {spec[0]: long for long, spec in _sa.CAMERA.items()}
_DERIVED = {"aspectRatio": "ar", "horizontalFieldOfView": "hfv", "verticalFieldOfView": "vfv"}


def _camera_object(name):
    ob = _shim._object(str(name))
    if ob.type != 'CAMERA':
        raise RuntimeError(f"camera: {name} is not a camera")
    return ob


def _derived(d, long):
    hfa, vfa = d.sensor_width / _sa.MM_PER_INCH, d.sensor_height / _sa.MM_PER_INCH
    if long == "aspectRatio":
        return hfa / vfa if vfa else 0.0
    film = hfa if long == "horizontalFieldOfView" else vfa
    return math.degrees(2.0 * math.atan(film * _sa.MM_PER_INCH / (2.0 * d.lens)))


def camera_query_edit(names, kwargs, query, edit):
    """``camera -q -fl cameraShape1`` (the value) / ``camera -e -fl 50 camera1``."""
    if len(names) != 1:
        raise RuntimeError("camera: one camera is needed with -query / -edit")
    ob = _camera_object(names[0])
    flags = {}
    for key, value in kwargs.items():
        long = _SHORT.get(key, key)
        long = next((k for k, s in _DERIVED.items() if s == key), long)
        if long not in _sa.CAMERA and long not in _DERIVED:
            raise TypeError(f"camera: Invalid flag '{key}'")
        flags[long] = value
    if query:
        if len(flags) != 1:
            raise RuntimeError("camera -query: give one flag")
        long = next(iter(flags))
        if long in _DERIVED:
            return _derived(ob.data, long)
        return _sa.get(ob, long)
    for long, value in flags.items():
        if long in _DERIVED:
            raise RuntimeError(f"camera -edit: -{long} is computed from the film back and focal length")
        _sa.set_(ob, long, [value])
    return None


def _wrap_camera(old):
    def camera(*args, **kwargs):
        kw = dict(kwargs)
        query = kw.pop("query", False) or kw.pop("q", False)
        edit = kw.pop("edit", False) or kw.pop("e", False)
        if query or edit:
            return camera_query_edit(list(_flatten(args)), kw, query, edit)
        return old(*args, **kwargs)
    camera.__name__, camera.__doc__, camera.__wrapped__ = "camera", old.__doc__, old
    return camera


# --- setKeyframe on camera shape attributes -------------------------------------------------------------------------

def _camera_key_targets(args, at):
    """[(object, [Maya attrs])] when every named node is a camera and every -at a keyable camera shape attribute; else
    None (the other setKeyframe handles it)."""
    if at is None:
        return None
    attrs = [at] if isinstance(at, str) else list(at)
    attrs = [_SHORT.get(a, a) for a in attrs]
    if not attrs or any(a not in _KEY_PATHS for a in attrs):
        return None
    names = list(_flatten(args))
    obs = [_shim._object(str(n)) for n in names] if names else _shim._selection()
    if not obs or any(o.type != 'CAMERA' for o in obs):
        return None
    return [(o, attrs) for o in obs]


def _wrap_set_keyframe(old):
    def setKeyframe(*args, **kwargs):
        at = kwargs.get("attribute", kwargs.get("at"))
        targets = _camera_key_targets(args, at)
        if targets is None:
            return old(*args, **kwargs)
        from . import cmds_anim
        f = _Flags("setKeyframe", kwargs)
        f.get("attribute", "at")
        t = f.get("time", "t")
        v = f.get("value", "v")
        f.get("breakdown", "bd", False)
        f.get("shape", "s", True)
        f.get("inTangentType", "itt")
        f.get("outTangentType", "ott")
        f.done()
        scene = bpy.context.scene
        times = cmds_anim._times(t) or [scene.frame_current + scene.frame_subframe]
        count = 0
        for ob, attrs in targets:
            d = ob.data
            for a in attrs:
                path, conv = _KEY_PATHS[a]
                head, _dot, prop = path.rpartition(".")
                owner = d.path_resolve(head) if head else d
                for frame in times:
                    if v is not None:
                        setattr(owner, prop, conv(float(v)))
                    d.keyframe_insert(path, frame=frame)
                    count += 1
        scene.frame_set(scene.frame_current)
        return count
    setKeyframe.__name__, setKeyframe.__doc__, setKeyframe.__wrapped__ = "setKeyframe", old.__doc__, old
    return setKeyframe


def _extend_shim():
    _shim.camera = _wrap_camera(_shim.camera)
    _shim.setKeyframe = _wrap_set_keyframe(_shim.setKeyframe)


__all__ = []
