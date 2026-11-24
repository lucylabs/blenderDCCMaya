# SPDX-License-Identifier: GPL-3.0-or-later
"""Shared lookups of the maya.cmds rig commands: the ID property names, the Maya constraint node registry kept on
each constrained object (find, list, name, aliases, the channels something else drives), channel values after
constraints (``constrained_values``, ``maya_euler``) and the joint lookup (``find_joint``, ``joint_world``,
``joint_local``). Used by cmds_constraints.py, cmds_joints.py, cmds_connections.py and cmds_rig.py."""

import math
import types

import bpy
from mathutils import Euler, Matrix, Vector

from .. import axis_display
from .cmds_shim import _from_bu, _from_rad, _view_layer, matrix_from_maya, matrix_to_maya

NODES = "allset_cmds_nodes"          # object ID property: Maya constraint nodes {name: {type, targets, ...}}
JOINT_RADIUS = "allset_radius"       # bone ID property: Maya joint radius (default 1)
JOINT_ORIENT = "allset_joint_orient"  # bone ID property: Maya jointOrient in radians (cmds.joint makes 0 0 0)
UP_PREFIX = ".allset_up_"            # hidden helper (no scene, fake user): an aim node's world-up space

CHANNELS = {"parentConstraint": "tr", "pointConstraint": "t", "orientConstraint": "r", "scaleConstraint": "s",
            "aimConstraint": "r", "geometryConstraint": "t", "normalConstraint": "r", "tangentConstraint": "r"}
CONSTRAINT_TYPES = tuple(CHANNELS)
MAIN_KEYS = tuple(c + a for c in "trs" for a in "xyz")

# Maya attribute names <-> Connection Editor leaves (ui/connection_editor.SIMPLE / COMPOUNDS)
_LONG = {"tx": "translateX", "ty": "translateY", "tz": "translateZ", "rx": "rotateX", "ry": "rotateY",
         "rz": "rotateZ", "sx": "scaleX", "sy": "scaleY", "sz": "scaleZ", "v": "visibility", "t": "translate",
         "r": "rotate", "s": "scale"}
_KEY = {"translateX": "tx", "translateY": "ty", "translateZ": "tz", "rotateX": "rx", "rotateY": "ry",
        "rotateZ": "rz", "scaleX": "sx", "scaleY": "sy", "scaleZ": "sz", "visibility": "v"}


def _cb():
    from ..ui import channel_box
    return channel_box


# --- constraint nodes ----------------------------------------------------------------------------------------------

def _registry(ob):
    d = ob.get(NODES)
    return d.to_dict() if d is not None and hasattr(d, "to_dict") else {}


def _store(ob, reg):
    if reg:
        ob[NODES] = reg
    elif NODES in ob.keys():
        del ob[NODES]


def _owners():
    return [o for o in bpy.data.objects if NODES in o.keys()]


def nodes_of(ob):
    """[(node name, entry)] of ``ob`` in creation order (Maya lists them after the shape)."""
    return list(_registry(ob).items())


def find_node(name):
    """(owner, node name, entry) of the Maya constraint node ``name``, else None."""
    short = str(name).rsplit("|", 1)[-1]
    for ob in _owners():
        entry = _registry(ob).get(short)
        if entry is not None:
            return ob, short, entry
    return None


PV_NODE = "allset_pv_node"          # IK handle: the name of its Maya poleVectorConstraint node (cmds_deform_ops)


def pole_node(name):
    """The IK handle whose poleVectorConstraint node is ``name``, else None."""
    short = str(name).rsplit("|", 1)[-1]
    if not short:
        return None
    for ob in bpy.data.objects:
        if ob.get(PV_NODE) == short:
            return ob
    return None


def pole_nodes():
    """[(poleVectorConstraint node name, IK handle)] in the scene."""
    return [(ob[PV_NODE], ob) for ob in bpy.context.scene.objects if isinstance(ob.get(PV_NODE), str)]


def _node_of_type(ob, mtype):
    return next((n for n, e in nodes_of(ob) if e["type"] == mtype), None)


def _cons(ob, entry):
    """The node's Blender constraints, in target order (a multi-target node: its kit group's members and its Interp
    Type blend, operators/constrain_multi.py)."""
    if entry.get("group"):
        from ..operators import constrain_interp, constrain_multi
        out = constrain_multi.members(ob, entry["group"])
        blend = constrain_interp.blend_constraint(ob, entry["group"])
        return out + ([blend] if blend is not None else [])
    return [c for c in (ob.constraints.get(n) for n in entry["targets"]) if c is not None]


def _target(con):
    return getattr(con, "target", None)


