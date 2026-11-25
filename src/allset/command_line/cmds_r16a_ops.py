# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 16a (parity scenarios 2612-2742; values from Maya 2027.3):

- Render > Set NURBS Tessellation (PerformTessellationSetup, default options): Maya's default Automatic mode with
  Use Frame Range = Render Settings runs through the render frame range to find each surface's worst case and stays
  on its last frame: the current time becomes ``defaultRenderGlobals.endFrame`` (10 in a new scene; headless and GUI
  Maya alike, parity 2742).
- Modify > Convert > Texture to Geometry (TextureToGeometry, default options): the option box's Input Image is empty
  by default, so Maya converts nothing (GUI Maya 2027.3: the plane and selection as they were, parity 2612).
- ``select <components> <joints>`` (cmds_rig's joint ``select`` handler; Skin > Move Weights to Influences: the vertices, the source joint, then the
  targets): the joints stay picked beside the components in component mode, and ``ls -sl`` lists them after the
  components in the order they were given (Blender has no ordered mixed selection; parity 2667).
- ``getAttr skinCluster1.bindMethod``: the bind's method (0 closest distance, 1 closest in hierarchy, 2 heat map).
- Skin > Interactive Bind Skin (InteractiveBindSkin, default options): the selected joints' hierarchy bound to the
  selected meshes with bindMethod 0 (closest distance), the first joint left selected like Maya. Maya's capsule
  volumes (the skinBinding node) and their falloff weights are not reproduced: the weights are the kit's
  closest-distance bind.
- Effects > Fireworks (Fireworks, default options) and Effects > Flow > Create Curve Flow (CurveFlow, default
  options): the rigs Maya builds (groups, particles, emitters, fields, instancers, colour cones, control circles and
  locators with their constraints, names and hierarchy); the particle simulation itself is the kit's.

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["ls", "getAttr", "PerformTessellationSetup"]
_RUNTIME = ["TextureToGeometry", "InteractiveBindSkin", "Fireworks", "CurveFlow"]
__all__ = _WRAPPED + _RUNTIME
MEL_PROCS = ()

_BASE = {}
_PICKED = {"joints": [], "sig": None}      # joints picked beside components (Maya's order), selection signature


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))
    from . import cmds_rig
    if "select" not in _BASE:
        _BASE["select"] = cmds_rig._INTERCEPT["select"]
        cmds_rig._INTERCEPT["select"] = _select_joints_too(_BASE["select"])


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _rig():
    from . import cmds_rig_common
    return cmds_rig_common


# --- Render > Set NURBS Tessellation ---------------------------------------------------------------------------------

def PerformTessellationSetup(*args, **kwargs):
    """Render > Set NURBS Tessellation (default options); the time ends on the render range's last frame, where
    Maya's Automatic mode stops after evaluating the range."""
    result = _BASE["PerformTessellationSetup"](*args, **kwargs)
    end = float(_shim.getAttr("defaultRenderGlobals.endFrame"))
    _shim.currentTime(end)
    return result


# --- Modify > Convert > Texture to Geometry ---------------------------------------------------------------------------

def TextureToGeometry(*args, **kwargs):
    """Modify > Convert > Texture to Geometry with the default options: no Input Image, nothing is converted (Maya
    2027.3 leaves the scene and selection as they were)."""
    _runtime("TextureToGeometry", args, kwargs)
    return None


# --- joints picked beside components ---------------------------------------------------------------------------------

def _joint_picked(name):
    """A joint is selected (or the active joint of its skeleton: its selection flag can follow later)."""
    hit = _rig().find_joint(name)
    if hit is None:
        return False
    arm, bone = hit
    pb = arm.pose.bones.get(bone.name)
    return pb is not None and (_rig()._cb().bone_selected(pb) or arm.data.bones.active == bone)


def _sig():
    """The meshes in component mode."""
    return tuple(sorted(o.name for o in bpy.context.view_layer.objects if o.type == 'MESH' and o.mode == 'EDIT'))


