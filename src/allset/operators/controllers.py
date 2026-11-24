# SPDX-License-Identifier: GPL-3.0-or-later
"""Control > Tag As Controller / Parent Controller on bones.

Maya's ``controller`` command (menu Tag As Controller) tags nodes as controllers with
an empty parent controller; ``cmds.controller(parent=True)`` (Parent Controller) makes the last selected node the
parent controller of the others. Pick walk then follows the controller hierarchy
(tags alone leave the parent empty, so j3 Up still reaches the hidden j2 until Parent Controller).

Kit translation: a controller tag is the data Bone ID property ``allset_controller`` (True), the parent controller
``allset_controller_parent`` (a bone name in the same armature). Objects (curve controls) carry the same two ID
properties (the parent: an object name); Maya's tag node is ``<node>_tag``. Pick walk follows bone tags only (objects
are walked by Blender's own hierarchy). Walk rules: ``operators/joint_pick_walk.walk_bone``.
"""

import bpy

from .. import results
from .joints import CONTROLLER, CONTROLLER_PARENT

MSG_SELECT = "Select the joints or controls to tag them as controllers."
MSG_PARENT = "Select the child controls, then the parent control last."
TAG_SUFFIX = "_tag"              # Maya's controller node: <node>_tag


def _cb():
    from ..ui import channel_box
    return channel_box


def _pose_bones(context):
    cb = _cb()
    if cb.pose_armature(context) is None:
        return []
    return [pb for pb in cb.targets(context) if isinstance(pb, bpy.types.PoseBone)]


def tag(bones):
    """Tag data Bones as controllers (the parent controller is left as it is). Returns the count."""
    for b in bones:
        b[CONTROLLER] = True
    return len(bones)


def _controller_ancestors(bone):
    seen, cur = set(), bone
    while cur is not None and cur.name not in seen:
        seen.add(cur.name)
        name = cur.get(CONTROLLER_PARENT)
        cur = cur.id_data.bones.get(name) if name else None
    return seen


def parent_controllers(parent, children):
    """Maya ``cmds.controller(parent=True)``: ``parent`` becomes the parent controller of ``children`` (all tagged).

    Children of another armature or that would make a loop are skipped. Returns the number parented."""
    tag([parent])
    above = _controller_ancestors(parent)
    n = 0
    for b in children:
        if b.id_data != parent.id_data or b.name in above:
            continue
        tag([b])
        b[CONTROLLER_PARENT] = parent.name
        n += 1
    return n


def parent_object_controllers(parent, children):
    """``parent_controllers`` for objects (curve controls): the parent object's name in each child's
    ``allset_controller_parent``."""
    tag([parent])
    above, cur = set(), parent
    while cur is not None and cur.name not in above:
        above.add(cur.name)
        name = cur.get(CONTROLLER_PARENT)
        cur = bpy.data.objects.get(name) if name else None
    n = 0
    for o in children:
        if o.name in above:
            continue
        tag([o])
        o[CONTROLLER_PARENT] = parent.name
        n += 1
    return n


def _objects(context):
    """Selected objects in Maya pick order (the active one last), outside Pose mode; skeletons are left out (their
    joints are tagged in Pose mode)."""
    if context.mode != 'OBJECT':
        return []
    sel = [o for o in context.selected_objects if o.type != 'ARMATURE']
    act = context.view_layer.objects.active
    if act in sel:
        sel.remove(act)
        sel.append(act)
    return sel


class ALLSET_OT_tag_controller(bpy.types.Operator):
    """Tag the selected joints / controls as controllers: pick walk (arrow keys) then follows controllers (Maya)"""
    bl_idname = "allset.tag_controller"
    bl_label = "Tag As Controller"
    bl_options = {'UNDO'}

    def execute(self, context):
        pbs = _pose_bones(context)
        nodes = [pb.bone for pb in pbs] or _objects(context)
        if not nodes:
            self.report({'WARNING'}, MSG_SELECT)
            return {'CANCELLED'}
        n = tag(nodes)
        results.result(self, f"Tagged {n} controller(s)")
        return {'FINISHED'}


class ALLSET_OT_parent_controller(bpy.types.Operator):
    """Make the last selected control the parent controller of the other selected controls (Maya controller -p)"""
    bl_idname = "allset.parent_controller"
    bl_label = "Parent Controller"
    bl_options = {'UNDO'}

    def execute(self, context):
        cb = _cb()
        pbs = _pose_bones(context)
        if not pbs:
            obs = _objects(context)
            if len(obs) < 2:
                self.report({'WARNING'}, MSG_PARENT)
                return {'CANCELLED'}
            n = parent_object_controllers(obs[-1], obs[:-1])
            results.result(self, f"Parented {n} controller(s) to {obs[-1].name}")
            return {'FINISHED'}
        lead = cb.lead(context) if pbs else None
        others = [pb for pb in pbs if pb != lead]
        if lead is None or not isinstance(lead, bpy.types.PoseBone) or not others:
            self.report({'WARNING'}, MSG_PARENT)
            return {'CANCELLED'}
        n = parent_controllers(lead.bone, [pb.bone for pb in others])
        results.result(self, f"Parented {n} controller(s) to {lead.name}")
        return {'FINISHED'}


classes = (ALLSET_OT_tag_controller, ALLSET_OT_parent_controller)