def group_targets(ob, entry):
    """[(target object, weight property, Maya weight alias <target>W<i>)] of a multi-target node, in target order."""
    from ..operators import constrain_interp, constrain_multi
    group = entry["group"]
    first = {}
    for c in constrain_multi.members(ob, group):
        mb = constrain_multi.member(c, ob)
        if mb is not None and mb.index not in first:
            first[mb.index] = c
    out = []
    for i, (prop, alias) in enumerate(constrain_multi.weights(ob, group)):
        con = first.get(sorted(first)[i]) if i < len(first) else None
        tgt = constrain_interp._real_target(con)[0] if con is not None else None
        out.append((tgt, prop, alias))
    return out


def target_weights(ob, entry):
    """[(target object, weight)] of a node in target order."""
    if entry.get("group"):
        return [(t, float(ob.get(prop, 1.0))) for t, prop, _a in group_targets(ob, entry)]
    out = []
    for cname, info in entry["targets"].items():
        con = ob.constraints.get(cname)
        out.append((_target(con) if con is not None else None, float(info["w"])))
    return out


def weight_prop(ob, entry, alias):
    """The owner ID property holding a multi-target node's weight ``alias``, else None."""
    if not entry.get("group"):
        return None
    return next((p for _t, p, a in group_targets(ob, entry) if a == alias), None)


def _aliases(ob, entry):
    if entry.get("group"):
        return [a for _t, _p, a in group_targets(ob, entry)]
    out = []
    for cname, info in entry["targets"].items():
        con = ob.constraints.get(cname)
        tgt = _target(con) if con is not None else None
        out.append(f"{tgt.name if tgt is not None else ''}W{info['i']}")
    return out


def _taken_names():
    names = {o.name for o in bpy.data.objects} | set(joint_names())
    for ob in _owners():
        names |= set(_registry(ob))
    return names


def _new_node_name(owner, mtype, name=None):
    from ..operators import naming
    taken = _taken_names()
    if name:
        if name not in taken:
            return name
        base = naming.base_name(name)
        return f"{base}{naming.next_number(base, taken)}"
    base = f"{owner.name}_{mtype}"
    return f"{base}{naming.next_number(base, taken)}"


def _keys_of(cons):
    """Channel keys the Blender constraints ``cons`` drive (the Channel Box's rule)."""
    return set(_cb().constrained_keys(types.SimpleNamespace(constraints=list(cons))))


def _foreign_keys(ob, node=None):
    """Channels of ``ob`` that something other than ``node`` drives: other constraints, connections / drivers."""
    entry = _registry(ob).get(node) if node else None
    own = {c.name for c in _cons(ob, entry)} if entry else set()
    keys = _keys_of(c for c in ob.constraints if c.name not in own)
    cb = _cb()
    keys |= {k for k in MAIN_KEYS + ("v",) if cb.driver(ob, k) is not None}
    return keys


SDK_HELD = "allset_sdk_held"      # object: channel keys whose Set Driven Key curve is muted while a setAttr value holds


def sdk_driver(ob, key):
    """The Set Driven Key driver F-curve of ``ob``'s channel ``key`` (a driver with keys), else None."""
    fc = _cb().driver(ob, key)
    return fc if fc is not None and len(fc.keyframe_points) else None


def hold_sdk(ob, keys):
    """Maya: setAttr on a driven-key channel holds the value until the driver changes; Blender's driver would
    overwrite it, so its curve is muted until ``release_sdk``."""
    held = set(ob.get(SDK_HELD, ()))
    for k in keys:
        fc = sdk_driver(ob, k)
        if fc is not None:
            fc.mute = True
            held.add(k)
    ob[SDK_HELD] = sorted(held)


def release_sdk(ob, keys=None):
    """Unmute the held driven-key curves of ``ob`` (``keys`` None = all)."""
    held = list(ob.get(SDK_HELD, ())) if SDK_HELD in ob else []
    if not held:
        return
    rest = []
    for k in held:
        if keys is not None and k not in keys:
            rest.append(k)
            continue
        fc = _cb().driver(ob, k)
        if fc is not None:
            fc.mute = False
    if rest:
        ob[SDK_HELD] = rest
    else:
        del ob[SDK_HELD]


def _raw_frame(ob):
    """World matrix of ``ob``'s parent space (the constraint stack works after it)."""
    if ob.parent is not None and ob.parent_type == 'OBJECT':
        return ob.parent.matrix_world @ ob.matrix_parent_inverse
    return Matrix.Identity(4)


def _own_world(ob):
    """``ob``'s world matrix without its constraints."""
    return _raw_frame(ob) @ ob.matrix_basis


def _no_scale(m):
    t, q, _s = m.decompose()
    return Matrix.LocRotScale(t, q, None)


def evaluated_local(ob):
    """Maya's local matrix of ``ob`` after its constraints (without the pivot offset): what Maya's channels read."""
    m = Matrix.Translation(-Vector(ob.delta_location)) @ _raw_frame(ob).inverted_safe() @ ob.matrix_world
    off = axis_display.rest_offset(ob)       # a level camera / light: its rest turn is Maya's rotate 0
    return m @ Matrix.Rotation(-off, 4, 'X') if off else m