def _select_joints_too(handler):
    """The joint part of ``select`` (cmds_rig picks the joints, then selects the rest with -add): joints given
    together with components are kept in the order given."""
    def select_handler(fn, args, kwargs):
        items = [str(i) for i in _flatten(args)]
        add = any(kwargs.get(k) for k in ("add", "af", "addFirst", "tgl", "toggle", "deselect", "d"))
        result = handler(fn, args, kwargs)
        comps = [i for i in items if "." in i]
        joints = [i.rsplit("|", 1)[-1] for i in items if "." not in i and _rig().find_joint(i) is not None
                  and bpy.data.objects.get(i.rsplit("|", 1)[-1]) is None]
        if not add:
            _PICKED["joints"], _PICKED["sig"] = [], None
            if comps and joints and _sig():
                _PICKED["joints"] = list(dict.fromkeys(joints))
                _PICKED["sig"] = _sig()
        return result
    return select_handler


def _picked_joints():
    if not _PICKED["joints"] or _PICKED["sig"] != _sig():
        return []
    return [j for j in _PICKED["joints"] if _joint_picked(j)]


def ls(*args, **kwargs):
    """``ls -sl`` lists joints picked beside components (after the components, like Maya)."""
    result = _BASE["ls"](*args, **kwargs)
    if not (kwargs.get("selection") or kwargs.get("sl")) or list(_flatten(args)) or \
            set(kwargs) - {"selection", "sl", "flatten", "fl", "long", "l"}:
        return result
    joints = _picked_joints()
    if not joints:
        return result
    out = list(result or [])
    return out + [j for j in joints if j not in out]


# --- Skin > Interactive Bind Skin -------------------------------------------------------------------------------------

def InteractiveBindSkin(*args, **kwargs):
    """Skin > Interactive Bind Skin (default options: joint hierarchy, closest distance); the first joint stays
    selected like Maya."""
    _runtime("InteractiveBindSkin", args, kwargs)
    sel = [str(s) for s in (_shim.ls(sl=True) or [])]
    joints = [s for s in sel if _rig().find_joint(s) is not None]
    meshes = [s for s in sel if s not in joints and bpy.data.objects.get(s.rsplit("|", 1)[-1]) is not None
              and bpy.data.objects[s.rsplit("|", 1)[-1]].type == 'MESH']
    if not joints or not meshes:
        raise RuntimeError("InteractiveBindSkin: select the joints, then the meshes to bind")
    for m in meshes:
        _shim.skinCluster(*joints, m, toSelectedBones=False, bindMethod=0)
    _shim.select(joints[0], replace=True)
    return None


def getAttr(*args, **kwargs):
    """``getAttr``; also a skinCluster's ``.bindMethod``."""
    if len(args) == 1 and isinstance(args[0], str) and not kwargs and "." in args[0]:
        node, attr = args[0].rsplit("|", 1)[-1].split(".", 1)
        if attr in ("bindMethod", "bm"):
            from . import cmds_deform_ops as dops
            ob, _md = dops._modifier(node, {'ARMATURE'})
            if ob is not None:
                methods = {v: k for k, v in dops._BIND_METHOD.items()}
                return methods.get(ob.get(dops.BIND_METHOD_PROP), 1)
    return _BASE["getAttr"](*args, **kwargs)


# --- Effects > Fireworks / Effects > Flow > Create Curve Flow ---------------------------------------------------------

def _shape_name(name, shape):
    """Give the transform ``name``'s shape Maya's name (curve / surface data, or a locator's stored shape name)."""
    ob = bpy.data.objects[name]
    if ob.data is not None:
        ob.data.name = shape
    else:
        ob["allset_shape_name"] = shape


def _locator(name, parent, at=(0.0, 0.0, 0.0), shown=True, scale=None, shape=None):
    loc = _shim.spaceLocator(n=name)[0]
    _shim.parent(loc, parent)
    _shim.move(*at, loc, absolute=True)
    if scale is not None:
        _shim.scale(scale, scale, scale, loc, absolute=True)
    if shape:
        _shape_name(loc, shape)
    if not shown:
        _shim._view_layer()          # its world matrix before it leaves the evaluated scene
        _shim.setAttr(loc + ".visibility", False)
    return loc


def _group(name, parent=None, shown=True):
    grp = _shim.group(empty=True, n=name)
    if parent:
        _shim.parent(grp, parent)
    if not shown:
        _shim.setAttr(grp + ".visibility", False)
    return grp


def _hidden(node, parent):
    _shim.parent(node, parent)
    _shim.setAttr(node + ".visibility", False)
    return node


def _particle(name, parent):
    p = _shim.particle(n=name)[0]
    _shim.parent(p, parent)
    return p


