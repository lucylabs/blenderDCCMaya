# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, uirest lane d: the tool context commands, bound to the kit tools' settings (the values the
Tool Settings dock shows: ui/tool_settings.py, ui/tool_settings_uirest.py), and ``contextInfo -exists / -class``.

A context command creates (``cmd(name)``), queries (``q=True, flag=True``) and edits (``e=True, flag=value``) a tool
context. Every context of a command is the one kit tool: Maya's "Move" context and a script's own
``manipMoveContext("myMove")`` read and set the same kit settings. Making a context puts the tool's settings to the
context command's factory values (Maya: a new context starts with them; GUI Maya 2027.3, parity 4200-4216).
Maya's Move / Rotate / Scale contexts always exist; the others exist once a script made them (Maya makes them the
first time the tool is used).

Bindings (Maya flag -> kit / Blender state):
- manipMoveContext / manipRotateContext / manipScaleContext: mode = the tool's axis orientation slot (Move 0 Object
  LOCAL, 1 Local PARENT, 2 World GLOBAL, 3 Normal NORMAL; Rotate 0 Object LOCAL, 1 World GLOBAL, 2 Gimbal GIMBAL;
  Scale 0 Object LOCAL, 1 Local PARENT, 2 World GLOBAL), snap / snapRelative = the tool's Step Snap
  (operators/snap_align: Off / Relative / Absolute), Rotate snapValue = Blender's rotation increment, Move snapValue
  = one grid unit and Scale snapValue = 0.1 (Blender's fixed increments), preserveChildPosition = Affect Only Parents,
  preserveUV = Correct Face Attributes, xformConstraint = the kit's Transform Constraint (Move), pinPivot = Pin
  Component Pivot, useObjectPivot / useManipPivot / useCenterPivot = the pivot point (Individual Origins / 3D Cursor
  / Bounding Box Centre), preventNegativeScale = the kit's preference.
- polySelectEditCtx (Insert Edge Loop): divisions, insertWithEdgeFlow, adjustEdgeFlow, smoothingAngle, splitType
  (0 Equal distance, 1 Relative distance, 2 Multiple edge loops) = Scene.allset_loop_tools.
- polyCreateFacetCtx / polyAppendFacetCtx: subdivision, planarConstraint, maximumNumberOfPoints (-1 = no limit),
  texture (0 None, 1 Normalize, 2 Unitize) = Scene.allset_poly_tools; polyAppendFacetCtx -rotate is an action (Maya
  queries 0.0 and an edit leaves it so).
- polyCreaseCtx relative = the Crease Tool's mode; targetWeldCtx mergeToCenter / preserveUV = Target Weld's options.
- jointCtx / ikHandleCtx / ikSplineHandleCtx / curveCVCtx / curveEPCtx / threePointArcCtx / twoPointArcCtx: the
  click tool's stored options (WindowManager.operator_properties_last, which the tool starts with); curveSketchCtx
  degree = Blender's curve Draw tool type (1 Poly, 3 Bezier).
- sculptMeshCacheCtx: size / useScreenSpace = the sculpt brush size and its unit, strength (x 100), mirror (0 off,
  1 X, 2 Y, 3 Z: Sculpt mode symmetry) = Blender's sculpt settings; inverted / useSteadyStroke = the active sculpt
  brush (with no active brush they read Maya's factory value and can't be edited).

Flags without a Blender setting read the value the kit's tool behaves as (Maya's factory value) and are FIXED: an
edit to another value prints a warning and changes nothing. Fixed: Move tweakMode, snapValue (Move / Scale), the
pivot / joint orient / live snap flags; Insert Edge Loop fixQuads, autoComplete, useEqualMultiplier, absoluteOffset,
mode; Crease extendSelection; jointCtx degreeOfFreedomJ, symmetry, bone sizes, a primary axis other than X; ikHandleCtx
priority / poWeight / sticky / snap / autoPriority; ikSplineHandleCtx createRootAxis, simplifyCurve, rootTwistMode;
curve knot spacing (uniform) and bezier; sculpt buildUpRate, falloffType, wholeStroke, updatePlane, min size /
strength, direction, orientToSurface, steadyStrokeDistance, useGlobalSize.

