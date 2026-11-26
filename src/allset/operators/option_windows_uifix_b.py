# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya option windows of the uifix lane (rigging / animation option windows); same spec as
operators/option_windows_spec.py. Titles, labels, order, defaults and choices follow GUI Maya 2027.3 (parity/ui
recordings).

- Key > Set Key / Set Breakdown Key: Maya's two windows (Set keys on / Set breakdowns on: every keyable attribute or
  the current manipulator's channels; Hierarchy and Channels apply to "All keyable attributes" only and are greyed
  otherwise, like Maya's).
"""

import bpy

from .option_windows import F, Window  # noqa: F401

# --- Key > Set Key / Set Breakdown Key ---------------------------------------------------------------

KEYS_ON = ("All manipulator handles and keyable attributes", "All keyable attributes", "All manipulator handles",
           "Current manipulator handle")
BREAKDOWNS_ON = KEYS_ON[1:]
# the transform tools' channels (Maya: the manipulator's handles); the Universal Manipulator keys all three
_TOOL_CHANNELS = {"builtin.move": ("tx", "ty", "tz"), "builtin.rotate": ("rx", "ry", "rz"),
                  "builtin.scale": ("sx", "sy", "sz"), "builtin.scale_cage": ("sx", "sy", "sz"),
                  "builtin.transform": ("tx", "ty", "tz", "rx", "ry", "rz", "sx", "sy", "sz")}


def manipulator_channels(context):
    """The Channel Box keys of the current transform tool's manipulator, or None (no manipulator tool)."""
    ws = context.workspace
    tool = ws.tools.from_space_view3d_mode(context.mode, create=False) if ws is not None else None
    return _TOOL_CHANNELS.get(tool.idname if tool is not None else None)


def set_key(context, breakdown, keys_on, hierarchy="Selected", channels="All keyable"):
    """Maya Set Key / Set Breakdown with the window's values. Count of channels keyed."""
    from . import time_keys
    from .option_windows import _with_hierarchy
    keytype = 'BREAKDOWN' if breakdown else 'KEYFRAME'
    if keys_on in ("All manipulator handles", "Current manipulator handle"):
        only = manipulator_channels(context)
        if only is None:
            raise RuntimeError("No manipulator handles to key: pick the Move, Rotate or Scale Tool.")
        cb = time_keys._cb()
        n = 0
        for node in time_keys.nodes(context):
            for key in only:
                if cb.is_keyable(node, key):
                    n += bool(cb.keyframe(node, key, keytype))
        return n
    if keys_on == KEYS_ON[0]:
        return time_keys.set_key(context, breakdown)          # S: every keyable attribute (manipulators' too)

    def go():
        if channels != "From Channel Box":
            return time_keys.set_key(context, breakdown)
        cb = time_keys._cb()
        picked = cb.selected_channels(context)
        if not picked:
            return time_keys.set_key(context, breakdown)          # nothing picked in the Channel Box: every channel
        n = 0
        for node in time_keys.nodes(context):
            for key in picked:
                if cb.has_channel(node, key) and cb.is_keyable(node, key):
                    n += bool(cb.keyframe(node, key, keytype))
        return n
    return _with_hierarchy(context, hierarchy == "Below", go)


def _run_key(breakdown):
    def run(context, v):
        n = set_key(context, breakdown, v["keys_on"], v["hierarchy"], v["channels"])
        if not n:
            raise RuntimeError("Nothing keyable selected")
        for area in context.screen.areas if context.screen else ():
            area.tag_redraw()
        return {'FINISHED'}
    return run


def _key_enabled(values, name):
    # Maya greys Hierarchy / Channels unless the keys go on every keyable attribute
    return name not in ("hierarchy", "channels") or values["keys_on"] == "All keyable attributes"


def _scope_fields():
    return [F("hierarchy", "Hierarchy:", "enum", "Selected", items=("Selected", "Below")),
            F("channels", "Channels:", "enum", "All keyable", items=("All keyable", "From Channel Box"))]


_KEY_MISSING = ("Control points (Blender animates no vertices: shape keys are the Shapes)",
                "Shapes (the object's own channels are keyed)")

