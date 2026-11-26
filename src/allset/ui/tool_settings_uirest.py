# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya Tool Settings of the sculpting tools and the kit's click tools (uirest lane d), drawn in the Tool Settings
dock (ui/tool_settings.draw_dock calls ``draw_dock`` first).

Rows are Maya 2027.3's (labels, order, factory values, choices: ui/tool_settings_uirest_data.py, generated from the
GUI Maya recording). Each row is bound to the kit / Blender state the tool really uses; rows Blender can't honour
are drawn greyed with a tooltip (tool_settings._grey, notices.PANEL_NOTICES).

- Sculpting Tools (Mesh Tools > Sculpting Tools, Blender Sculpt mode): Size / Size Units = Blender's brush size
  (unified; World = a scene-locked size: Maya's radius in scene units, Blender's diameter), Strength = the brush's
  strength x 100, Invert = Subtract, Direction = the brush's sculpt plane, Symmetry = Sculpt mode X / Y / Z mirror
  (Maya Y = Blender Z), Spacing = Blender's Space stroke and its spacing, Steady Stroke / Distance = Stabilize
  Stroke and its radius (pixels), Update Plane = not Original Plane. A Maya tool picked from the menu starts with
  Maya's factory Size 25 (World) and Strength (``sculpt_defaults``) the first time its brush is used in the file.
