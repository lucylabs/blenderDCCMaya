# SPDX-License-Identifier: GPL-3.0-or-later
"""#106: Maya option windows of the new Skin / Constrain commands.

Titles, buttons, labels and default values match the Maya option windows.
Fields the kit can't honour
are listed (``missing``), never faked.
"""

import bpy

from . import scene_axes, uifix_b_axes
from .option_windows import F, Window

WORLD_UP = ("Scene up", "Object up", "Object rotation up", "Vector", "None")


def _aim_like(op_name):
    def run(context, v):
        # rig_tools.aim takes the world up vector in the Y-up frame (the window's is in scene axes)
        return getattr(bpy.ops.allset, op_name)(
            'EXEC_DEFAULT', weight=v["weight"], aim_vector=v["aim_vector"], up_vector=v["up_vector"],
            world_up_type=v["world_up_type"], world_up_vector=scene_axes.to_yup(v["world_up_vector"]),
            world_up_object=v["world_up_object"])
    return run


def _aim_fields():
    from .option_windows_modify import FString
    # Maya's order: Weight first in the Normal / Tangent windows
    return [F("weight", "Weight:", "float", 1.0, lo=0.0, hi=1.0),
            F("aim_vector", "Aim vector:", "vec3", (1.0, 0.0, 0.0)),
            F("up_vector", "Up vector:", "vec3", (0.0, 0.0, 1.0)),      # the object's own Z = Maya's 0 1 0 (Y-up)
            F("world_up_type", "World up type:", "enum", "Vector", items=WORLD_UP),
            # a world direction in scene axes (default 0 0 1 = the scene's up; 0 1 0 with the Y-up display)
            F("world_up_vector", "World up vector:", "vec3", (0.0, 0.0, 1.0), old=scene_axes.old_vector),
            FString("world_up_object", "World up object:")]




def _up_object_enabled(values, name):
    # Maya greys World up object unless the up type uses it, World up vector for Scene up / Object up / None
    if name == "world_up_object":
        return values["world_up_type"] in ("Object up", "Object rotation up")
    if name == "world_up_vector":
        return values["world_up_type"] in ("Vector", "Object rotation up")
    return True

# Maya's order (GUI Maya 2027.3: Point, Aim, Orient, Scale, ...); Point starts unchecked there (All is on)
REMOVE_TYPES = (("point", "Point constraint"), ("aim", "Aim constraint"), ("orient", "Orient constraint"),
                ("scale", "Scale constraint"), ("parent", "Parent constraint"), ("geometry", "Geometry constraint"),
                ("normal", "Normal constraint"), ("tangent", "Tangent constraint"),
                ("pole_vector", "Pole vector constraint"))


def _run_remove(context, v):
    kw = {k: v[k] for k, _l in REMOVE_TYPES}
    return bpy.ops.allset.remove_constraint_target('EXEC_DEFAULT', remove_all=v["remove_all"], **kw)


def _run_axes(context, v):
    return bpy.ops.allset.modify_constraint_axes('EXEC_DEFAULT', x=v["x"], y=v["y"], z=v["z"],
                                                maintain_offset=v["maintain_offset"])


def _run_substitute(context, v):
    return bpy.ops.allset.substitute_geometry('EXEC_DEFAULT', reweight_distance=v["reweight_distance"],
                                             retain_old=v["retain_old"], disable_non_skin=v["disable_non_skin"])


WINDOWS = [
    # Normal Constraint Options (default aim 1 0 0, up 0 1 0, world up Vector 0 1 0, weight 1)
    Window("normal_constraint", "Normal Constraint Options", "Add", ("allset.normal_constraint", {}), _aim_fields(),
           _aim_like("normal_constraint"), paths=("Constrain/Normal",), enabled=_up_object_enabled,
           yup_axes=uifix_b_axes.local_vectors("aim_vector", "up_vector")),
    Window("tangent_constraint", "Tangent Constraint Options", "Add", ("allset.tangent_constraint", {}),
           _aim_fields(), _aim_like("tangent_constraint"), paths=("Constrain/Tangent",), enabled=_up_object_enabled,
           yup_axes=uifix_b_axes.local_vectors("aim_vector", "up_vector")),
    # Remove Target Options: all targets, every type, Maintain offset off
    Window("remove_constraint_target", "Remove Target Options", "Remove", ("allset.remove_constraint_target", {}),
           [F("remove_all", "Constraint type:", "bool", True, text="All")]
           + [F(k, "", "bool", k != "point", text=label) for k, label in REMOVE_TYPES],
           _run_remove, paths=("Constrain/Remove Target",),
           missing=("Point on poly constraint (the kit's is a Shrinkwrap = Geometry)", "Maintain offset")),
    # Modify Constrained Axis Options: X / Y / Z on, Maintain offset off
    Window("modify_constraint_axes", "Modify Constrained Axis Options", "Modify",
           ("allset.modify_constraint_axes", {}),
           [F("x", "Constrain:", "bool", True, text="X"), F("y", "", "bool", True, text="Y"),
            F("z", "", "bool", True, text="Z"), F("maintain_offset", "", "bool", False, text="Maintain offset")],
           _run_axes, paths=("Constrain/Modify Constrained Axis...",),
           yup_axes=lambda v, _shown: scene_axes.old_swap(v, "y", "z")),      # Channel Box axes (Y-up: Maya's)
    # Substitute Geometry Options
    Window("substitute_geometry", "Substitute Geometry Options", "Substitute Geometry",
           ("allset.substitute_geometry", {}),
           [F("retain_old", "", "bool", False, text="Retain old geometry"),
            F("disable_non_skin", "", "bool", False, text="Disable non-skin deformers"),
            F("reweight_distance", "Re-weighting distance tolerance:", "float", 1.0, lo=0.0, hi=10.0)],
           _run_substitute, paths=("Skin/Substitute Geometry",),
           missing=("Move new geometry to a layer", "Move old geometry to a layer")),
]