def maya_euler(m3, order='XYZ'):
    """Maya's Euler angles of a rotation: the middle axis within +-90 degrees (Maya: aim (0 1 0) / up (1 0 0) ->
    -180 0 135, where Blender's ``to_euler`` gives -0 180 -45, the smaller angle sum)."""
    e = list(m3.to_euler(order))
    mid = "XYZ".index(order[1])
    if abs(e[mid]) > math.pi / 2 + 1e-6:
        for i in range(3):
            if i == mid:
                e[i] = math.pi - e[i]
                e[i] = e[i] - 2 * math.pi if e[i] > math.pi else e[i] + 2 * math.pi if e[i] <= -math.pi else e[i]
            else:
                e[i] = e[i] - math.pi if e[i] >= 0 else e[i] + math.pi
    return e


def _channel_values(ob, m):
    """{key: Maya value} of the local matrix ``m`` (BU, Blender axes), in Maya's axes (``matrix_to_maya``) and
    ``ob``'s Maya rotate order."""
    m = matrix_to_maya(m)
    t, _q, s = m.decompose()
    order = (axis_display.maya_order(ob.rotation_mode) or "xyz").upper()
    e = maya_euler(m.to_3x3().normalized(), order)
    out = {}
    for i, a in enumerate("xyz"):
        out["t" + a] = _from_bu(t[i])
        out["r" + a] = _from_rad(e[i])
        out["s" + a] = s[i]
    return out


def _pin_part(con):
    t = getattr(con, "target", None)
    return con.type == 'COPY_TRANSFORMS' and t is not None and "allset_pin" in t.keys()


def constrained_values(ob):
    """{key: Maya channel value} for the channels of ``ob`` its constraints drive (Maya's channels hold the
    constraint's output; Blender's keep the object's own values under the constraint)."""
    # a uvPin / proximityPin drives Maya's offsetParentMatrix, not the channels (they stay 0 / 1)
    keys = _keys_of(c for c in ob.constraints if not _pin_part(c)) & set(MAIN_KEYS)
    if not keys:
        return {}
    _view_layer()
    vals = _channel_values(ob, evaluated_local(ob))
    return {k: vals[k] for k in keys}


# --- joints --------------------------------------------------------------------------------------------------------

def _skeletons():
    return [o for o in bpy.context.scene.objects if o is not None and o.type == 'ARMATURE']


def joint_names():
    return [b.name for arm in _skeletons() for b in arm.data.bones]


def find_joint(name):
    """(armature object, bone) of the Maya joint ``name``, else None."""
    short = str(name).rsplit("|", 1)[-1]
    for arm in _skeletons():
        b = arm.data.bones.get(short)
        if b is not None:
            return arm, b
    return None


def orient_turn(bone):
    """The rotation (Blender axes, 3x3) of ``bone``'s Maya jointOrient (``JOINT_ORIENT``, Maya's xyz order)."""
    jo = bone.get(JOINT_ORIENT)
    if jo is None or not any(abs(float(x)) > 1e-12 for x in jo):
        return Matrix.Identity(3)
    return matrix_from_maya(Euler([float(x) for x in jo], 'XYZ').to_matrix().to_4x4()).to_3x3()


def rest_turn(bone):
    """A joint's axes at rest in armature space: its parents' jointOrients and its own (``cmds.joint`` makes 0 0 0:
    world-aligned; ``joint -e -oj`` sets them, cmds_joints.py)."""
    m = Matrix.Identity(3)
    for b in reversed([bone, *bone.parent_recursive]):
        m = m @ orient_turn(b)
    return m


def joint_world(arm, bone):
    """Maya world matrix of a joint: its position, the pose turn and its rest axes (``rest_turn``; the bone's own
    rest axis is not Maya's)."""
    pb = arm.pose.bones[bone.name]
    turn = (pb.matrix @ bone.matrix_local.inverted()).to_3x3()
    m = (turn @ rest_turn(bone)).to_4x4()
    m.translation = pb.head
    return arm.matrix_world @ m


def _joint_parent_world(arm, bone):
    if bone.parent is not None:
        return joint_world(arm, bone.parent)
    from .cmds_shim import _frame
    return _frame(arm) @ Matrix.Translation(-Vector(arm.delta_location))


def joint_local(arm, bone):
    return _joint_parent_world(arm, bone).inverted_safe() @ joint_world(arm, bone)


def joint_rotate_local(arm, bone):
    """``joint_local`` without the jointOrient (Maya's local rotation = jointOrient x rotate): what translate /
    rotate / scale read."""
    t, q, s = joint_local(arm, bone).decompose()
    r = orient_turn(bone).inverted() @ q.to_matrix()
    return Matrix.LocRotScale(t, r.to_quaternion(), s)