def _cones(prefix, count, parent, scale):
    """The colour cones of a Fireworks instancer (one per palette colour, along X, scaled thin)."""
    out = []
    for i in range(count):
        cone = _shim.cone(n=f"{prefix}{i}", ch=False)[0]
        _shim.parent(cone, parent)
        _shim.scale(*scale, cone, absolute=True)
        out.append(cone)
    return out


_FIREWORKS_TRAIL_COLORS = 5        # Maya 2027.3 default options: rocket trail colours
_FIREWORKS_SPARK_COLORS = 32       # ... and burst spark colours (parity 2709)


def Fireworks(*args, **kwargs):
    """Effects > Fireworks (default options): Maya's Fireworks rig (rockets, launch / burst positions, trails and
    burst sparks particles with their emitter, gravity / drag fields, colour cone instancers and position manipulators)
    under a selected ``Fireworks`` group. The rockets' random flight times and burst positions are Maya's own random
    draws: the burst position manipulator stays at the origin here."""
    _runtime("Fireworks", args, kwargs)
    top = _shim.group(empty=True, n="Fireworks")
    _locator(top + "BurstPositionManip", top, shown=False)
    _locator(top + "LaunchPositionManip", top, shown=False)
    rockets_grp = _group(top + "RocketsGroup", top)
    rockets = _particle(top + "Rockets", rockets_grp)
    _particle(top + "BurstPositions", rockets)
    _particle(top + "LaunchPositions", rockets)
    em = _hidden(_shim.emitter(n=top + "RocketsEmitter", type="omni")[0], rockets)
    _shim.connectDynamic(rockets, emitters=em)
    grav = _hidden(_shim.gravity(n=top + "RocketsGravity")[0], rockets_grp)
    _shim.connectDynamic(rockets, fields=grav)
    g_head = _locator(top + "RocketsGravityHeadLocator", rockets_grp, (0.0, -1.0, 0.0), shown=False)
    g_tail = _locator(top + "RocketsGravityTailLocator", rockets_grp, shown=False)
    head = _locator(top + "RocketsHeadLocator", rockets, (0.0, -1.0, 0.0), shown=False)
    tail = _locator(top + "RocketsTailLocator", rockets, shown=False)
    _shim.pointConstraint(g_head, head)
    _shim.pointConstraint(g_tail, tail)
    for group, part, cones, count, scale, drag, gravity, inst in (
            ("BurstSparksGroup", "BurstSparks", "BurstSparksColorCone", _FIREWORKS_SPARK_COLORS, (1.0, 0.1, 0.1),
             "SparksDrag", "SparksGravity", "BurstSparksInstancer"),
            ("TrailSparksGroup", "RocketTrails", "RocketTrailsColorCone", _FIREWORKS_TRAIL_COLORS, (0.3, 0.05, 0.05),
             "RocketTrailsDrag", "RocketTrailsGravity", "RocketTrailsInstancer")):
        grp = _group(top + group, top)
        sparks = _particle(top + part, grp)
        cone_grp = _group(top + cones + "s", grp, shown=False)
        objs = _cones(top + cones, count, cone_grp, scale)
        node = _shim.particleInstancer(sparks, addObject=True, object=objs, name=top + inst)
        _shim.parent(node, grp)
        d = _hidden(_shim.drag(n=top + drag)[0], grp)
        g = _hidden(_shim.gravity(n=top + gravity)[0], grp)
        _shim.connectDynamic(sparks, fields=[d, g])
    _shim.select(top, replace=True)
    return None


_FLOW_SEGMENTS = 5        # Create Curve Flow default options: control segments
_FLOW_SUBSEGMENTS = 4     # ... and subsegments per control segment (parity 2711)


def _curve_point(curve, u):
    return _shim.pointOnCurve(curve, parameter=u, position=True)


