# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: shape attributes that live on the Blender data (``getAttr cameraShape1.focalLength``,
``setAttr locatorShape1.localScale 2 2 2``). Reached through the shape's or the transform's name, like Maya.

Camera (``bpy.types.Camera``): focalLength = Focal Length (mm), horizontal / verticalFilmAperture = the sensor in
inches, near / farClipPlane = Clip Start / End, orthographic, orthographicWidth = Orthographic Scale, fStop /
focusDistance = the depth of field settings, filmFit = Fit Resolution Gate (``film_fit``), centerOfInterest = a
property of the camera data (Maya's default 5: the kit's tumble doesn't use it), lensSqueezeRatio 1 (Blender has no
anamorphic squeeze: read-only). Locator (``cmds_shim.is_locator``): localPosition = the pivot offset
(``delta_location``, where ``spaceLocator -p`` puts it), localScale = the drawn size (one number in Blender: a
non-uniform scale is refused). Lengths are in Maya units and Maya axes (Y-up display) like every command."""

from . import cmds_shim as _shim

MM_PER_INCH = 25.4
COI_PROP = "allset_center_of_interest"
DEFAULT_COI = 5.0       # Maya's camera centerOfInterest


def _k():
    return _shim.linear_factor()


def _length(get_path, set_path):
    return (lambda d: get_path(d) / _k(), lambda d, v: set_path(d, float(v) * _k()))


def _fit_get(d):
    from ..operators import film_fit
    return film_fit._INDEX.get(film_fit.fit_of(d), 0)


def _fit_set(d, v):
    from ..operators import film_fit
    film_fit.set_fit(d, film_fit._NAMES.get(int(v), 'FILL'))


def _lens_squeeze_set(_d, v):
    if abs(float(v) - 1.0) > 1e-9:
        raise RuntimeError("setAttr: Lens Squeeze Ratio other than 1 is not supported (Blender has no anamorphic "
                           "squeeze)")


def _set_attr(path):
    head, _, prop = path.rpartition(".")

    def set_(d, v):
        setattr(d.path_resolve(head) if head else d, prop, v)
    return set_


def _aim_distance(d):
    """Camera and Aim rigs (operators/create.py ``_aim_rig``): Maya's centerOfInterest is the distance from the camera
    to its aim node (Blender units), None for a camera without one."""
    import bpy
    from ..ui import camera_aim_lines
    for ob in bpy.context.scene.objects:
        if ob.data is d:
            targets = camera_aim_lines.rig_targets(ob)
            aim = next((c.target for c in ob.constraints if c.type == 'TRACK_TO' and c.target in targets), None)
            if aim is not None:
                return (aim.matrix_world.translation - ob.matrix_world.translation).length or None
    return None


# Maya name -> (short name, type, get(camera data), set(camera data, value))
CAMERA = {
    "focalLength": ("fl", "double", lambda d: d.lens, lambda d, v: setattr(d, "lens", float(v))),
    "horizontalFilmAperture": ("hfa", "double", lambda d: d.sensor_width / MM_PER_INCH,
                               lambda d, v: setattr(d, "sensor_width", float(v) * MM_PER_INCH)),
    "verticalFilmAperture": ("vfa", "double", lambda d: d.sensor_height / MM_PER_INCH,
                             lambda d, v: setattr(d, "sensor_height", float(v) * MM_PER_INCH)),
    "nearClipPlane": ("ncp", "doubleLinear", *_length(lambda d: d.clip_start, _set_attr("clip_start"))),
    "farClipPlane": ("fcp", "doubleLinear", *_length(lambda d: d.clip_end, _set_attr("clip_end"))),
    "orthographic": ("o", "bool", lambda d: d.type == 'ORTHO',
                     lambda d, v: setattr(d, "type", 'ORTHO' if v else 'PERSP')),
    "orthographicWidth": ("ow", "doubleLinear", *_length(lambda d: d.ortho_scale, _set_attr("ortho_scale"))),
    "centerOfInterest": ("coi", "doubleLinear",
                         *_length(lambda d: _aim_distance(d) or d.get(COI_PROP, DEFAULT_COI * _k()),
                                  lambda d, v: d.__setitem__(COI_PROP, v))),
    "lensSqueezeRatio": ("lsr", "double", lambda d: 1.0, _lens_squeeze_set),
    "fStop": ("fs", "double", lambda d: d.dof.aperture_fstop, lambda d, v: setattr(d.dof, "aperture_fstop", float(v))),
    "focusDistance": ("fd", "doubleLinear", *_length(lambda d: d.dof.focus_distance,
                                                     _set_attr("dof.focus_distance"))),
    "filmFit": ("ff", "enum", _fit_get, _fit_set),
}
_CAMERA_SHORT = {v[0]: k for k, v in CAMERA.items()}

LOCATOR = {"localPosition": "lp", "localScale": "ls"}
_LOCATOR_SHORT = {v: k for k, v in LOCATOR.items()}
_LOCATOR_AXES = {"localPositionX": ("localPosition", 0), "localPositionY": ("localPosition", 1),
                 "localPositionZ": ("localPosition", 2), "localScaleX": ("localScale", 0),
                 "localScaleY": ("localScale", 1), "localScaleZ": ("localScale", 2),
                 "lpx": ("localPosition", 0), "lpy": ("localPosition", 1), "lpz": ("localPosition", 2),
                 "lsx": ("localScale", 0), "lsy": ("localScale", 1), "lsz": ("localScale", 2)}


def _locator_get(ob, name):
    if name == "localPosition":
        return tuple(_shim._from_bu(x) for x in _shim.to_maya(ob.delta_location))
    s = ob.empty_display_size / _k()
    return (s, s, s)


def _locator_set(ob, name, values):
    if name == "localPosition":
        ob.delta_location = _shim.from_maya([_shim._to_bu(float(x)) for x in values])
        return
    if max(values) - min(values) > 1e-9:
        raise RuntimeError("setAttr: a locator's localScale is one size in Blender (an Empty's display size): give "
                           "the same value for X, Y and Z")
    ob.empty_display_size = float(values[0]) * _k()


def get(ob, name, typ=False):
    """Maya value of shape attribute ``name`` of ``ob`` (``typ``: its type name), or None (not a shape attribute)."""
    if ob.type == 'CAMERA':
        name = _CAMERA_SHORT.get(name, name)
        spec = CAMERA.get(name)
        if spec is None:
            return None
        return spec[1] if typ else spec[2](ob.data)
    if _shim.is_locator(ob):
        if name in _LOCATOR_AXES:
            long, i = _LOCATOR_AXES[name]
            return "double" if typ else _locator_get(ob, long)[i]
        name = _LOCATOR_SHORT.get(name, name)
        if name in LOCATOR:
            return "double3" if typ else [_locator_get(ob, name)]
    return None


def set_(ob, name, values):
    """Set shape attribute ``name`` of ``ob`` to ``values`` (a flat list); False when it isn't one."""
    if ob.type == 'CAMERA':
        name = _CAMERA_SHORT.get(name, name)
        spec = CAMERA.get(name)
        if spec is None:
            return False
        if len(values) != 1:
            raise ValueError(f"setAttr {ob.name}.{name}: expected 1 value, got {len(values)}")
        spec[3](ob.data, values[0])
        return True
    if _shim.is_locator(ob):
        if name in _LOCATOR_AXES:
            long, i = _LOCATOR_AXES[name]
            if len(values) != 1:
                raise ValueError(f"setAttr {ob.name}.{name}: expected 1 value, got {len(values)}")
            cur = list(_locator_get(ob, long))
            cur[i] = float(values[0])
            _locator_set(ob, long, cur)
            return True
        name = _LOCATOR_SHORT.get(name, name)
        if name in LOCATOR:
            if len(values) != 3:
                raise ValueError(f"setAttr {ob.name}.{name}: expected 3 values, got {len(values)}")
            _locator_set(ob, name, [float(x) for x in values])
            return True
    return False


def names(ob):
    """The shape attribute names ``ob`` has (long names)."""
    if ob.type == 'CAMERA':
        return list(CAMERA)
    if _shim.is_locator(ob):
        return list(LOCATOR)
    return []


__all__ = ["get", "set_", "names", "CAMERA", "LOCATOR", "COI_PROP", "DEFAULT_COI"]
