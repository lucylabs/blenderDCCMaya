# SPDX-License-Identifier: GPL-3.0-or-later
"""Y-up display of a node's own axes in the option windows (Aim / Normal / Tangent Constraint Aim and Up vectors,
Attach to Motion Path Front and Up axis): with the Y-up display the windows show and take Maya's numbers (Maya's
default Up vector 0 1 0 = the object's up, Blender's local Z), like ``maya.cmds`` (``cmds_constraints._local``);
with the Z-up display they stay Blender's local axes (#453). ``Window.yup_axes`` callbacks: ``shown`` True = the
Blender-axis defaults -> what the window shows, False = the shown values -> Blender axes when the command runs."""

from . import scene_axes


def local_vectors(*names):
    def convert(values, shown):
        for name in names:
            v = values.get(name)
            if isinstance(v, (list, tuple)) and len(v) == 3:
                values[name] = tuple(c + 0.0 for c in (scene_axes.to_yup(v) if shown else scene_axes.from_yup(v)))
    return convert


def local_axes(*pairs):
    """(axis field, inverse field) pairs: Maya Y = Blender Z, Maya Z = Blender -Y (the inverse flips)."""
    def convert(values, shown):
        for axis, inverse in pairs:
            a = values.get(axis)
            if a == "Y":
                values[axis] = "Z"
                if shown:
                    values[inverse] = not values.get(inverse, False)
            elif a == "Z":
                values[axis] = "Y"
                if not shown:
                    values[inverse] = not values.get(inverse, False)
    return convert


def joint_numbers(v):
    """A joint's vector the window turned into Blender axes -> the joint's own (Maya) numbers again (a joint's axes
    are Maya's in both displays: rig_tools.local_axis)."""
    return tuple(c + 0.0 for c in scene_axes.to_yup(v)) if scene_axes.yup() else tuple(v)