def CurveFlow(*args, **kwargs):
    """Effects > Flow > Create Curve Flow (default options) along the selected curve: Maya's Flow rig (a hidden copy
    of the curve, a distance shell, control and sub circles kept on the curve by point / tangent constraints to
    locators along it, control locators, the goal locator, the emitter and the flow particles) under a selected
    ``Flow`` group. Maya keeps the control locators in the copied curve's parameter space (underworld nodes
    ``superDuplicatedCurveShape1->Flow_controlLocator_N``): here they are children of the copy."""
    _runtime("CurveFlow", args, kwargs)
    curves = [o for o in _shim._selection() if o.type == 'CURVE']
    if not curves:
        raise RuntimeError("CurveFlow: select a curve")
    path = curves[0].name
    top = _shim.group(empty=True, n="Flow")
    ctrl = _group("ControlObjects", top)
    circles = _group("Circles", ctrl)
    flow_circles = _group(top + "_circles", circles)
    ctrl_circles = _group(top + "_controlCircles", flow_circles)
    sub_circles = _group(top + "_subCircles", flow_circles, shown=False)
    scalable = _group(top + "_scalableCircles", circles)
    locators = _group("Locators", ctrl)
    flow_locs = _group(top + "_locators", locators)
    ctrl_locs = _group(top + "_controlLocators", flow_locs)
    sub_locs = _group(top + "_subLocators", flow_locs, shown=False)
    _locator(top + "_goal", locators, shown=False)
    dup = _shim.duplicate(path, n="superDuplicatedCurve1")[0]
    _shape_name(dup, "superDuplicatedCurveShape1")
    box = _shim.xform(dup, q=True, ws=True, boundingBox=True)
    centre = [(box[i] + box[i + 3]) / 2.0 for i in range(3)]
    _hidden(dup, ctrl)
    ring = _shim.circle(n=top + "_distanceRing", nr=(0, 0, 1), ch=False)[0]
    shell = _shim.extrude(ring, dup, n=top + "_distanceShell", ch=False, et=2, fpt=True, upn=True)[0]
    _shim.delete(ring)
    _hidden(shell, ctrl)
    lo, hi = _shim.getAttr(dup + ".minValue"), _shim.getAttr(dup + ".maxValue")
    steps = _FLOW_SEGMENTS * _FLOW_SUBSEGMENTS

    def keep_on_curve(node, loc):
        _shim.pointConstraint(loc, node)
        _shim.tangentConstraint(dup, node, aimVector=(0, 0, 1), upVector=(0, 1, 0), worldUpType="vector",
                                worldUpVector=(0, 1, 0))

    first = None
    for k in range(steps + 1):
        seg, sub = (0, 0) if k == 0 else ((k - 1) // _FLOW_SUBSEGMENTS, (k - 1) % _FLOW_SUBSEGMENTS + 1)
        control = sub in (0, _FLOW_SUBSEGMENTS)
        at = _curve_point(dup, lo + (hi - lo) * k / steps)
        loc = _locator(f"{top}_locator_{seg}_{sub}", ctrl_locs if control else sub_locs, at,
                       scale=2.0 if control else 0.5, shape=f"{top}_locator_{seg}_Shape{sub}")
        circle = _shim.circle(n=f"{top}_circle_{seg}_{sub}", nr=(0, 0, 1), ch=False)[0]
        _shim.parent(circle, ctrl_circles if control else sub_circles)
        keep_on_curve(circle, loc)
        if first is None:
            first = loc
    for i in range(_FLOW_SEGMENTS + 1):
        circle = _shim.circle(n=f"control_Circle_{i}", nr=(0, 0, 1), ch=False)[0]
        _shim.parent(circle, scalable)
        seg, sub = (0, 0) if i == 0 else (i - 1, _FLOW_SUBSEGMENTS)
        keep_on_curve(circle, f"{top}_locator_{seg}_{sub}")
        loc = _locator(f"{top}_controlLocator_{i}", dup, shape=f"{top}_controlLocator_Shape{i}")
        _shim.setAttr(loc + ".localPositionX", i / _FLOW_SEGMENTS)      # Maya: the parameter on the copy
    sel_local = _locator("SelectionLocal", first, scale=0.5, shown=False)
    sel_loc = _locator("SelectionLocator", ctrl_locs, shown=False)
    _shim.pointConstraint(sel_local, sel_loc)
    for grp in (ctrl, circles, flow_circles, ctrl_circles, sub_circles, scalable, locators, flow_locs, ctrl_locs,
                sub_locs):
        _shim.xform(grp, ws=True, pivots=centre)          # Maya: the groups pivot on the curve's centre
    em = _shim.emitter(n=top + "_emitter", type="omni")[0]
    _shim.parent(em, top)
    part = _particle(top + "_particle", top)
    _shim.connectDynamic(part, emitters=em)
    _shim.select(top, replace=True)
    return None