WINDOWS = [
    # before Set Key's window: its action (allset.set_key, any props) would match a breakdown action too
    Window("set_breakdown", "Set Breakdown Options", "Set Breakdown", ("allset.set_key", {"breakdown": True}), [
        F("keys_on", "Set breakdowns on:", "enum", BREAKDOWNS_ON[0], items=BREAKDOWNS_ON)] + _scope_fields(),
        _run_key(True), paths=("Key/Set Breakdown Key",), enabled=_key_enabled,
        missing=("Set breakdowns at: Prompt (keys go at the current time)",) + _KEY_MISSING),
    Window("set_key", "Set Key Options", "Set Key", ("allset.set_key", {}), [
        F("keys_on", "Set keys on:", "enum", KEYS_ON[0], items=KEYS_ON)] + _scope_fields(),
        _run_key(False), paths=("Key/Set Key",), enabled=_key_enabled,
        missing=("Set keys at: Prompt (keys go at the current time)", "Set IK/FK keys (no IK/FK blend keys)",
                 "Set FullBodyIK keys (Blender has no HumanIK)",
                 "Set key preserves curve shape (Blender's auto handles reshape the curve)") + _KEY_MISSING),
]


# --- Skin / Skeleton / Constrain / Deform option boxes that showed Adjust Last Operation or a generic window ----------

def _op_run(op_id, **fixed):
    """A window run: the operator with the window's values (``fixed`` = name -> value, or name -> fn(values))."""
    def run(context, v):
        mod, name = op_id.split(".")
        kw = {k: (f(v) if callable(f) else f) for k, f in fixed.items()}
        return getattr(getattr(bpy.ops, mod), name)('EXEC_DEFAULT', **kw)
    return run


def _plain(key, title, button, op_id, path, missing=(), **props):
    """A Maya option window without fields (Maya shows only the command and Apply / Close)."""
    return Window(key, title, button, (op_id, dict(props)), [], _op_run(op_id, **props), paths=(path,),
                  missing=missing)


def _run_geometry(context, v):
    return bpy.ops.allset.constrain('EXEC_DEFAULT', type='SHRINKWRAP', weight=v["weight"], maintain_offset='OFF')


_ANIM_LAYER = ("Animation Layer", "Set layer to override")
_SMOOTH_METHOD = "Method: Skin Tools only (Legacy)"


def _signed_world(values, shown):
    from . import scene_axes
    a, s = values.get("world_axis"), values.get("world_sign")
    if a in ("X", "Y", "Z") and s in ("+", "-"):
        conv = scene_axes.signed_to_yup if shown else scene_axes.signed_from_yup
        values["world_axis"], values["world_sign"] = conv(a, s)


def _mirror_joint_windows():
    from . import scene_axes
    return [
        # Skeleton > Mirror Joints: Maya Mirror across XY = the scene's XZ (Blender's front-back plane, Y-up display)
        Window("mirror_joints", "Mirror Joint Options", "Mirror", ("allset.mirror_joints", {}), [
            F("plane", "Mirror across:", "enum", "XZ", items=("XY", "YZ", "XZ"), old=scene_axes.old_plane),
            F("function", "Mirror function:", "enum", "Behavior", items=("Behavior", "Orientation")),
            F("search", "Search for:", "string", ""),
            F("replace", "Replace with:", "string", "")],
            _op_run("allset.mirror_joints", plane=lambda v: v["plane"], function=lambda v: v["function"].upper(),
                    search=lambda v: v["search"], replace=lambda v: v["replace"]),
            paths=("Skeleton/Mirror Joints",)),
    ]