Loaded by cmds_shim.py (``__all__`` are the commands it adds)."""

import bpy

from .cmds_shim import _flatten

__all__ = ["contextInfo", "manipMoveContext", "manipRotateContext", "manipScaleContext", "polySelectEditCtx",
           "ikHandleCtx", "ikSplineHandleCtx", "curveEPCtx", "curveCVCtx", "curveSketchCtx", "threePointArcCtx",
           "twoPointArcCtx", "polyCreateFacetCtx", "polyAppendFacetCtx", "polyCreaseCtx", "targetWeldCtx",
           "sculptMeshCacheCtx", "jointCtx"]
MEL_PROCS = ()


def _warn(text):
    print(f"// Warning: {text}")


class _Flag:
    """A context flag: ``get()`` -> Maya value; ``set(value)`` -> True when applied, None = fixed (no Blender
    setting: the value the kit's tool behaves as)."""

    def __init__(self, get, set=None, default=None):
        self.get, self.set, self.default = get, set, default


def _fixed(value):
    return _Flag(lambda: value, None, value)


class _Context:
    def __init__(self, cmd, cls, title, default_name, flags, builtin=False):
        self.cmd, self.cls, self.title, self.default_name = cmd, cls, title, default_name
        self.flags, self.builtin = flags, builtin


_COMMANDS = {}      # command -> _Context
_made = {}          # context name -> command (made by a script this session)
_handler = []


def _forget_made(*_args):
    _made.clear()


def _watch_load():
    if not _handler:
        _handler.append(bpy.app.handlers.persistent(_forget_made))
        bpy.app.handlers.load_post.append(_handler[0])


def _owner(name):
    """The command whose context ``name`` is, or None."""
    if name in _made:
        return _made[name]
    return next((c.cmd for c in _COMMANDS.values() if c.builtin and c.default_name == name), None)


def contextInfo(*args, **kwargs):
    names = [str(a) for a in _flatten(args)]
    exists = kwargs.pop("exists", kwargs.pop("ex", False))
    want_class = kwargs.pop("c", kwargs.pop("class", False))
    want_title = kwargs.pop("title", kwargs.pop("t", False))
    if kwargs:
        raise TypeError(f"contextInfo: Invalid flag '{next(iter(kwargs))}'")
    if not names:
        raise RuntimeError("contextInfo: No context name was specified.")
    name = names[0]
    cmd = _owner(name)
    if exists:
        return cmd is not None
    if cmd is None:
        raise RuntimeError(f"Object '{name}' not found.")
    ctx = _COMMANDS[cmd]
    if want_class:
        return ctx.cls
    if want_title:
        return ctx.title
    return ctx.cls


def _run(cmd, args, kwargs):
    ctx = _COMMANDS[cmd]
    names = [str(a) for a in _flatten(args)]
    q = kwargs.pop("query", kwargs.pop("q", False))
    e = kwargs.pop("edit", kwargs.pop("e", False))
    unknown = [k for k in kwargs if k not in ctx.flags]
    if unknown:
        raise TypeError(f"{cmd}: Invalid flag '{unknown[0]}'")
    name = names[0] if names else None
    if q or e:
        if name is None:
            name = ctx.default_name
        if _owner(name) != cmd:
            raise RuntimeError(f"Object '{name}' not found.")
        if q:
            if len(kwargs) != 1:
                raise RuntimeError(f"{cmd}: Query one flag at a time.")
            return ctx.flags[next(iter(kwargs))].get()
        _edit(ctx, kwargs)
        return None
    name = name or ctx.default_name
    if _owner(name) is not None:
        raise RuntimeError(f"Object's name '{name}' is not unique.")
    _watch_load()
    for flag in ctx.flags.values():            # a new context starts with the command's factory values
        if flag.set is not None and flag.default is not None and flag.get() != flag.default:
            flag.set(flag.default)
    _made[name] = cmd
    _edit(ctx, kwargs)
    return name


def _edit(ctx, kwargs):
    for key, value in kwargs.items():
        flag = ctx.flags[key]
        if flag.set is None:
            if value != flag.get():
                _warn(f"{ctx.cmd}: -{key} has no Blender equivalent; it stays {flag.get()!r}.")
            continue
        if flag.set(value) is False:
            _warn(f"{ctx.cmd}: -{key} {value!r} has no Blender equivalent; it stays {flag.get()!r}.")


def _command(cmd, cls, title, default_name, flags, builtin=False):
    _COMMANDS[cmd] = _Context(cmd, cls, title, default_name, flags, builtin)

    def command(*args, **kwargs):
        return _run(cmd, args, kwargs)
    command.__name__ = command.__qualname__ = cmd
    command.__doc__ = f"maya.cmds.{cmd}: the {title} context (kit tool settings)."
    return command


# --- helpers ---------------------------------------------------------------------------------------------------

def _scene():
    return bpy.context.scene


def _ts():
    return bpy.context.scene.tool_settings


def _prefs():
    from .. import preferences
    return preferences.get(bpy.context)


def _attr(owner_fn, name, cast=None, to=None):
    """A flag bound to ``owner_fn().name`` (``cast`` to Maya, ``to`` from Maya)."""
    def get():
        v = getattr(owner_fn(), name)
        return cast(v) if cast else v

    def set(value):
        try:
            setattr(owner_fn(), name, to(value) if to else value)
        except (TypeError, ValueError):
            return False
        return True
    return get, set


def _flag(owner_fn, name, default, cast=None, to=None):
    g, s = _attr(owner_fn, name, cast, to)
    return _Flag(g, s, default)


def _enum_flag(owner_fn, name, mapping, default):
    """Maya value <-> Blender enum identifier (``mapping``: Maya -> Blender)."""
    back = {}
    for k, v in mapping.items():
        back.setdefault(v, k)

    def get():
        return back.get(getattr(owner_fn(), name), default)

    def set(value):
        if value not in mapping:
            return False
        setattr(owner_fn(), name, mapping[value])
        return True
    return _Flag(get, set, default)


# --- Move / Rotate / Scale --------------------------------------------------------------------------------------

_MODES = {'TRANSLATE': {0: 'LOCAL', 1: 'PARENT', 2: 'GLOBAL', 3: 'NORMAL'},
          'ROTATE': {0: 'LOCAL', 1: 'GLOBAL', 2: 'GIMBAL'},
          'RESIZE': {0: 'LOCAL', 1: 'PARENT', 2: 'GLOBAL'}}
_DEFAULT_MODE = {'TRANSLATE': 2, 'ROTATE': 0, 'RESIZE': 0}


def _mode_flag(kind):
    def get():
        from ..ui.manipulator_frame import slot_type
        t = slot_type(_scene(), kind)
        return next((m for m, v in _MODES[kind].items() if v == t), _DEFAULT_MODE[kind])

    def set(value):
        from ..ui.manipulator_frame import SLOT
        t = _MODES[kind].get(int(value))
        if t is None:
            return False
        _scene().transform_orientation_slots[SLOT[kind]].type = t
        return True
    return _Flag(get, set, _DEFAULT_MODE[kind])


def _snap_flags(kind):
    def mode():
        from ..operators import snap_align
        return snap_align.step_snap_mode(_ts(), kind)

    def set_snap(value):
        from ..operators import snap_align
        rel = mode() == 'RELATIVE' or (mode() == 'OFF' and _relative[kind])
        snap_align.set_step_snap(_ts(), kind, ('RELATIVE' if rel else 'ABSOLUTE') if value else 'OFF')
        return True

    def set_rel(value):
        from ..operators import snap_align
        _relative[kind] = bool(value)
        if mode() != 'OFF':
            if not value and not snap_align.absolute_offered(_scene(), kind):
                return False
            snap_align.set_step_snap(_ts(), kind, 'RELATIVE' if value else 'ABSOLUTE')
        return True

    def get_rel():
        m = mode()
        return _relative[kind] if m == 'OFF' else m == 'RELATIVE'
    return {"snap": _Flag(lambda: mode() != 'OFF', set_snap, False), "snapRelative": _Flag(get_rel, set_rel, False)}


_relative = {'TRANSLATE': False, 'ROTATE': False, 'RESIZE': False}   # Maya snapRelative kept while Step Snap is off


def _pivot_flag(value_on):
    """useObjectPivot / useManipPivot / useCenterPivot: Blender's pivot point is ``value_on``."""
    def get():
        return _ts().transform_pivot_point == value_on

    def set(on):
        from ..ui.tool_settings import MAYA_PIVOT
        if on:
            _ts().transform_pivot_point = value_on
        elif _ts().transform_pivot_point == value_on:
            _ts().transform_pivot_point = MAYA_PIVOT
        return True
    return _Flag(get, set, False)


def _wm():
    return bpy.context.window_manager


def _pin_flag():
    def get():
        from ..operators import pivot_menu
        return pivot_menu.option("PIN")

    def set(value):
        setattr(_wm(), "allset_pin_pivot", bool(value))
        return True
    return _Flag(get, set, False)


def _common_manip(kind):
    f = {"mode": _mode_flag(kind), **_snap_flags(kind),
         "preserveChildPosition": _flag(_ts, "use_transform_skip_children", False, bool, bool),
         "preserveUV": _flag(_ts, "use_transform_correct_face_attributes", False, bool, bool),
         "tweakMode": _fixed(False), "pinPivot": _pin_flag()}
    return f


def _move_flags():
    f = _common_manip('TRANSLATE')
    f.update(snapValue=_fixed(1.0),
             xformConstraint=_enum_flag(_prefs, "transform_constraint",
                                        {"none": 'NONE', "edge": 'EDGE', "surface": 'SURFACE'}, "none"),
             constrainAlongNormal=_fixed(True), snapComponentsRelative=_fixed(True), snapLiveFaceCenter=_fixed(False),
             snapLivePoint=_fixed(False), bakePivotOri=_fixed(False), pivotOriHandle=_fixed(True),
             orientJointEnabled=_fixed(False), interactiveUpdate=_fixed(True))
    return f


def _rotate_flags():
    import math
    f = _common_manip('ROTATE')
    f.update(snapValue=_Flag(lambda: round(math.degrees(_ts().snap_angle_increment_3d), 4),
                             lambda v: setattr(_ts(), "snap_angle_increment_3d", math.radians(float(v))), 15.0),
             centerTrackball=_fixed(True), modifyTranslation=_fixed(False),
             useCenterPivot=_pivot_flag('BOUNDING_BOX_CENTER'), useManipPivot=_pivot_flag('CURSOR'),
             useObjectPivot=_pivot_flag('INDIVIDUAL_ORIGINS'), xformConstraint=_fixed("none"))
    return f


def _scale_flags():
    f = _common_manip('RESIZE')
    f.update(snapValue=_fixed(0.1),
             preventNegativeScale=_flag(_prefs, "prevent_negative_scale", True, bool, bool),
             useManipPivot=_pivot_flag('CURSOR'), useObjectPivot=_pivot_flag('INDIVIDUAL_ORIGINS'),
             xformConstraint=_fixed("none"))
    return f


# --- mesh tools ------------------------------------------------------------------------------------------------

def _loops():
    from ..operators import edge_loops
    return edge_loops.settings(bpy.context)


def _poly():
    from ..operators import poly_draw
    return poly_draw.settings(bpy.context)


def _mesh_tools():
    from ..operators import mesh_tools
    return mesh_tools.settings(bpy.context)


def _insert_flags():
    return {"absoluteOffset": _fixed(False), "autoComplete": _fixed(True),
            "adjustEdgeFlow": _flag(_loops, "iel_adjust_flow", 1.0, lambda v: round(v, 6), float),
            "divisions": _flag(_loops, "iel_loops", 2, int, int),
            "fixQuads": _fixed(True),
            "insertWithEdgeFlow": _flag(_loops, "iel_edge_flow", False, bool, bool),
            "mode": _fixed(1),
            "smoothingAngle": _flag(_loops, "iel_smoothing", 30.0, lambda v: round(v, 4), float),
            "splitType": _enum_flag(_loops, "iel_position", {0: 'EQUAL', 1: 'RELATIVE', 2: 'MULTIPLE'}, 1),
            "useEqualMultiplier": _fixed(True)}


_TEXTURE = {0: 'NONE', 1: 'NORMALIZE', 2: 'UNITIZE'}


def _limit_flag(prefix, default):
    def get():
        s = _poly()
        return int(getattr(s, f"{prefix}_limit_points")) if getattr(s, f"{prefix}_limit_on") else -1

    def set(value):
        s = _poly()
        value = int(value)
        if value < 0:
            setattr(s, f"{prefix}_limit_on", False)
        elif value < 3:
            return False
        else:
            setattr(s, f"{prefix}_limit_on", True)
            setattr(s, f"{prefix}_limit_points", value)
        return True
    return _Flag(get, set, default)


def _facet_flags(prefix, planar_default):
    return {"maximumNumberOfPoints": _limit_flag(prefix, -1),
            "planarConstraint": _flag(_poly, f"{prefix}_keep_planar", planar_default, bool, bool),
            "subdivision": _flag(_poly, f"{prefix}_divisions", 1, int, int),
            "texture": _enum_flag(_poly, f"{prefix}_texture", _TEXTURE, 1)}


def _append_flags():
    f = _facet_flags("ap", True)
    f.update(rotate=_Flag(lambda: 0.0, lambda v: True, None), append=_fixed(True))
    return f


def _crease_flags():
    return {"extendSelection": _fixed(False),
            "relative": _enum_flag(_mesh_tools, "crease_mode", {False: 'ABSOLUTE', True: 'RELATIVE'}, False)}


def _weld_flags():
    return {"mergeToCenter": _enum_flag(_mesh_tools, "weld_merge_to", {0: 'TARGET', 1: 'CENTER'}, 0),
            "preserveUV": _flag(_mesh_tools, "weld_preserve_uvs", True, bool, bool)}


# --- click tools: their stored options ---------------------------------------------------------------------------

def _store_of(idname):
    from ..ui import tool_settings_uirest
    return lambda: tool_settings_uirest.store(idname, bpy.context)


def _degree_flag(idname, allowed, default=3):
    store = _store_of(idname)

    def set(value):
        if int(value) not in allowed:
            return False
        store().degree = int(value)
        return True
    return _Flag(lambda: int(store().degree), set, default)


def _curve_flags(idname):
    return {"degree": _degree_flag(idname, (1, 2, 3, 5, 7)), "uniform": _fixed(True), "bezier": _fixed(False)}


def _arc_flags(idname):
    return {"degree": _degree_flag(idname, (1, 3)),
            "spans": _flag(_store_of(idname), "sections", 8, int, int)}


def _pencil_flags():
    def cps():
        return _ts().curve_paint_settings
    return {"degree": _enum_flag(cps, "curve_type", {1: 'POLY', 3: 'BEZIER'}, 3)}


_SOLVERS = {"ikRPsolver": 'RP', "ikSCsolver": 'SC'}


def _ik_flags():
    s = _store_of("allset.ik_handle")
    return {"autoPriorityH": _fixed(False), "forceSolverH": _flag(s, "solver_enable", True, bool, bool),
            "priorityH": _fixed(1), "poWeightH": _fixed(1.0), "stickyH": _fixed("off"), "snapHandleH": _fixed(True),
            "solverTypeH": _enum_flag(s, "solver", _SOLVERS, "ikRPsolver"),
            "weightH": _flag(s, "weight", 1.0, lambda v: round(v, 6), float)}


_TWISTS = {"linear": 0, "easeIn": 1, "easeOut": 2, "easeInOut": 3}


def _spline_flags():
    s = _store_of("allset.ik_spline_handle")
    return {"createCurve": _flag(s, "create_curve", True, bool, bool), "createRootAxis": _fixed(False),
            "numSpans": _flag(s, "spans", 1, int, int), "parentCurve": _flag(s, "parent_curve", True, bool, bool),
            "rootOnCurve": _flag(s, "root_on_curve", True, bool, bool), "rootTwistMode": _fixed(False),
            "simplifyCurve": _fixed(True), "snapCurve": _flag(s, "snap_curve", False, bool, bool),
            "twistType": _enum_flag(s, "twist_type", _TWISTS, "linear")}


def _joint_flags():
    s = _store_of("allset.joint_tool")

    def get_orient():
        st = s()
        if st.orient_world:
            return "none"
        second = st.secondary_axis.lower() if st.secondary_axis in ("Y", "Z") else "y"
        return "x" + second + ("z" if second == "y" else "y")

    def set_orient(value):
        st = s()
        if value == "none":
            st.orient_world = True
            return True
        if len(value) != 3 or value[0] != "x" or set(value) != set("xyz"):
            return False          # the kit's joints always aim X down the bone
        st.orient_world = False
        st.secondary_axis = value[1].upper()
        return True

    def get_sao():
        from ..operators import scene_axes
        st = s()
        if st.secondary_axis == 'NONE':
            return "none"
        axis, sign = scene_axes.signed_to_yup(st.secondary_world, st.secondary_sign)
        return axis.lower() + ("up" if sign == "+" else "down")

    def set_sao(value):
        from ..operators import scene_axes
        st = s()
        if value == "none":
            st.secondary_axis = 'NONE'
            return True
        if len(value) < 3 or value[0] not in "xyz" or value[1:] not in ("up", "down"):
            return False
        axis, sign = scene_axes.signed_from_yup(value[0].upper(), "+" if value[1:] == "up" else "-")
        st.secondary_world, st.secondary_sign = axis, sign
        if st.secondary_axis == 'NONE':
            st.secondary_axis = 'Y'
        return True
    return {"autoJointOrient": _Flag(get_orient, set_orient, "xyz"),
            "secondaryAxisOrient": _Flag(get_sao, set_sao, "yup"),
            "degreeOfFreedomJ": _fixed("xyz"), "createIKHandle": _flag(s, "create_ik", False, bool, bool),
            "jointAutoLimits": _fixed(False), "largeBoneLength": _fixed(30.0), "largeBoneRadius": _fixed(2.0),
            "smallBoneLength": _fixed(1.0), "smallBoneRadius": _fixed(0.5), "scaleCompensateJ": _fixed(True),
            "autoOrientSecondaryAxis": _flag(s, "auto_secondary", True, bool, bool),
            "symmetry": _fixed(False), "symmetryAxis": _fixed("x"), "snapHandleH": _fixed(True),
            "solverTypeH": _enum_flag(s, "ik_solver", _SOLVERS, "ikRPsolver"), "variableBoneSize": _fixed(True)}


# --- sculpting ----------------------------------------------------------------------------------------------------

def _sculpt_flags():
    from ..ui import tool_settings_uirest as tsu      # bpy + data only: safe while the shim loads

    def brush_flag(get, set, default):
        def g():
            return get() if tsu._brush() is not None else default

        def s(value):
            if tsu._brush() is None:
                return False
            return set(bool(value)) is not False
        return _Flag(g, s, default)

    def steady_set(value):
        tsu._brush().use_smooth_stroke = value
    return {"size": _Flag(lambda: round(tsu.get_size(), 4), lambda v: tsu.set_size(v), 10.0),
            "strength": _Flag(lambda: round(tsu.get_strength(), 4), lambda v: tsu.set_strength(v), 10.0),
            "inverted": brush_flag(tsu.get_inverted, tsu.set_inverted, False),
            "useGlobalSize": _fixed(True),
            "useScreenSpace": _Flag(tsu.get_screen_space, lambda v: tsu.set_screen_space(bool(v)), False),
            "buildUpRate": _fixed(0.5), "falloffType": _fixed(0),
            "mirror": _Flag(tsu.get_mirror, tsu.set_mirror, 0),
            "wholeStroke": _fixed(False), "updatePlane": _fixed(False),
            "useSteadyStroke": brush_flag(lambda: bool(tsu._brush().use_smooth_stroke), steady_set, False),
            "steadyStrokeDistance": _fixed(4.0), "minSize": _fixed(0.25), "minStrength": _fixed(0.0),
            "direction": _fixed(1), "orientToSurface": _fixed(False)}


# --- the commands ------------------------------------------------------------------------------------------------

manipMoveContext = _command("manipMoveContext", "manipMove", "Move Tool", "Move", _move_flags(), builtin=True)
manipRotateContext = _command("manipRotateContext", "manipRotate", "Rotate Tool", "Rotate", _rotate_flags(),
                              builtin=True)
manipScaleContext = _command("manipScaleContext", "manipScale", "Scale Tool", "Scale", _scale_flags(), builtin=True)
polySelectEditCtx = _command("polySelectEditCtx", "polySelectEdit", "Insert Edge Loop Tool.", "polySelectEditContext",
                             _insert_flags())
ikHandleCtx = _command("ikHandleCtx", "ikHandle", "IK Handle Tool", "ikHandleContext", _ik_flags())
ikSplineHandleCtx = _command("ikSplineHandleCtx", "ikSplineHandle", "IK Spline Handle Tool", "ikSplineHandleContext",
                             _spline_flags())
curveEPCtx = _command("curveEPCtx", "curveEP", "EP Curve Tool", "curveContextEP", _curve_flags("allset.ep_curve_tool"))
curveCVCtx = _command("curveCVCtx", "curveCV", "CV Curve Tool", "curveContextCV", _curve_flags("allset.cv_curve_tool"))
curveSketchCtx = _command("curveSketchCtx", "curveSketch", "Pencil Curve Tool", "pencilContext", _pencil_flags())
threePointArcCtx = _command("threePointArcCtx", "threePointArc", "Three Point Arc Tool", "threePointArcContext",
                            _arc_flags("allset.arc3_tool"))
twoPointArcCtx = _command("twoPointArcCtx", "twoPointArc", "Two Point Arc Tool", "twoPointArcContext",
                          _arc_flags("allset.arc2_tool"))
polyCreateFacetCtx = _command("polyCreateFacetCtx", "polyCreateFacet", "Create Polygon Tool", "polyCreateFacetContext",
                              _facet_flags("cp", True))
polyAppendFacetCtx = _command("polyAppendFacetCtx", "polyAppend", "Append To Polygon Tool", "polyAppendFacetContext",
                              _append_flags())
polyCreaseCtx = _command("polyCreaseCtx", "polyCrease", "Crease Tool", "polyCreaseContext", _crease_flags())
targetWeldCtx = _command("targetWeldCtx", "targetWeldContext", "Target Weld Tool", "polyMergeVertexContext",
                         _weld_flags())
sculptMeshCacheCtx = _command("sculptMeshCacheCtx", "sculptMeshCache", "Sculpt Tool", "sculptMeshCacheContext",
                              _sculpt_flags())
jointCtx = _command("jointCtx", "jointTool", "Joint Tool", "jointContext", _joint_flags())