- Joint Tool, IK Handle Tool, IK Spline Handle Tool, CV / EP Curve Tool, Two / Three Point Arc: the settings are the
  operator's stored options (``WindowManager.operator_properties_last``, what ``load`` puts into the tool when it
  starts); the dock shows them while the tool runs (Maya's current context). The maya.cmds context commands
  (command_line/cmds_uirest_ops.py) read and edit the same values.
- Pencil Curve Tool (Blender's curve Draw tool): Curve degree 1 / 3 = the Draw tool's Poly / Bezier curve type.
"""

import bpy
from bpy.props import BoolProperty, EnumProperty, FloatProperty

from .tool_settings_uirest_data import ROWS

TS = "Tool Settings"
# Maya sculpting tool -> the Blender brush the kit's menu item activates (ui/menu_map.py, Mesh Tools > Sculpting Tools)
SCULPT_BRUSHES = {"Sculpt Tool": "Draw", "Smooth Tool": "Smooth", "Relax Tool": "Relax Slide", "Grab Tool": "Grab",
                  "Pinch Tool": "Pinch/Magnify", "Flatten Tool": "Flatten/Contrast", "Foamy Tool": "Clay",
                  "Spray Tool": "Draw Sharp", "Repeat Tool": "Layer", "Wax Tool": "Clay Strips",
                  "Scrape Tool": "Scrape/Fill", "Fill Tool": "Fill/Deepen", "Knife Tool": "Crease Sharp",
                  "Smear Tool": "Smear", "Bulge Tool": "Inflate/Deflate", "Amplify Tool": "Sharpen",
                  "Freeze Tool": "Mask"}
BRUSH_TOOLS = {b: t for t, b in SCULPT_BRUSHES.items()}
MAYA_SIZE = 25.0                       # Maya's factory Size of every sculpting tool (World units, a radius)
DEFAULTS_PROP = "allset_maya_defaults"  # brush ID prop: Maya's factory strength applied once
DIRECTION_PROP = "allset_maya_direction"  # brush ID prop: the direction Maya's tool has with Invert off

# click tools: operator -> Maya tool title (rows); CV Curve Tool has EP's rows (Maya's Curve degree / Knot spacing)
OP_TOOLS = {"allset.joint_tool": "Joint Tool", "allset.ik_handle": "IK Handle Tool",
            "allset.ik_spline_handle": "IK Spline Handle Tool", "allset.ep_curve_tool": "EP Curve Tool",
            "allset.cv_curve_tool": "CV Curve Tool", "allset.arc3_tool": "Three Point Arc Tool",
            "allset.arc2_tool": "Two Point Arc Tool"}
ROW_SOURCE = {"CV Curve Tool": "EP Curve Tool"}
PENCIL_TOOL = "builtin.draw"
_current = {}     # the click tool that is Maya's current tool: op idname, workspace tool idname, mode


def store(idname, context=None):
    """The tool's stored options (Blender's last-used operator properties; ``load`` starts the tool with them)."""
    return (context or bpy.context).window_manager.operator_properties_last(idname)


def load(op, context):
    """Start the click tool ``op`` with its stored options (Maya: a tool starts with its Tool Settings) and make it
    the current tool whose settings the dock shows. Options a caller set explicitly stay."""
    idname = _idname(op)
    last = store(idname, context)
    for prop in op.properties.bl_rna.properties:
        name = prop.identifier
        if name == "rna_type" or prop.is_readonly or prop.is_hidden or op.properties.is_property_set(name):
            continue
        try:
            setattr(op, name, getattr(last, name))
        except (AttributeError, TypeError, ValueError):
            pass
    make_current(idname, context, op)


def make_current(idname, context, op=None):
    """The click tool ``idname`` becomes Maya's current tool: the dock shows its settings while the tool ``op``
    runs (and the workspace tool and mode stay)."""
    tool = _workspace_tool(context)
    _current.clear()
    _current.update(op=idname, tool=tool.idname if tool else None, mode=context.mode, instance=op)


def forget():
    _current.clear()


def _running():
    op = _current.get("instance")
    if op is None:
        return bool(_current)
    try:
        op.bl_idname          # a finished operator's Python object is gone (ReferenceError)
    except ReferenceError:
        _current.clear()
        return False
    return True


def _idname(op):
    name = op.bl_idname
    if "_OT_" in name:
        mod, rest = name.split("_OT_", 1)
        name = f"{mod.lower()}.{rest}"
    return name


def _workspace_tool(context):
    try:
        return context.workspace.tools.from_space_view3d_mode(context.mode, create=False)
    except (AttributeError, TypeError):
        return None


def current_title(context):
    """Maya title of the tool whose settings the dock shows (None: the kit's other Tool Settings)."""
    mode = context.mode
    if mode == 'SCULPT':
        return sculpt_title(context)
    tool = _workspace_tool(context)
    if mode == 'EDIT_CURVE' and tool is not None and tool.idname == PENCIL_TOOL:
        return "Pencil Curve Tool"
    if _running() and _current.get("mode") == mode and _current.get("tool") == (tool.idname if tool else None):
        return OP_TOOLS.get(_current.get("op"))
    return None


def current_op():
    return _current.get("op")


def has_sections(context):
    return current_title(context) is not None


# --- sculpting -------------------------------------------------------------------------------------------------

def _brush(context=None):
    ts = (context or bpy.context).tool_settings
    return ts.sculpt.brush if ts.sculpt is not None else None


def _ups(context=None):
    return (context or bpy.context).tool_settings.sculpt.unified_paint_settings


def sculpt_title(context):
    b = _brush(context)
    return BRUSH_TOOLS.get(b.name, "Sculpt Tool") if b is not None else "Sculpt Tool"


def _unit(context=None):
    from ..operators import units
    return units.maya_unit((context or bpy.context).scene) or 1.0


def _size_owner(context=None):
    ups = _ups(context)
    b = _brush(context)
    return ups if ups.use_unified_size or b is None else b


def get_size(context=None):
    """Maya Size: the brush radius, in scene units (World) or pixels (Screen Pixels)."""
    o = _size_owner(context)
    if o.use_locked_size == 'SCENE':
        return o.unprojected_size / 2.0 / _unit(context)
    return o.size / 2.0


def set_size(value, context=None):
    o = _size_owner(context)
    if o.use_locked_size == 'SCENE':
        o.unprojected_size = max(float(value), 1e-4) * 2.0 * _unit(context)
    else:
        o.size = max(int(round(float(value) * 2.0)), 1)


def get_screen_space(context=None):
    return _size_owner(context).use_locked_size == 'VIEW'


def set_screen_space(on, context=None):
    o = _size_owner(context)
    size = get_size(context)
    o.use_locked_size = 'VIEW' if on else 'SCENE'
    set_size(size, context)          # Maya keeps the number, its unit changes


def get_strength(context=None):
    ups, b = _ups(context), _brush(context)
    s = ups.strength if ups.use_unified_strength or b is None else b.strength
    return round(s * 100.0, 4)


def set_strength(value, context=None):
    ups, b = _ups(context), _brush(context)
    v = max(0.0, min(float(value) / 100.0, 10.0))
    if ups.use_unified_strength or b is None:
        ups.strength = v
    else:
        b.strength = v


# Maya Direction (sculpting tools) <-> Blender sculpt plane (Maya Y = Blender Z, Maya Z = Blender Y)
DIRECTIONS = ('Center Normal', 'Averaged Normal', 'Vertex Normal', 'Forward', 'Right', 'X', 'Y', 'Z', 'Camera')
_PLANE_OF = {'Averaged Normal': 'AREA', 'Camera': 'VIEW', 'X': 'X', 'Y': 'Z', 'Z': 'Y'}
_DIRECTION_OF = {v: k for k, v in _PLANE_OF.items()}
SYMMETRY = ("Off", "Object X", "Object Y", "Object Z")
_SYM_AXES = {1: "x", 2: "z", 3: "y"}      # Maya axis 1 X / 2 Y / 3 Z -> Blender sculpt mirror axis


def get_mirror(context=None):
    sc = (context or bpy.context).tool_settings.sculpt
    for i, axis in _SYM_AXES.items():
        if getattr(sc, f"use_symmetry_{axis}"):
            return i
    return 0


def set_mirror(value, context=None):
    sc = (context or bpy.context).tool_settings.sculpt
    value = int(value)
    if value not in (0, 1, 2, 3):
        return False
    for i, axis in _SYM_AXES.items():
        setattr(sc, f"use_symmetry_{axis}", i == value)
    return True


def sculpt_defaults(context, brush_name=None):
    """Maya's factory Size (25, World) and the tool's Strength, the first time a brush is used in this file."""
    b = _brush(context)
    if b is None or b.get(DEFAULTS_PROP):
        return False
    title = BRUSH_TOOLS.get(brush_name or b.name)
    if title is None:
        return False
    scene = context.scene
    if not scene.get(DEFAULTS_PROP):
        ups = _ups(context)
        ups.use_unified_size = True
        ups.use_locked_size = 'SCENE'
        set_size(MAYA_SIZE, context)
        scene[DEFAULTS_PROP] = 1
    rows = {lab: v for lab, _k, v, _c, _h in reversed(ROWS[title])}      # the first row of a label wins
    if rows.get("Strength:") is not None:
        b.strength = float(rows["Strength:"]) / 100.0
    if "Spacing" in rows:
        b.stroke_method = 'SPACE' if rows["Spacing"] else 'DOTS'   # Maya Spacing off: a dab per mouse move
    b[DIRECTION_PROP] = b.direction        # the brush's own direction is Maya's (Invert off)
    b[DEFAULTS_PROP] = 1
    return True


# --- computed settings (nothing stored: each reads / writes the kit or Blender state) ---------------------------

def _enum_items(names):
    return [(n, n, "") for n in names]


_DEGREES_EP = ('1 Linear', '2', '3 Cubic', '3 Bezier', '5', '7')
_DEG_VALUE = {'1 Linear': 1, '2': 2, '3 Cubic': 3, '5': 5, '7': 7, '3': 3}
_TWISTS = ('Linear', 'Ease in', 'Ease out', 'Ease in out')


def _store_get(idname, name, default=None):
    try:
        return getattr(store(idname), name)
    except (AttributeError, RuntimeError):
        return default


def _store_set(idname, name, value):
    try:
        setattr(store(idname), name, value)
    except (AttributeError, RuntimeError, TypeError, ValueError):
        pass


def _deg_prop(idname, names):
    def get(self):
        d = _store_get(idname, "degree", 3)
        label = next((n for n in names if _DEG_VALUE.get(n) == d), names[-1] if d >= 3 else names[0])
        return names.index(label)

    def set(self, index):
        v = _DEG_VALUE.get(names[index])
        if v is not None:
            _store_set(idname, "degree", v)
    return EnumProperty(name="Curve degree", items=_enum_items(names), get=get, set=set)


def _sc_dir_get(self):
    b = _brush()
    return DIRECTIONS.index(_DIRECTION_OF.get(b.sculpt_plane, 'Averaged Normal')) if b is not None else 1


def _sc_dir_set(self, index):
    b = _brush()
    plane = _PLANE_OF.get(DIRECTIONS[index])
    if b is not None and plane is not None:
        b.sculpt_plane = plane


def _brush_bool(attr, invert=False, default=False):
    def get(self):
        b = _brush()
        return default if b is None else (bool(getattr(b, attr)) != invert)

    def set(self, value):
        b = _brush()
        if b is not None:
            setattr(b, attr, bool(value) != invert)
    return get, set


def _directions(b):
    """(Maya's direction, the inverted one) of the brush: its own direction when the Maya tool started it."""
    items = [i.identifier for i in b.bl_rna.properties["direction"].enum_items]
    own = b.get(DIRECTION_PROP)
    if own not in items:
        own = items[0] if items else None
    other = next((i for i in items if i != own), own)
    return own, other


def get_inverted(context=None):
    b = _brush(context)
    return b is not None and b.direction != _directions(b)[0]


def set_inverted(value, context=None):
    b = _brush(context)
    if b is None:
        return False
    own, other = _directions(b)
    if own is not None:
        b.direction = other if value else own
    return True


def _invert_get(self):
    return get_inverted()


def _invert_set(self, value):
    set_inverted(value)


def _spacing_on_get(self):
    b = _brush()
    return b is None or b.stroke_method == 'SPACE'


def _spacing_on_set(self, value):
    b = _brush()
    if b is not None:
        b.stroke_method = 'SPACE' if value else 'DOTS'


def _world_get(self):
    from ..operators import scene_axes
    axis, _sign = scene_axes.signed_to_yup(_store_get("allset.joint_tool", "secondary_world", "Z"),
                                           _store_get("allset.joint_tool", "secondary_sign", "+"))
    return "XYZ".index(axis)


def _world_set(self, index):
    _set_world("XYZ"[index], _world_sign())


def _world_sign():
    from ..operators import scene_axes
    return scene_axes.signed_to_yup(_store_get("allset.joint_tool", "secondary_world", "Z"),
                                    _store_get("allset.joint_tool", "secondary_sign", "+"))[1]


def _set_world(axis, sign):
    from ..operators import scene_axes
    b_axis, b_sign = scene_axes.signed_from_yup(axis, sign)
    _store_set("allset.joint_tool", "secondary_world", b_axis)
    _store_set("allset.joint_tool", "secondary_sign", b_sign)


def _sign_get(self):
    return 0 if _world_sign() == "+" else 1


def _sign_set(self, index):
    _set_world("XYZ"[_world_get(self)], "+" if index == 0 else "-")


def _spans_get(self):
    return max(0, min(int(_store_get("allset.ik_spline_handle", "spans", 1)) - 1, 3))


def _spans_set(self, index):
    _store_set("allset.ik_spline_handle", "spans", index + 1)


def _twist_get(self):
    return max(0, min(int(_store_get("allset.ik_spline_handle", "twist_type", 0)), 3))


def _twist_set(self, index):
    _store_set("allset.ik_spline_handle", "twist_type", index)


def _pencil_get(self):
    return 0 if bpy.context.scene.tool_settings.curve_paint_settings.curve_type == 'POLY' else 1


def _pencil_set(self, index):
    bpy.context.scene.tool_settings.curve_paint_settings.curve_type = 'POLY' if index == 0 else 'BEZIER'


def _set_none(fn, *args):
    fn(*args)          # a property setter returns None


class ALLSET_PG_uirest_ts(bpy.types.PropertyGroup):
    """Maya Tool Settings values computed from the kit / Blender state (WindowManager.allset_uirest_ts)."""
    sc_size: FloatProperty(name="Size", min=0.0001, soft_max=1000.0, precision=3,
                           get=lambda self: get_size(), set=lambda self, v: set_size(v),
                           description="Brush radius, in scene units (World) or screen pixels")
    sc_units: EnumProperty(name="Size Units", items=_enum_items(("World", "Screen Pixels")),
                           get=lambda self: int(get_screen_space()), set=lambda self, i: set_screen_space(i == 1))
    sc_strength: FloatProperty(name="Strength", min=0.0, max=1000.0, soft_max=100.0, precision=3,
                               get=lambda self: get_strength(), set=lambda self, v: set_strength(v))
    sc_invert: BoolProperty(name="Invert", get=_invert_get, set=_invert_set,
                            description="The brush works the other way (Blender: Subtract)")
    sc_direction: EnumProperty(name="Direction", items=_enum_items(DIRECTIONS), get=_sc_dir_get, set=_sc_dir_set,
                               description="Direction the brush moves vertices (Blender: Sculpt Plane; Center "
                                           "Normal, Vertex Normal, Forward and Right have no Blender plane)")
    sc_symmetry: EnumProperty(name="Symmetry", items=_enum_items(SYMMETRY),
                              get=lambda self: get_mirror(), set=lambda self, i: _set_none(set_mirror, i))
    sc_spacing_on: BoolProperty(name="Spacing", get=_spacing_on_get, set=_spacing_on_set)
    sc_steady: BoolProperty(name="Steady Stroke", get=_brush_bool("use_smooth_stroke")[0],
                            set=_brush_bool("use_smooth_stroke")[1])
    sc_update_plane: BoolProperty(name="Update Plane", get=_brush_bool("use_original_plane", True, True)[0],
                                  set=_brush_bool("use_original_plane", True, True)[1])
    jt_world: EnumProperty(name="Secondary Axis World Orientation", items=_enum_items("XYZ"),
                           get=_world_get, set=_world_set)
    jt_sign: EnumProperty(name="Sign", items=(("+", "+", ""), ("-", "-", "")), get=_sign_get, set=_sign_set)
    ep_degree: _deg_prop("allset.ep_curve_tool", _DEGREES_EP)
    cv_degree: _deg_prop("allset.cv_curve_tool", _DEGREES_EP)
    arc3_degree: _deg_prop("allset.arc3_tool", ('1 Linear', '3'))
    arc2_degree: _deg_prop("allset.arc2_tool", ('1 Linear', '3'))
    spl_spans: EnumProperty(name="Number of spans", items=_enum_items("1234"), get=_spans_get, set=_spans_set)
    spl_twist: EnumProperty(name="Twist type", items=_enum_items(_TWISTS), get=_twist_get, set=_twist_set)
    pencil_degree: EnumProperty(name="Curve degree", items=_enum_items(('1 Linear', '3')),
                                get=_pencil_get, set=_pencil_set)

    @classmethod
    def register(cls):
        bpy.types.WindowManager.allset_uirest_ts = bpy.props.PointerProperty(type=cls)
        from . import notices
        notices.PANEL_NOTICES.update(NOTICES)

    @classmethod
    def unregister(cls):
        from . import notices
        for key in NOTICES:
            notices.PANEL_NOTICES.pop(key, None)
        del bpy.types.WindowManager.allset_uirest_ts


# --- bindings: (tool, label) -> how the row is drawn ----------------------------------------------------------
# ("pg", prop): the computed setting above; ("store", op, prop): the tool's stored option; ("brush", prop): the
# active sculpt brush's own property; None (absent): greyed, the tooltip says why (REASONS).

_SCULPT_BIND = {"Size:": ("pg", "sc_size"), "Size Units:": ("pg", "sc_units"), "Strength:": ("pg", "sc_strength"),
                "Invert": ("pg", "sc_invert"), "Symmetry:": ("pg", "sc_symmetry"), "Spacing": ("pg", "sc_spacing_on"),
                "": ("brush", "spacing"), "Steady Stroke": ("pg", "sc_steady"),
                "Distance:": ("brush", "smooth_stroke_radius"), "Update Plane": ("pg", "sc_update_plane")}
_J = "allset.joint_tool"
_IK = "allset.ik_handle"
_SPL = "allset.ik_spline_handle"
BINDINGS = {
    "Joint Tool": {"Create IK handle": ("store", _J, "create_ik"), "Orient Joint to World:": ("store", _J, "orient_world"),
                   "Primary Axis:": ("fixed", "X"), "Secondary Axis:": ("store", _J, "secondary_axis"),
                   "Secondary Axis World Orientation:": ("pg", "jt_world"), "": ("pg", "jt_sign"),
                   "Auto orient secondary axis": ("store", _J, "auto_secondary"),
                   "Current solver:": ("store", _J, "ik_solver"), "Solver enable": ("store", _J, "ik_solver_enable"),
                   "Weight:": ("store", _J, "ik_weight")},
    "IK Handle Tool": {"Current solver:": ("store", _IK, "solver"), "Solver enable": ("store", _IK, "solver_enable"),
                       "Weight:": ("store", _IK, "weight")},
    "IK Spline Handle Tool": {"Root on curve": ("store", _SPL, "root_on_curve"),
                              "Auto parent curve": ("store", _SPL, "parent_curve"),
                              "Snap curve to root": ("store", _SPL, "snap_curve"),
                              "Auto create curve": ("store", _SPL, "create_curve"),
                              "Number of spans:": ("pg", "spl_spans"), "Twist type:": ("pg", "spl_twist")},
    "EP Curve Tool": {"Curve degree:": ("pg", "ep_degree"), "Knot spacing:": ("fixed", "Uniform")},
    "CV Curve Tool": {"Curve degree:": ("pg", "cv_degree"), "Knot spacing:": ("fixed", "Uniform")},
    "Three Point Arc Tool": {"Circular arc degree:": ("pg", "arc3_degree"),
                             "Sections:": ("store", "allset.arc3_tool", "sections")},
    "Two Point Arc Tool": {"Circular arc degree:": ("pg", "arc2_degree"),
                           "Sections:": ("store", "allset.arc2_tool", "sections")},
    "Pencil Curve Tool": {"Curve degree:": ("pg", "pencil_degree")},
}
for _t in SCULPT_BRUSHES:
    BINDINGS[_t] = dict(_SCULPT_BIND)
    if any(lab == "Direction:" and DIRECTIONS == tuple(c) for lab, _k, _v, c, _h in ROWS[_t]):
        BINDINGS[_t]["Direction:"] = ("pg", "sc_direction")

# why a Maya row is greyed: label -> (Blender's nearest, one line)
_STAMP = ("Texture panel", "Blender stamps a brush texture (Brush Settings > Texture), not Maya's stamp image")
_PRESSURE = ("Pressure toggles", "Blender's pen pressure scales size / strength from zero, no minimum")
REASONS = {
    "Buildup:": ("Accumulate", "Blender has no build-up rate; Advanced > Accumulate stacks dabs"),
    "Type:": ("sphere falloff", "Blender's brush falls off in a sphere (Falloff > Shape), no surface-only falloff"),
    "Snap to grid": ("Falloff curve", "Edit the falloff curve in Blender's Falloff panel"),
    "Min Brush Size:": _PRESSURE, "Min Brush Strength:": _PRESSURE,
    "Orient brush to surface": ("Cursor", "Blender always draws the brush cursor on the surface"),
    "Show frozen/masked": ("Overlays > Sculpt Mask", "Blender shows the mask through the viewport overlays"),
    "Show": ("Overlays > Wireframe", "Blender's wireframe display is a viewport overlay"),
    "Alpha": ("Overlays > Wireframe", "Blender's wireframe display is a viewport overlay"),
    "Whole Stroke": ("Original Plane", "Blender works out the plane per dab; Original Plane keeps the first one"),
    "Constraint:": ("Auto-Masking", "Blender limits a stroke with Auto-Masking, not Maya's constraints"),
    "Smooth Method": ("one shape", "Blender sculpts the mesh itself; there are no sculpt targets"),
    "Twist": ("Grab", "Blender's Grab brush doesn't twist"), "Grab Silhouette": ("Grab", "No silhouette grab in Blender"),
    "Follow Path": ("Snake Hook", "Blender's Snake Hook brush follows the stroke"),
    "Direction:": ("Grab", "Blender's Grab moves in the view plane"),
    "Paint Method:": ("Mask brush", "Blender's Mask brush paints; smooth the mask with Shift"),
    "Lock Shell Border": ("UV Editor", "Not a sculpting setting in Blender"),
    "X-Axis": ("Bone constraints", "Blender bones rotate freely; lock axes with Limit Rotation"),
    "Y-Axis": ("Bone constraints", "Blender bones rotate freely; lock axes with Limit Rotation"),
    "Z-Axis": ("Bone constraints", "Blender bones rotate freely; lock axes with Limit Rotation"),
    "Symmetry:": ("Skeleton > Mirror Joints", "The Joint Tool doesn't mirror while placing; mirror the chain after"),
    "Scale compensate": ("Inherit Scale", "Blender bones always take the parent's scale (Bone > Inherit Scale)"),
    "Auto joint limits": ("Limit Rotation", "No automatic joint limits in Blender"),
    "Variable Bone Radius Settings": ("Joint Size", "The kit sizes joints with Display > Joint Size"),
    "Projected Centering": ("click point", "The Joint Tool places joints where you click"),
    "Autopriority": ("constraint order", "Blender evaluates IK in constraint order"),
    "Snap enable": ("always", "The handle always starts at the end joint"),
    "Sticky": ("IK target", "Blender's IK holds the end where its target is"),
    "Priority:": ("constraint order", "Blender evaluates IK in constraint order"),
    "POWeight:": ("Pole target", "No position / orientation weight in Blender's IK"),
    "Short bone length:": ("Joint Size", "Blender draws a bone's size from its length"),
    "Short bone radius:": ("Joint Size", "Blender draws a bone's size from its length"),
    "Long bone length:": ("Joint Size", "Blender draws a bone's size from its length"),
    "Long bone radius:": ("Joint Size", "Blender draws a bone's size from its length"),
    "Auto create root axis": ("Parent", "Parent the chain under a new group yourself"),
    "Auto simplify curve": ("fit curve", "The kit's spline IK curve goes through the joints"),
    "Root twist mode": ("Twist", "Blender's Spline IK twists the whole chain"),
    "Knot spacing:": ("Uniform", "Blender NURBS curves have uniform knots only"),
}
for _lab in ("Use Stamp", "Orient to stroke", "Flip horizontally", "Flip vertically", "Draw Method:", "Randomize",
             "Rotation:", "Scale:", "X Position:", "Y Position:", "Horizontal Flip", "Vertical Flip"):
    REASONS[_lab] = _STAMP
_DEFAULT_REASON = ("not in Blender", "Blender's tool has no such setting")


def _key(title, label):
    return f"{title}/{label.rstrip(':') or 'value'}"


NOTICES = {f"{TS}/{_key(t, lab)}": REASONS.get(lab, _DEFAULT_REASON)
           for t in BINDINGS for lab, _k, _v, _c, _h in ROWS[ROW_SOURCE.get(t, t)]
           if lab not in BINDINGS[t] or lab == "Direction:" and "Direction:" not in BINDINGS[t]}

SECTIONS_SCULPT = (("Brush", ("Size:", "Size Units:", "Strength:", "Invert", "Smooth Method", "Twist", "Direction:",
                              "Symmetry:", "Constraint:", "Grab Silhouette", "Follow Path", "Update Plane",
                              "Whole Stroke", "Paint Method:", "Blend Shape Source:", "Target Source:",
                              "Clone Method:", "Hide Source", "Lock Shell Border")),
                   ("Stroke", ("Spacing", "", "Buildup:", "Steady Stroke", "Distance:")),
                   ("Falloff", ("Type:", "Snap to grid")),
                   ("Stylus Pressure", ("Min Brush Size:", "Min Brush Strength:")),
                   ("Stamp", ("Use Stamp", "Orient to stroke", "Flip horizontally", "Flip vertically", "Draw Method:",
                              "Randomize", "Rotation:", "Scale:", "X Position:", "Y Position:", "Strength:",
                              "Horizontal Flip", "Vertical Flip")),
                   ("Display", ("Orient brush to surface", "Show frozen/masked")),
                   ("Wireframe Display", ("Show", "Alpha")))


# --- drawing -------------------------------------------------------------------------------------------------

def _text(value):
    if isinstance(value, bool):
        return ""
    return str(value).strip()


def draw_row(layout, context, title, row, bound=True):
    from .tool_settings import _grey, _labelled
    label, kind, value, choices, heading = row
    if heading and heading != title:
        layout.label(text=heading)
    b = BINDINGS.get(title, {}).get(label) if bound else None
    if b is not None and b[0] == "brush" and _brush(context) is None:
        b = None
    if b is None:
        key = _key(title, label)
        if kind == "bool":
            _grey(_labelled(layout, ""), key, text=label, check=bool(value))
        elif label:
            _grey(_labelled(layout, label), key, text=_text(value) or " ")
        else:
            _grey(_labelled(layout, ""), key, text=_text(value) or " ")
        return
    if b[0] == "fixed":
        row_ = _labelled(layout, label)
        for c in choices:
            sub = row_.row()
            sub.enabled = c == b[1]
            sub.label(text=c, icon='RADIOBUT_ON' if c == b[1] else 'RADIOBUT_OFF')
        return
    owner = context.window_manager.allset_uirest_ts if b[0] == "pg" else (
        store(b[1], context) if b[0] == "store" else _brush(context))
    prop = b[-1]
    expand = kind == "radio"
    if kind == "bool":
        _labelled(layout, "").prop(owner, prop, text=label)
    else:
        _labelled(layout, label).prop(owner, prop, text="", expand=expand)


def draw_tool(layout, context, title):
    """The Maya rows of ``title`` (sculpting tools in Maya's frames)."""
    rows = ROWS[ROW_SOURCE.get(title, title)]
    if title not in SCULPT_BRUSHES:
        col = layout.column()
        for row in rows:
            draw_row(col, context, title, row)
        return
    from .maya_dock import section
    done = set()
    for name, labels in SECTIONS_SCULPT:
        mine = [(i, r) for i, r in enumerate(rows) if r[0] in labels and i not in done]
        if not mine:
            continue
        body = section(layout, f"allset_ts_uirest_{name.lower().replace(' ', '_')}", name,
                       default_closed=name not in ("Brush", "Stroke"))
        for i, r in mine:
            done.add(i)
            if body is not None:
                draw_row(body.column(), context, title, r, bound=not (name == "Stamp"))


def draw_head(layout, context, title):
    from .tool_settings import _grey
    row = layout.row(align=True)
    row.row().label(text=title)
    btn = row.row(align=True)
    btn.operator("allset.uirest_d_reset_tool", text="Reset Tool")
    _grey(btn, "Tool Help")


def draw_dock(layout, context):
    """Draw Maya's Tool Settings of the current sculpting / click tool; False when it isn't one of them."""
    title = current_title(context)
    if title is None:
        return False
    draw_head(layout, context, title)
    draw_tool(layout, context, title)
    return True


# --- Reset Tool --------------------------------------------------------------------------------------------------

def reset(context, title):
    """Maya's Reset Tool: the factory settings of ``title``."""
    if title in SCULPT_BRUSHES:
        b = _brush(context)
        if b is not None:
            set_inverted(False, context)
            for name in ("use_smooth_stroke", "use_original_plane", "spacing", "sculpt_plane",
                         "smooth_stroke_radius"):
                try:
                    setattr(b, name, b.bl_rna.properties[name].default)
                except (AttributeError, TypeError, ValueError):
                    pass
            b.pop(DEFAULTS_PROP, None)
        context.scene.pop(DEFAULTS_PROP, None)
        sculpt_defaults(context)           # Size 25 World, the tool's Strength and Spacing
        set_mirror(0, context)
        return True
    if title == "Pencil Curve Tool":
        context.scene.tool_settings.curve_paint_settings.curve_type = 'BEZIER'
        return True
    op = next((k for k, v in OP_TOOLS.items() if v == title), None)
    if op is None:
        return False
    last = store(op, context)
    for prop in last.bl_rna.properties:
        if prop.identifier != "rna_type" and not prop.is_readonly:
            last.property_unset(prop.identifier)
    return True


class ALLSET_OT_uirest_d_reset_tool(bpy.types.Operator):
    """Put this tool's settings back to Maya's factory values (Tool Settings: Reset Tool)"""
    bl_idname = "allset.uirest_d_reset_tool"
    bl_label = "Reset Tool"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        title = current_title(context)
        if title is None or not reset(context, title):
            return {'CANCELLED'}
        for area in context.screen.areas if context.screen else ():
            area.tag_redraw()
        return {'FINISHED'}


classes = (ALLSET_PG_uirest_ts, ALLSET_OT_uirest_d_reset_tool)
