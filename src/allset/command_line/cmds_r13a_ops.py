# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 13a (parity scenarios 2014-2350; values from GUI Maya 2027.3):

- Display > Hide / Show: Deformers/Sculpt Objects (the sculpt spheres; the stretch origins stay), Deformers/Wrap
  Influences (the wraps' driver meshes; their hidden bases stay), Deformers/Smooth Skin Influences (Maya leaves the
  joints alone: parity 2249 / 2250; the kit's skin influences are joints only, so nothing changes), Texture
  Placements (place3dTexture), Construction Planes (sketchPlane), Controllers (objects tagged by ``controller``),
  Fluids and Follicles: ``hide`` / ``showHidden`` on those objects (HideSculptObjects ... ShowFollicles). Like
  ``hide``, hidden objects leave the selection (GUI Maya: ``ls -sl`` is empty after them, parity 2245 ff.).
- ``plane`` (a sketch plane: ``-name``, ``-position``, ``-rotation``; Maya's default transform scale 0.5 0.5 1),
  selected like Maya's.
- Playback > Select Next Key / Select Previous Key (SelectNextKey / SelectPreviousKey): from the last selected key
  of the selection's curves (Blender keeps no key selection order: the latest selected key, i.e. the last one set;
  else the current time) to the next / previous key, wrapping round at the ends like GUI Maya (parity 2263: from
  the last key Select Next Key goes to the first), that key selected and the time moved to it.
- Display > Heads Up Display > Animation Details, Caps Lock, Evaluation, HIK Details, Material Loading Details,
  Particle Count, Symmetry, Viewport Renderer: the toggles flip their HUD optionVar (session only, cmds_r12b_ops).
- Deform > Hide Intermediate Objects with the deformed object (not its displayed ``<shape>Orig``) selected: Maya
  2027 leaves the displayed intermediate shape as it is (intermediateObject stays 0, parity 2014); with the Orig
  selected the kit hides it as before.
- Trax ``clip -paste`` after ``clip -copy -name <clip>``: Maya 2027 schedules no new clip (``clipSchedule -q``
  still lists only the original, GUI and mayapy alike, parity 2043); a copy of the Trax selection pastes as before.

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["HideIntermediateObjects", "clip"]
_HIDE_SHOW = ["HideSculptObjects", "ShowSculptObjects", "HideWrapInfluences", "ShowWrapInfluences",
              "HideSmoothSkinInfluences", "ShowSmoothSkinInfluences", "HideTexturePlacements",
              "ShowTexturePlacements", "HidePlanes", "ShowPlanes", "HideControllers", "ShowControllers",
              "HideFluids", "ShowFluids", "HideFollicles", "ShowFollicles"]
_HUD = {"ToggleAnimationDetails": "animationDetailsVisibility", "ToggleCapsLockDisplay": "capsLockVisibility",
        "ToggleEvaluationManagerVisibility": "evaluationVisibility", "ToggleHikDetails": "hikDetailsVisibility",
        "ToggleMaterialLoadingDetailsVisibility": "materialLoadingDetailsVisibility",
        "ToggleParticleCount": "particleCountVisibility", "ToggleSymmetryDisplay": "symmetryVisibility",
        "ToggleViewportRenderer": "viewportRendererVisibility"}
__all__ = _WRAPPED + _HIDE_SHOW + list(_HUD) + ["plane", "SelectNextKey", "SelectPreviousKey"]
MEL_PROCS = ()

_BASE = {}
_NAMED_COPY = [False]      # the last clip -copy named its clips (-name)


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


# --- Display > Hide / Show by type ------------------------------------------------------------------------------------

def _sculptors():
    return [o for o in bpy.context.scene.objects if o.get("allset_shape_type") == "implicitSphere"]


def _wrap_influences():
    from ..operators import maya_deform_nodes as mdn
    out = []
    for ob in bpy.context.scene.objects:
        for md in getattr(ob, "modifiers", ()):
            if mdn.kind_of(md) != "wrap":
                continue
            drv = mdn.get(md, "Driver")
            if isinstance(drv, bpy.types.Object) and drv not in out:
                out.append(drv)
    return out


def _skin_influences():
    return []            # joints only in the kit: Maya's Hide / Show Smooth Skin Influences leaves joints alone


def _placements():
    return [o for o in bpy.context.scene.objects if o.get("allset_node_type") == "place3dTexture"]


def _shapes(kind):
    return [o for o in bpy.context.scene.objects if o.get("allset_shape_type") == kind and o.data is None]


def _controllers():
    from ..operators.joint_pick_walk import CONTROLLER
    return [o for o in bpy.context.scene.objects if o.get(CONTROLLER)]


_KINDS = {"SculptObjects": _sculptors, "WrapInfluences": _wrap_influences,
          "SmoothSkinInfluences": _skin_influences, "TexturePlacements": _placements,
          "Planes": lambda: _shapes("sketchPlane"), "Controllers": _controllers,
          "Fluids": lambda: _shapes("fluidShape"), "Follicles": lambda: _shapes("follicle")}


def _hide_show(cmd, args, kwargs):
    _runtime(cmd, args, kwargs)
    names = [o.name for o in _KINDS[cmd[4:]]()]
    if names:
        (_shim.hide if cmd.startswith("Hide") else _shim.showHidden)(*names)
    return None


def HideSculptObjects(*args, **kwargs):
    """Display > Hide > Hide Deformers > Sculpt Objects."""
    return _hide_show("HideSculptObjects", args, kwargs)


def ShowSculptObjects(*args, **kwargs):
    """Display > Show > Show Deformers > Sculpt Objects."""
    return _hide_show("ShowSculptObjects", args, kwargs)


def HideWrapInfluences(*args, **kwargs):
    """Display > Hide > Hide Deformers > Wrap Influences."""
    return _hide_show("HideWrapInfluences", args, kwargs)


def ShowWrapInfluences(*args, **kwargs):
    """Display > Show > Show Deformers > Wrap Influences."""
    return _hide_show("ShowWrapInfluences", args, kwargs)


def HideSmoothSkinInfluences(*args, **kwargs):
    """Display > Hide > Hide Deformers > Smooth Skin Influences."""
    return _hide_show("HideSmoothSkinInfluences", args, kwargs)


def ShowSmoothSkinInfluences(*args, **kwargs):
    """Display > Show > Show Deformers > Smooth Skin Influences."""
    return _hide_show("ShowSmoothSkinInfluences", args, kwargs)


def HideTexturePlacements(*args, **kwargs):
    """Display > Hide > Texture Placements."""
    return _hide_show("HideTexturePlacements", args, kwargs)


def ShowTexturePlacements(*args, **kwargs):
    """Display > Show > Texture Placements."""
    return _hide_show("ShowTexturePlacements", args, kwargs)


def HidePlanes(*args, **kwargs):
    """Display > Hide > Construction Planes."""
    return _hide_show("HidePlanes", args, kwargs)


def ShowPlanes(*args, **kwargs):
    """Display > Show > Construction Planes."""
    return _hide_show("ShowPlanes", args, kwargs)


def HideControllers(*args, **kwargs):
    """Display > Hide > Hide Controllers."""
    return _hide_show("HideControllers", args, kwargs)


def ShowControllers(*args, **kwargs):
    """Display > Show > Show Controllers."""
    return _hide_show("ShowControllers", args, kwargs)


def HideFluids(*args, **kwargs):
    """Display > Hide > Fluids."""
    return _hide_show("HideFluids", args, kwargs)


def ShowFluids(*args, **kwargs):
    """Display > Show > Fluids."""
    return _hide_show("ShowFluids", args, kwargs)


def HideFollicles(*args, **kwargs):
    """Display > Hide > Follicles."""
    return _hide_show("HideFollicles", args, kwargs)


def ShowFollicles(*args, **kwargs):
    """Display > Show > Follicles."""
    return _hide_show("ShowFollicles", args, kwargs)


# --- plane ------------------------------------------------------------------------------------------------------------

PLANE_SCALE = (0.5, 0.5, 1.0)      # Maya 2027 ``plane`` with no size: transform scale 0.5 0.5 1 (parity 2253)


def plane(*args, **kwargs):
    """``plane`` (a construction / sketch plane): ``-name``, ``-position`` x y z, ``-rotation`` x y z (degrees).
    Returns the transform's name; the plane is selected."""
    from .cmds_r11b_ops import _empty
    f = _Flags("plane", kwargs)
    name = f.get("name", "n")
    pos = f.get("position", "p")
    rot = f.get("rotation", "r")
    f.done()
    if list(_flatten(args)):
        raise TypeError("plane takes no objects")
    ob = _empty("plane", "sketchPlane", name, display='PLAIN_AXES', size=0.5)
    for axis, s in zip("XYZ", PLANE_SCALE):
        _shim.setAttr(f"{ob.name}.scale{axis}", s)
    for attr, values in (("translate", pos), ("rotate", rot)):
        if values is not None:
            for axis, v in zip("XYZ", [float(x) for x in _flatten([values])]):
                _shim.setAttr(f"{ob.name}.{attr}{axis}", v)
    _shim.select(ob.name, replace=True)
    return ob.name


# --- Playback > Select Next / Previous Key ----------------------------------------------------------------------------

def _select_key(cmd, args, kwargs, direction):
    from ..operators import key_insert
    _runtime(cmd, args, kwargs)
    curves = key_insert.node_curves(bpy.context)
    times = sorted({kp.co.x for fc in curves for kp in fc.keyframe_points})
    if not times:
        return None
    sel = [kp.co.x for fc in curves for kp in fc.keyframe_points if kp.select_control_point]
    ref = max(sel) if sel else float(bpy.context.scene.frame_current)
    t = key_insert.neighbour_time(times, ref, direction)
    if t is None:                                   # Maya wraps round at the last / first key
        t = times[0] if direction == 'NEXT' else times[-1]
    for fc in curves:
        for kp in fc.keyframe_points:
            on = abs(kp.co.x - t) < key_insert.EPS
            kp.select_control_point = kp.select_left_handle = kp.select_right_handle = on
    _shim.currentTime(t)
    return None


def SelectNextKey(*args, **kwargs):
    """Playback > Select Next Key."""
    return _select_key("SelectNextKey", args, kwargs, 'NEXT')


def SelectPreviousKey(*args, **kwargs):
    """Playback > Select Previous Key."""
    return _select_key("SelectPreviousKey", args, kwargs, 'PREVIOUS')


# --- Display > Heads Up Display ---------------------------------------------------------------------------------------

def _hud(cmd):
    def toggle(*args, **kwargs):
        from . import cmds_r12b_ops
        _runtime(cmd, args, kwargs)
        return cmds_r12b_ops._toggle(_HUD[cmd])
    toggle.__name__ = toggle.__qualname__ = cmd
    toggle.__doc__ = f"Display > Heads Up Display: flips the {_HUD[cmd]} optionVar (this session)."
    return toggle


ToggleAnimationDetails = _hud("ToggleAnimationDetails")
ToggleCapsLockDisplay = _hud("ToggleCapsLockDisplay")
ToggleEvaluationManagerVisibility = _hud("ToggleEvaluationManagerVisibility")
ToggleHikDetails = _hud("ToggleHikDetails")
ToggleMaterialLoadingDetailsVisibility = _hud("ToggleMaterialLoadingDetailsVisibility")
ToggleParticleCount = _hud("ToggleParticleCount")
ToggleSymmetryDisplay = _hud("ToggleSymmetryDisplay")
ToggleViewportRenderer = _hud("ToggleViewportRenderer")


# --- Hide Intermediate Objects / clip -paste --------------------------------------------------------------------------

def HideIntermediateObjects(*args, **kwargs):
    """Deform > Hide Intermediate Objects; see the module notes (the deformed object selected: Maya keeps it)."""
    from ..operators import intermediate_objects as io
    sel = list(bpy.context.selected_objects)
    if not any(io.is_intermediate(o) for o in sel) and any(io.intermediates_of(o) for o in sel):
        _runtime("HideIntermediateObjects", args, kwargs)
        return None
    return _BASE["HideIntermediateObjects"](*args, **kwargs)


def clip(*args, **kwargs):
    """``clip``; ``-paste`` after a named ``-copy`` schedules nothing (see the module notes)."""
    copy = kwargs.get("copy", kwargs.get("c"))
    paste = kwargs.get("paste", kwargs.get("p"))
    if paste and not copy and _NAMED_COPY[0]:
        f = _Flags("clip", kwargs)
        f.get("paste", "p")
        f.get("startTime", "s")
        f.get("character", "ch", False)
        f.done()
        return None
    out = _BASE["clip"](*args, **kwargs)
    if copy:
        _NAMED_COPY[0] = kwargs.get("name", kwargs.get("n")) is not None
    return out
