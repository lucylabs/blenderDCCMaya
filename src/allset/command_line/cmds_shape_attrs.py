# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: shape attributes that live on the Blender data (``getAttr cameraShape1.focalLength``,
``setAttr locatorShape1.localScale 2 2 2``). Reached through the shape's or the transform's name, like Maya.

Camera (``bpy.types.Camera``): focalLength = Focal Length (mm), horizontal / verticalFilmAperture = the sensor in
inches, near / farClipPlane = Clip Start / End, orthographic, orthographicWidth = Orthographic Scale, fStop /
focusDistance = the depth of field settings, filmFit = Fit Resolution Gate (``film_fit``), centerOfInterest = a
property of the camera data (Maya's default 5: the kit's tumble doesn't use it), lensSqueezeRatio 1 (Blender has no
anamorphic squeeze: read-only). Locator (``cmds_shim.is_locator``): localPosition = the pivot offset
(``delta_location``, where ``spaceLocator -p`` puts it), localScale = the drawn size (one number in Blender: a
non-uniform scale is refused). Camera renderable = Render Settings' Renderable Camera (the scene camera). Image plane
(an image empty, ``cmds_shim.is_image_plane``): width / height (the empty's display size; the image keeps its ratio),
imageName, alphaGain, displayMode (0 None, 3 RGBA). Lengths are in Maya units and Maya axes (Y-up display) like every
command."""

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


RENDERABLE_PROP = "allset_renderable"


def _camera_objects(d):
    import bpy
    return [o for o in bpy.context.scene.objects if o.data is d]


def _renderable_get(d):
    """Maya renderable: set with setAttr (kept on the camera), else whether the scene renders through it (persp at
    startup)."""
    import bpy
    if RENDERABLE_PROP in d:
        return bool(d[RENDERABLE_PROP])
    cam = bpy.context.scene.camera
    return cam is not None and cam.data is d


def _renderable_set(d, v):
    """Render Settings > Renderable Camera: Blender renders one camera (the scene camera); a camera made renderable
    becomes it, one made non-renderable hands it to another renderable camera."""
    import bpy
    d[RENDERABLE_PROP] = bool(v)
    scene = bpy.context.scene
    obs = _camera_objects(d)
    if v and obs:
        scene.camera = obs[0]
    elif not v and scene.camera is not None and scene.camera.data is d:
        other = next((o for o in scene.objects if o.type == 'CAMERA' and o.data is not d
                      and o.data.get(RENDERABLE_PROP)), None)
        if other is not None:
            scene.camera = other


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
    "renderable": ("rnd", "bool", _renderable_get, _renderable_set),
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
        from .. import maya_pivots
        if maya_pivots.has_model(ob):         # separate pivots: the model keeps it (0 when none was set)
            return tuple(_shim._from_bu(x) for x in (maya_pivots.local_position(ob) or (0.0, 0.0, 0.0)))
        return tuple(_shim._from_bu(x) for x in _shim.to_maya(ob.delta_location))
    s = ob.empty_display_size / _k()
    return (s, s, s)


def _locator_set(ob, name, values):
    if name == "localPosition":
        from .. import maya_pivots
        if maya_pivots.has_model(ob):
            maya_pivots.set_local_position(ob, [_shim._to_bu(float(x)) for x in values])
            return
        ob.delta_location = _shim.from_maya([_shim._to_bu(float(x)) for x in values])
        return
    if max(values) - min(values) > 1e-9:
        raise RuntimeError("setAttr: a locator's localScale is one size in Blender (an Empty's display size): give "
                           "the same value for X, Y and Z")
    ob.empty_display_size = float(values[0]) * _k()


def _image_aspect(ob):
    img = ob.data
    if img is not None and img.size[0] and img.size[1]:
        return img.size[0] / img.size[1]
    return 1.0


def _plane_width(ob):
    """An image empty draws its larger side at its display size (the other follows the image)."""
    a = _image_aspect(ob)
    s = ob.empty_display_size / _k()
    return s if a >= 1.0 else s * a


def _plane_height(ob):
    a = _image_aspect(ob)
    s = ob.empty_display_size / _k()
    return s / a if a >= 1.0 else s


def _set_plane_width(ob, v):
    """Maintain Ratio (Maya's default): the height follows the image."""
    a = _image_aspect(ob)
    ob.empty_display_size = float(v) * _k() * (1.0 if a >= 1.0 else 1.0 / a)


def _set_plane_height(ob, v):
    a = _image_aspect(ob)
    ob.empty_display_size = float(v) * _k() * (a if a >= 1.0 else 1.0)


def _image_name(ob):
    import bpy
    return bpy.path.abspath(ob.data.filepath) if ob.data is not None else ""


def set_image(ob, path):
    """imageName: the image (or movie) the plane shows ("" clears it)."""
    import bpy
    if not path:
        ob.data = None
        return
    try:
        ob.data = bpy.data.images.load(str(path), check_existing=True)
    except RuntimeError as err:
        raise RuntimeError(f"imagePlane: cannot read {path}: {err}") from None


def _alpha_gain(ob):
    from ..operators import image_plane
    return image_plane._alpha_get(ob)


def _set_alpha_gain(ob, v):
    from ..operators import image_plane
    image_plane._alpha_set(ob, min(max(float(v), 0.0), 1.0))


def _display_mode(ob):
    from ..operators import image_plane
    return 0 if ob.get(image_plane.NONE_MARK) else 3      # None / RGBA


def _set_display_mode(ob, v):
    from ..operators import image_plane
    image_plane._display_set(ob, 0 if int(v) == 0 else 1)


# imagePlaneShape: Maya name -> (short name, type, get(object), set(object, value)); a free image plane is 10 x 10
IMAGE_PLANE = {
    "width": ("w", "double", _plane_width, _set_plane_width),
    "height": ("h", "double", _plane_height, _set_plane_height),
    "imageName": ("imn", "string", _image_name, set_image),
    "alphaGain": ("ag", "double", _alpha_gain, _set_alpha_gain),
    "displayMode": ("dm", "enum", _display_mode, _set_display_mode),
}
_IMAGE_PLANE_SHORT = {v[0]: k for k, v in IMAGE_PLANE.items()}


def get(ob, name, typ=False):
    """Maya value of shape attribute ``name`` of ``ob`` (``typ``: its type name), or None (not a shape attribute)."""
    if ob.type == 'CAMERA':
        name = _CAMERA_SHORT.get(name, name)
        spec = CAMERA.get(name)
        if spec is None:
            return None
        return spec[1] if typ else spec[2](ob.data)
    if _shim.is_image_plane(ob):
        spec = IMAGE_PLANE.get(_IMAGE_PLANE_SHORT.get(name, name))
        if spec is None:
            return None
        return spec[1] if typ else spec[2](ob)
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
    if _shim.is_image_plane(ob):
        name = _IMAGE_PLANE_SHORT.get(name, name)
        spec = IMAGE_PLANE.get(name)
        if spec is None:
            return False
        if len(values) != 1:
            raise ValueError(f"setAttr {ob.name}.{name}: expected 1 value, got {len(values)}")
        spec[3](ob, values[0])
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
    if _shim.is_image_plane(ob):
        return list(IMAGE_PLANE)
    if _shim.is_locator(ob):
        return list(LOCATOR)
    return []


__all__ = ["get", "set_", "names", "set_image", "CAMERA", "LOCATOR", "IMAGE_PLANE", "COI_PROP", "DEFAULT_COI",
           "RENDERABLE_PROP"]