WINDOWS += [
    Window("geometry_constraint", "Geometry Constraint Options", "Add", None, [
        F("weight", "Weight:", "float", 1.0, lo=0.0, hi=1.0)], _run_geometry, paths=("Constrain/Geometry",)),
    # the kit's Point On Poly is the Geometry constraint (a Shrinkwrap onto the surface)
    Window("point_on_poly_constraint", "Point On Poly Constraint Options", "Add", None, [
        F("weight", "Weight:", "float", 1.0, lo=0.0, hi=1.0)], _run_geometry, paths=("Constrain/Point On Poly",),
        missing=("Maintain offset", "Offset (Blender's Shrinkwrap keeps none)") + _ANIM_LAYER
        + ("Constraint axes: All / X / Y / Z (always All)",)),
    Window("closest_point", "Closest Point On Options", "Apply and Close", ("allset.closest_point", {}), [],
           _op_run("allset.closest_point"), paths=("Constrain/Closest Point",),
           missing=("Input Position Locator / Closest Position Locator (both are always made)",)),
    Window("connect_joint", "Connect Joint Options", "Connect", ("allset.connect_joint", {}), [
        F("mode", "Mode:", "enum", "Connect joint", items=("Connect joint", "Parent joint"))],
        _op_run("allset.connect_joint", mode=lambda v: 'PARENT' if v["mode"] == "Parent joint" else 'CONNECT'),
        paths=("Skeleton/Connect Joint",)),
    Window("prune_small_weights", "Prune Small Weights Options", "Prune", ("allset.prune_small_weights", {}), [
        F("below", "Prune below:", "float", 0.01, lo=0.0, hi=1.0)],
        _op_run("allset.prune_small_weights", below=lambda v: v["below"]), paths=("Skin/Prune Small Weights",)),
    Window("smooth_skin_weights", "Smooth Skin Weights Options", "Smooth", ("allset.smooth_skin_weights", {}), [
        F("intensity", "Intensity:", "float", 0.3, lo=0.0, hi=1.0),
        F("iterations", "Iterations:", "int", 1, lo=1, hi=100),
        F("limit", "Influences Limit:", "int", 0, lo=0, hi=30),
        F("existing_only", "Weight Bleeding:", "bool", False, text="Only adjust existing vertex influences"),
        F("isolate", "Isolation:", "bool", False, text="Limit to component selection")],
        _op_run("allset.smooth_skin_weights", intensity=lambda v: v["intensity"],
                iterations=lambda v: v["iterations"], limit=lambda v: v["limit"],
                existing_only=lambda v: v["existing_only"], isolate=lambda v: v["isolate"]),
        paths=("Skin/Smooth Skin Weights",),
        missing=(_SMOOTH_METHOD, "Volume Smoothing: Smooth across gaps and thin surfaces")),
    Window("pose_interpolator_create", "Create Pose Interpolator Options", "Apply and Close",
           ("allset.pose_interpolator_create", {}), [
               F("neutral", "Add Neutral Poses", "bool", True),
               F("twist_axis", "Driver Twist Axis", "enum", "X Axis", items=("X Axis", "Y Axis", "Z Axis"))],
           _op_run("allset.pose_interpolator_create", neutral=lambda v: v["neutral"],
                   twist_axis=lambda v: v["twist_axis"][0]),
           paths=("Deform/Pose Space Deformation/Create Pose Interpolator",)),
    Window("skin_layers_init", "Initialize Skin Layers Options", "Initialize", ("allset.skin_layers_init", {}), [],
           _op_run("allset.skin_layers_init"), paths=("Skin/Initialize Skin Layers",),
           missing=("Skin Clusters: All Skin Clusters (the selected skin)",)),
    Window("skin_layers_delete", "Delete Skin Layers Options", "Delete Layers", ("allset.skin_layers_delete", {}), [],
           _op_run("allset.skin_layers_delete"), paths=("Skin/Delete Skin Layers",),
           missing=("Skin Clusters: All Skin Clusters (the selected skin)",)),
    _plain("copy_vertex_weights", "Copy Vertex Weights Options", "Copy Vertex Weights", "allset.copy_vertex_weights",
           "Skin/Copy Vertex Weights"),
    _plain("paste_vertex_weights", "Paste Vertex Weights Options", "Paste Vertex Weights",
           "allset.paste_vertex_weights", "Skin/Paste Vertex Weights"),
    _plain("remove_influence", "Remove Influence Options", "Remove", "allset.remove_influence",
           "Skin/Edit Influences/Remove Influence"),
    _plain("remove_unused_influences", "Remove Unused Influences Options", "Remove",
           "allset.remove_unused_influences", "Skin/Edit Influences/Remove Unused Influences"),
    _plain("go_to_bind_pose", "Go To Bind Pose Options", "Go To Bind Pose", "allset.go_to_bind_pose",
           "Skin/Go to Bind Pose"),
    _plain("hammer_weights", "Hammer Skin Weights Options", "Hammer", "allset.hammer_weights",
           "Skin/Hammer Skin Weights"),
    _plain("reset_skin_weights", "Reset Default Weights Options", "Reset Default", "allset.reset_skin_weights",
           "Skin/Reset Default Weights"),
    _plain("skin_normalize_off", "Disable Weight Normalization Options", "Disable Normalization",
           "allset.skin_normalize_mode", "Skin/Normalize Weights/Disable Weight Normalization", mode='NONE'),
    _plain("skin_normalize_post", "Enable Weight Post Normalization Options", "Enable Post Normalization",
           "allset.skin_normalize_mode", "Skin/Normalize Weights/Enable Weight Post Normalization", mode='POST'),
    _plain("skin_normalize_on", "Enable Weight Normalization Options", "Enable Normalization",
           "allset.skin_normalize_mode", "Skin/Normalize Weights/Enable Weight Normalization", mode='INTERACTIVE'),
    _plain("normalize_weights", "Normalize Weights Options", "Normalize", "object.vertex_group_normalize_all",
           "Skin/Normalize Weights/Normalize Weights"),
] + _mirror_joint_windows() + [
    # Skeleton > Orient Joint (the Toggle / Modify / Freeze buttons of Maya's window are Skeleton menu items here)
    Window("orient_joint", "Orient Joint Options", "Orient", ("allset.orient_joint", {}), [
        F("to_world", "Orient Joint to World:", "bool", False),
        F("primary", "Primary Axis:", "enum", "X", items=("X", "Y", "Z")),
        F("secondary", "Secondary Axis:", "enum", "Y", items=("X", "Y", "Z", "None")),
        F("world_axis", "Secondary Axis World Orientation:", "enum", "Z", items=("X", "Y", "Z")),
        F("world_sign", "", "enum", "+", items=("+", "-")),
        # labelled (not check box text): Maya's unlabelled sign menus must not pair with them
        F("auto_secondary", "Auto orient secondary axis", "bool", True),
        F("children", "Orient children of selected joints", "bool", True)],
        _op_run("allset.orient_joint", to_world=lambda v: v["to_world"], primary=lambda v: v["primary"],
                secondary=lambda v: _secondary(v),
                world=lambda v: "NONE" if v["secondary"] == "None" else v["world_axis"] + v["world_sign"],
                auto_secondary=lambda v: v["auto_secondary"], children=lambda v: v["children"]),
        paths=("Skeleton/Orient Joint",),
        enabled=lambda values, name: (not values["to_world"] or name in ("to_world", "children")) and not (
            values["secondary"] == "None" and name in ("world_axis", "world_sign", "auto_secondary")),
        missing=("Primary Axis: - (the primary axis points down the chain)",
                 "Reorient the local scale axes (a bone has no separate scale axes)"),
        # the world orientation is a scene direction: Maya's Y + = the scene's up (Blender Z +) with the Y-up display
        yup_axes=_signed_world),
]


