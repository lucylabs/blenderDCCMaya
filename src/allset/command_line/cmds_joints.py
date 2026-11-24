# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: ``joint`` (a bone of a kit skeleton named ``jointN`` scene-wide, under the selected joint or
in a new skeleton; -p / -r / -n / -rad, -q / -e) and the joint helpers the DAG commands use: getAttr on a joint
(``_joint_attr``), selecting and deleting joints. Joint lookup: cmds_rig_common.py; skeleton building:
operators/joint_tool.py; re-exported by cmds_rig.py."""

import bpy
from mathutils import Matrix, Vector

from .cmds_shim import (_Flags, _flatten, _selection, _view_layer, _to_bu, _from_bu, _from_rad, linear_factor,
                        from_maya, matrix_to_maya, to_maya)
from .cmds_rig_common import (JOINT_RADIUS, JOINT_ORIENT, _KEY, _cb, _taken_names, _channel_values, find_joint,
                              maya_euler, joint_world, joint_rotate_local, rest_turn)


def _joint_attr(arm, bone, attr, time=None):
    """getAttr on a joint (translate / rotate / scale / radius / jointOrient / visibility)."""
    _view_layer()
    vals = _channel_values(arm, joint_rotate_local(arm, bone))
    comp = {"translate": "t", "t": "t", "rotate": "r", "r": "r", "scale": "s", "s": "s"}
    if attr in comp:
        return [tuple(vals[comp[attr] + a] for a in "xyz")]
    key = _KEY.get(attr, attr)
    if key in vals:
        return vals[key]
    if attr in ("radius", "rad"):
        return float(bone.get(JOINT_RADIUS, 1.0))
    if attr in ("jointOrient", "jo"):
        jo = bone.get(JOINT_ORIENT, (0.0, 0.0, 0.0))
        return [tuple(_from_rad(float(x)) for x in jo)]
    if attr in ("jointOrientX", "jox", "jointOrientY", "joy", "jointOrientZ", "joz"):
        jo = bone.get(JOINT_ORIENT, (0.0, 0.0, 0.0))
        return _from_rad(float(jo["XYZ".index(attr[-1].upper())]))
    if attr in ("visibility", "v"):
        return not bone.hide
    from .cmds_rig_ops3 import NOT_HANDLED, get_joint_attr     # side / type / otherType / drawLabel / preferredAngle
    res = get_joint_attr(arm, bone, attr)
    if res is not NOT_HANDLED:
        return res
    raise ValueError(f"No attribute '{attr}' on {bone.name}")


def _joint_name(name):
    from ..operators import joints, naming
    taken = _taken_names()
    if name:
        if name not in taken:
            return str(name)
        base = naming.base_name(str(name))
        return f"{base}{naming.next_number(base, taken)}"
    return joints.next_joint_name(extra=taken)


def _selected_joint(context):
    """(armature, bone name) of the selected (lead) joint, else None."""
    act = context.view_layer.objects.active
    if act is None or act.type != 'ARMATURE' or act.mode != 'POSE' or not act.select_get():
        return None
    cb = _cb()
    picked = [pb for pb in act.pose.bones if cb.bone_selected(pb)]
    if not picked:
        return None
    active = act.data.bones.active
    lead = next((pb for pb in picked if active is not None and pb.name == active.name), picked[-1])
    return act, lead.name


def _object_mode(context):
    act = context.view_layer.objects.active
    if act is not None and act.mode != 'OBJECT':
        with context.temp_override(active_object=act, object=act):
            bpy.ops.object.mode_set(mode='OBJECT')


def joint(*args, **kwargs):
    """``joint -p x y z`` = Skeleton > Create Joints for one click: a joint at the world position ``p`` under the
    selected joint (a new skeleton when no joint is selected; a selected transform becomes the new skeleton's parent,
    the joint keeping its world position). Maya names (joint1, -n tip), radius 1, jointOrient 0 0 0 (no auto orient);
    the new joint is the selection (pose mode). Returns its name (a string)."""
    from ..operators import joints, parenting
    f = _Flags("joint", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    pos = f.get("position", "p")
    name = f.get("name", "n")
    rad = f.get("radius", "rad")
    relative = f.get("relative", "r", False)
    f.get("absolute", "a", False)
    f.get("zeroScaleOrient", "zso", False)
    f.get("scaleCompensate", "sc", True)
    oj = f.get("orientJoint", "oj")
    sao = f.get("secondaryAxisOrient", "sao")
    aos = f.get("autoOrientSecondaryAxis", "aos", False)
    children = f.get("children", "ch", False)
    spa = f.get("setPreferredAngles", "spa", False)
    apa = f.get("assumePreferredAngles", "apa", False)
    f.done()
    context = bpy.context
    if query or edit:
        names = [str(n) for n in _flatten(args)]
        hit = find_joint(names[0]) if names else (lambda s: find_joint(s[1]) if s else None)(_selected_joint(context))
        if hit is None:
            raise RuntimeError("joint: no joint given")
        arm, bone = hit
        if query:
            if rad:
                return float(bone.get(JOINT_RADIUS, 1.0))
            if pos:
                _view_layer()
                return [_from_bu(x) for x in to_maya(joint_world(arm, bone).translation)]
            if name:
                return bone.name
            raise TypeError("joint -query needs -position, -radius or -name")
        if rad is not None:
            bone[JOINT_RADIUS] = float(rad)
        if oj is not None:
            _orient(context, arm, bone.name, str(oj), sao, bool(aos), bool(children))
        if spa or apa:                    # Skeleton > Set / Assume Preferred Angle
            from .cmds_rig_ops3 import joint_preferred
            joint_preferred([(arm, bone)], set_=bool(spa), assume=bool(apa), children=bool(children))
        return None
    if args:
        raise TypeError("joint takes no objects (it works on the selection)")
    _view_layer()
    point = from_maya([_to_bu(float(x)) for x in pos]) if pos is not None else Vector()
    picked = _selected_joint(context)
    under = None
    if picked is None:
        sel = _selection()
        if sel and sel[-1].type != 'ARMATURE':
            under = sel[-1]
    jname = _joint_name(name)
    if picked is not None:
        arm, parent = picked
        if relative:
            point = joint_world(arm, arm.data.bones[parent]).translation + point
        for o in [o for o in context.view_layer.objects if o is not None and o.select_get()]:
            if o is not arm:
                o.select_set(False)
        context.view_layer.objects.active = arm
        with context.temp_override(active_object=arm, object=arm):
            bpy.ops.object.mode_set(mode='EDIT')
    else:
        _object_mode(context)
        arm, parent = joints.new_skeleton(context), None
    made = joints.add_joint(arm, point, parent, length=linear_factor())
    ebs = arm.data.edit_bones
    if made == parent:                     # Maya makes a joint on its parent's position too
        eb = ebs.new(jname)
        eb.head = arm.matrix_world.inverted() @ point
        eb.tail = eb.head + Vector((0.0, 0.0, linear_factor()))
        eb.parent = ebs[parent]
    else:
        ebs[made].name = jname
    with context.temp_override(active_object=arm, object=arm):
        joints.finish(context, arm, [jname])
    bone = arm.data.bones[jname]
    if rad is not None:
        bone[JOINT_RADIUS] = float(rad)
    bone[JOINT_ORIENT] = (0.0, 0.0, 0.0)
    if under is not None:
        _view_layer()
        parenting.set_parent_maya(arm, under)
    _view_layer()
    return jname


_SAO = {"xup": ("X", "+"), "xdown": ("X", "-"), "yup": ("Y", "+"), "ydown": ("Y", "-"), "zup": ("Z", "+"),
        "zdown": ("Z", "-")}


def _orient(context, arm, name, oj, sao, aos, children):
    """``joint -e -oj xyz -sao yup [-ch] [-aos]`` = Skeleton > Orient Joint (``joints.orient``) on joint ``name``
    (``-ch`` and its children). ``-sao`` is in Maya's axes (Y-up display: yup = the scene's up, Blender +Z);
    without it the secondary axis follows the bend alone; ``-oj none`` = Orient Joint to World."""
    from .. import axis_display
    from ..operators import joints, scene_axes
    oj = oj.lower()
    if oj != "none" and (len(oj) != 3 or set(oj) != set("xyz")):
        raise RuntimeError(f"joint: invalid -orientJoint '{oj}' (xyz, yzx, zxy, zyx, yxz, xzy or none)")
    key = "none" if sao is None else str(sao).lower()
    if key != "none" and key not in _SAO:
        raise RuntimeError(f"joint: invalid -secondaryAxisOrient '{sao}' (xup, xdown, yup, ydown, zup, zdown, none)")
    if key == "none":
        scene_sao = "NONE"
    else:
        axis, sign = _SAO[key]
        if axis_display.on():
            axis, sign = scene_axes.signed_from_yup(axis, sign)
        scene_sao = axis + sign
    if context.view_layer.objects.active is not arm or context.mode not in ('OBJECT', 'POSE'):
        _object_mode(context)                  # the joints' selection (pose mode on this skeleton) stays
        context.view_layer.objects.active = arm
    skipped = []
    with context.temp_override(active_object=arm, object=arm):
        joints.orient(arm, [name], scene_sao, children, oj, aos, skipped)
    # the kit's new Maya frames (joint_frames.maya_bone_frame) -> the jointOrients the shim's joints read, parents
    # first (a joint's axes = its parents' jointOrients x its own: cmds_rig_common.rest_turn)
    maya_world = joints.armature_world(arm).inverted()
    bone = arm.data.bones[name]
    done = {n for n, _why in skipped}
    for b in sorted([bone, *(bone.children_recursive if children else ())], key=lambda b: len(b.parent_recursive)):
        if b.name in done:
            continue
        axes = joints.maya_bone_frame(b) @ maya_world               # armature space, world-aligned = identity
        parent = rest_turn(b.parent) if b.parent is not None else Matrix.Identity(3)
        local = matrix_to_maya((parent.inverted() @ axes).to_4x4()).to_3x3()
        b[JOINT_ORIENT] = tuple(maya_euler(local))         # Maya's angles: the middle one within +-90
    if skipped:                              # Maya warns and orients the others (allset.orient_joint's lines)
        from .runner import message
        for jname, why in skipped:
            message("WARNING", f"Skipping {jname}: {why}")
        message("WARNING", f"Cannot perform joint orientation. Transform {skipped[0][0]} has non-zero rotations.")
    _view_layer()


def _select_joints(names, add=False):
    context = bpy.context
    hits = [find_joint(n) for n in names]
    arm = hits[-1][0]
    act = context.view_layer.objects.active
    if act is not None and act is not arm and act.mode != 'OBJECT':
        _object_mode(context)
    if not add:
        for o in context.view_layer.objects:
            if o is not None and o is not arm and o.select_get():
                o.select_set(False)
    arm.select_set(True)
    context.view_layer.objects.active = arm
    if arm.mode != 'POSE':
        with context.temp_override(active_object=arm, object=arm):
            bpy.ops.object.mode_set(mode='POSE')
    cb = _cb()
    if not add:
        for pb in arm.pose.bones:
            cb.set_bone_selected(pb, False)
    for a, b in hits:
        if a is arm:
            cb.set_bone_selected(arm.pose.bones[b.name], True)
    arm.data.bones.active = hits[-1][1]


def _delete_joints(hits):
    context = bpy.context
    by_arm = {}
    for arm, bone in hits:
        by_arm.setdefault(arm, []).append(bone.name)
    for arm, names in by_arm.items():
        _object_mode(context)
        context.view_layer.objects.active = arm
        with context.temp_override(active_object=arm, object=arm):
            bpy.ops.object.mode_set(mode='EDIT')
            ebs = arm.data.edit_bones
            for n in names:
                eb = ebs.get(n)
                if eb is not None:
                    for b in [*eb.children_recursive, eb]:
                        ebs.remove(b)
            bpy.ops.object.mode_set(mode='OBJECT')