def _secondary(v):
    """Secondary Axis None: Maya picks the secondary axis itself (the next axis after the primary: X -> xyz,
    Y -> yzx, Z -> zxy) with no world orientation (sao none)."""
    if v["secondary"] != "None":
        return v["secondary"]
    return {"X": "Y", "Y": "Z", "Z": "X"}[v["primary"]]


# --- Deform > Blend Shape > Add (coordinator, uifix) -----------------------------------------------------------------

def _run_blend_shape_add(context, v):
    """Maya's Add Blend Shape Target: the selected targets become new targets of the base's (last picked) blend
    shape; Specify node = only when the base's blend shape node has that name."""
    base = context.active_object
    if base is None or base.type != 'MESH' or base.data.shape_keys is None:
        return "Select the target shapes, then the base object with a blend shape node last."
    node = v["node"].strip()
    if v["specify"]:
        if not node:
            return "Specify the blendShape node."
        if base.data.shape_keys.name != node:
            return f"{node} is not a blendShape node of {base.name}."
    return bpy.ops.allset.blend_shape('EXEC_DEFAULT', node_name="", origin='LOCAL',
                                      check_topology=v["check_topology"], delete_targets=False)


WINDOWS.append(Window("blend_shape_add", "Add Blend Shape Target Options", "Apply and Close", None, [
    F("specify", "Specify node:", "bool", False),
    F("node", "BlendShape node:", "string", ""),
    F("check_topology", "", "bool", True, text="Check topology", heading="Target shape options:")],
    _run_blend_shape_add, paths=("Deform/Blend Shape#2/Add",),
    enabled=lambda values, name: name != "node" or values["specify"],
    missing=("Existing nodes (a Blender mesh has one blend shape: its shape keys)",
             "Add in-between target / Target index / In-between weight (shape keys have no in-betweens)",
             "Post-Deformation: Tangent Space / Transform Space, Transform Name")))
