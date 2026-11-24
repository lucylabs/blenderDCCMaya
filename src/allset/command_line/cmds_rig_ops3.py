# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Skeleton / Skin / Constrain commands of parity round 4.

- ``insertJoint`` / ``disconnectJoint`` / ``connectJoint`` / ``reroot`` = Skeleton > Insert Joints / Disconnect Joint
  / Connect Joint / Reroot Skeleton on the kit skeleton's bones (operators/skeleton_menu.py edit-bone functions; a
  joint is a bone head, names stay with their positions). Joint world frames are kept: each moved joint's
  jointOrient (cmds_rig_common.JOINT_ORIENT) is re-derived from its new parent (``_keep_orients``).
- ``dagPose`` = Skin > Go to Bind Pose (``-restore -bindPose``), ``-save -bindPose``, ``-q -bindPose`` / ``-atPose``
  (operators/skin_basics.py: the bind pose the kit stores on the skeleton at bind).
- ``jointDisplayScale`` = Display > Animation > Joint Size (operators/joint_display.JOINT_SIZE).
- ``pointOnPolyConstraint`` = Constrain > Point On Poly: a Copy Location at a vertex group weighted to the mesh
  point at the node's UV (Maya's command leaves U0 / V0 at 0 0; the bare mesh: Shrinkwrap, nearest surface point),
  registered as a Maya constraint node like cmds_rig_ops2's (``<object>_pointOnPolyConstraintN``).
- ``pointCurveConstraint`` = Deform > Point On Curve: ``locatorN`` on a curve's edit point / CV; moving the locator
  moves the CVs by Maya's leastSquaresModifier rule (the smallest CV change that puts the curve point on the
  locator: CV i moves by B_i(u) d / (sum B_j(u)^2 + 1e-4)), re-applied on depsgraph updates.
- Joint attributes ``side`` / ``type`` / ``otherType`` / ``drawLabel`` (operators/joint_labels.py storage) and
  ``preferredAngle`` (operators/rig_maya.PREFERRED_PROP, pose Euler in bone axes; script values are Maya rotate
  values) for cmds_rig's setAttr / getAttr.
"""

import contextlib
import math

import bpy
from mathutils import Euler, Matrix, Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten, _view_layer, matrix_to_maya
from .cmds_rig_common import (JOINT_ORIENT, find_joint, maya_euler, rest_turn, _registry, _store, _new_node_name,
                              _node_of_type)

NOT_HANDLED = object()


# --- joint label / preferred angle attributes --------------------------------------------------------------------

_LABEL = {"side": "side", "sd": "side", "type": "type", "typ": "type", "otherType": "other", "otp": "other",
          "drawLabel": "draw", "dl": "draw"}
_PA = {"preferredAngle": None, "pa": None, "preferredAngleX": 0, "pax": 0, "preferredAngleY": 1, "pay": 1,
       "preferredAngleZ": 2, "paz": 2}


def _pose_bone(arm, bone):
    return arm.pose.bones[bone.name]


def _frames_of(bone):
    """(T, L): the joint's Maya axes at rest and its bone's rest axes (armature space, 3x3)."""
    return rest_turn(bone), bone.matrix_local.to_3x3().normalized()


def basis_to_maya(bone, basis_rot):
    """Maya rotate (degrees, xyz) of a pose-bone rotation (matrix_basis 3x3), the joint's local rotation with its
    parents at rest: R = T^-1 L B L^-1 T (cmds_components._set_joint_world the other way round)."""
    t, l3 = _frames_of(bone)
    r = t.inverted() @ l3 @ basis_rot @ l3.inverted() @ t
    e = maya_euler(matrix_to_maya(r.to_4x4()).to_3x3().normalized(), 'XYZ')
    return tuple(0.0 if abs(x) < 1e-9 else x for x in (math.degrees(a) for a in e))


def maya_to_basis(bone, values):
    """The pose-bone rotation (3x3) that Maya rotate ``values`` (degrees, xyz) give: B = L^-1 T R T^-1 L."""
    t, l3 = _frames_of(bone)
    r = _shim.matrix_from_maya(Euler([math.radians(float(v)) for v in values], 'XYZ').to_matrix().to_4x4()).to_3x3()
    return l3.inverted() @ t @ r @ t.inverted() @ l3


def preferred_maya(arm, bone):
    """The joint's preferredAngle as Maya rotate values (degrees; 0 0 0 where none is stored, Maya's default)."""
    from ..operators import rig_maya
    pb = _pose_bone(arm, bone)
    if rig_maya.PREFERRED_PROP not in pb:
        return (0.0, 0.0, 0.0)
    order = rig_maya._euler(pb).order
    e = Euler([math.radians(a) for a in pb[rig_maya.PREFERRED_PROP]], order)
    return basis_to_maya(bone, e.to_matrix())


def set_preferred_maya(arm, bone, values):
    """Store Maya rotate ``values`` (degrees) as the joint's preferredAngle (pose Euler in bone axes, the kit's
    Set Preferred Angle storage)."""
    from ..operators import rig_maya
    pb = _pose_bone(arm, bone)
    order = rig_maya._euler(pb).order
    e = maya_to_basis(bone, values).to_euler(order)
    pb[rig_maya.PREFERRED_PROP] = [math.degrees(a) for a in e]


def get_joint_attr(arm, bone, name):
    """getAttr of a joint's label / preferredAngle attribute, else NOT_HANDLED."""
    from ..operators import joint_labels as jl
    if name in _LABEL:
        side, typ, other, draw = jl.get_label(bone)
        return {"side": side, "type": typ, "other": other, "draw": draw}[_LABEL[name]]
    if name in _PA:
        pa = preferred_maya(arm, bone)
        return [pa] if _PA[name] is None else pa[_PA[name]]
    return NOT_HANDLED


def set_joint_attr(arm, bone, name, values):
    """setAttr of a joint's label / preferredAngle attribute; False when ``name`` isn't one of them."""
    from ..operators import joint_labels as jl
    if name in _LABEL and values:
        key = _LABEL[name]
        if key == "other":
            jl.set_label(bone, other_type=str(values[0]))
        elif key == "draw":
            jl.set_label(bone, draw=bool(values[0]))
        else:
            n = int(values[0])
            hi = len(jl.SIDES) if key == "side" else len(jl.TYPES)
            if not 0 <= n < hi:
                raise RuntimeError(f"setAttr: {n} is out of range for '{bone.name}.{name}'")
            jl.set_label(bone, **{key: n})
        return True
    if name in _PA and values:
        cur = list(preferred_maya(arm, bone))
        if _PA[name] is None:
            if len(values) != 3:
                raise RuntimeError(f"setAttr: '{bone.name}.{name}' needs three values")
            cur = [float(v) for v in values]
        else:
            cur[_PA[name]] = float(values[0])
        set_preferred_maya(arm, bone, cur)
        return True
    return False


def joint_preferred(hits, set_=False, assume=False, children=False):
    """``joint -e -setPreferredAngles`` / ``-assumePreferredAngles`` [``-children``] (Skeleton > Set / Assume
    Preferred Angle): set = the current rotation; assume = rotate to it (0 0 0 where none is stored, like Maya)."""
    from ..operators import rig_maya
    done = []
    for arm, bone in hits:
        for b in (bone, *(bone.children_recursive if children else ())):
            if (arm.name, b.name) in done:
                continue
            done.append((arm.name, b.name))
            pb = arm.pose.bones[b.name]
            if set_:
                pb[rig_maya.PREFERRED_PROP] = [math.degrees(a) for a in rig_maya._euler(pb)]
            elif assume:
                if rig_maya.PREFERRED_PROP in pb:
                    rig_maya._set_euler(pb, Euler([math.radians(a) for a in pb[rig_maya.PREFERRED_PROP]],
                                                  rig_maya._euler(pb).order))
                else:                       # Maya's default preferredAngle 0 0 0 = the rest rotation
                    rig_maya._set_euler(pb, Euler((0.0, 0.0, 0.0), rig_maya._euler(pb).order))
    _view_layer()


# --- skeleton editing ------------------------------------------------------------------------------------------------

def _object_mode():
    context = bpy.context
    act = context.view_layer.objects.active
    if act is not None and act.mode != 'OBJECT':
        with context.temp_override(active_object=act, object=act):
            bpy.ops.object.mode_set(mode='OBJECT')


@contextlib.contextmanager
def _edit(arm):
    """Edit mode on skeleton ``arm`` for the block (yields its edit bones), object mode after."""
    context = bpy.context
    _object_mode()
    context.view_layer.objects.active = arm
    arm.select_set(True)
    with context.temp_override(active_object=arm, object=arm):
        bpy.ops.object.mode_set(mode='EDIT')
        try:
            yield arm.data.edit_bones
        finally:
            bpy.ops.object.mode_set(mode='OBJECT')


def _turns(arm):
    """{bone: its Maya axes at rest (armature space, rest_turn)} before an edit."""
    return {b.name: rest_turn(b) for b in arm.data.bones}


def _keep_orients(arm, turns, new=()):
    """After a re-parenting edit: each joint's jointOrient so its axes at rest stay ``turns`` (new joints: the turn
    given in ``new`` {name: turn}); parents first."""
    want = dict(turns)
    want.update(new)
    for b in sorted(arm.data.bones, key=lambda b: len(b.parent_recursive)):
        if b.name not in want:
            continue
        parent = rest_turn(b.parent) if b.parent is not None else Matrix.Identity(3)
        local = matrix_to_maya((parent.inverted() @ want[b.name]).to_4x4()).to_3x3()
        jo = tuple(float(x) for x in maya_euler(local))
        b[JOINT_ORIENT] = tuple(0.0 if abs(x) < 1e-12 else x for x in jo)


def _frames(ebs, names=None):
    from ..operators.joint_edit import local_frame
    return {eb.name: local_frame(eb) for eb in ebs if names is None or eb.name in names}


def _finish(arm, frames):
    from ..operators import skeleton_menu
    skeleton_menu._done(arm, frames)
    _view_layer()


def _retail(eb, eps=1e-6):
    """Point bone ``eb`` at its first child joint, else along its parent segment (an end joint)."""
    kids = [c for c in eb.children if (c.head - eb.head).length > eps]
    length = max(eb.length, 1e-3)
    if kids:
        eb.tail = kids[0].head.copy()
    elif eb.parent is not None and (eb.head - eb.parent.head).length > eps:
        eb.tail = eb.head + (eb.head - eb.parent.head).normalized() * length


def _hit(name, cmd):
    hit = find_joint(str(name))
    if hit is None:
        raise RuntimeError(f"{cmd}: {name} is not a joint")
    return hit


def _joint_path(arm, name):
    b = arm.data.bones[name]
    return "|" + "|".join([p.name for p in reversed(b.parent_recursive)] + [b.name])


def _sel_joints(context_names):
    return [n for n in context_names if find_joint(n) is not None]


def insertJoint(*args, **kwargs):
    """``insertJoint joint1`` = Skeleton > Insert Joints: a new joint on the joint (its frame, translate 0) between it
    and its children. Returns the new joint's name and selects it."""
    from ..operators import skeleton_menu
    f = _Flags("insertJoint", kwargs)
    f.done()
    names = [str(n) for n in _flatten(args)] or _sel_joints(_shim.ls(selection=True) or [])
    if len(names) != 1:
        raise RuntimeError("insertJoint: name one joint")
    arm, bone = _hit(names[0], "insertJoint")
    bname = bone.name           # the Bone is rebuilt when edit mode ends: keep its name, not the reference
    turns = _turns(arm)
    with _edit(arm) as ebs:
        frames = _frames(ebs, {bname, *(c.name for c in ebs[bname].children)})
        new, more = skeleton_menu.insert_joint(arm, bname)
        frames.update(more)
    _keep_orients(arm, turns, {new: turns[bname]})
    _finish(arm, frames)
    _shim.select(new, replace=True)
    return new


def disconnectJoint(*args, **kwargs):
    """``disconnectJoint joint2`` = Skeleton > Disconnect Joint: the joint becomes a root (world kept) and a new end
    joint takes its place under the old parent. Returns the new joint's full path (``|joint1|joint4``)."""
    from ..operators import skeleton_menu
    f = _Flags("disconnectJoint", kwargs)
    f.done()
    names = [str(n) for n in _flatten(args)] or _sel_joints(_shim.ls(selection=True) or [])
    if len(names) != 1:
        raise RuntimeError("disconnectJoint: name one joint")
    arm, bone = _hit(names[0], "disconnectJoint")
    if bone.parent is None:
        raise RuntimeError(f"disconnectJoint: {bone.name} is already a root joint")
    turns = _turns(arm)
    name = bone.name
    with _edit(arm) as ebs:
        frames = _frames(ebs, {name})
        new, more = skeleton_menu.disconnect_joint(arm, name)
        frames.update(more)
    _keep_orients(arm, turns, {new: turns[name]})
    _finish(arm, frames)
    _shim.select(clear=True)
    return _joint_path(arm, new)


def connectJoint(*args, **kwargs):
    """``connectJoint root target -connectMode`` (default) / ``-parentMode`` = Skeleton > Connect Joint: connect
    mode moves the first skeleton (a pure translation) so its root sits on the target joint and puts it under the
    target's parent; parent mode puts the root under the target where it is. The root must be a root joint."""
    from ..operators import skeleton_menu
    f = _Flags("connectJoint", kwargs)
    pm = f.get("parentMode", "pm", False)
    f.get("connectMode", "cm", False)
    f.done()
    names = [str(n) for n in _flatten(args)] or _sel_joints(_shim.ls(selection=True) or [])
    if len(names) != 2:
        raise RuntimeError("connectJoint: name the root joint, then the joint to connect it to")
    src_ob, src = _hit(names[0], "connectJoint")
    dst_ob, dst = _hit(names[1], "connectJoint")
    if src.parent is not None:
        raise RuntimeError(f"connectJoint: {skeleton_menu.ROOT_ERROR}")
    src_name, dst_name = src.name, dst.name
    turns = {**_turns(src_ob), **_turns(dst_ob)}
    if src_ob is not dst_ob:
        _object_mode()
        context = bpy.context
        with context.temp_override(active_object=dst_ob, object=dst_ob,
                                   selected_objects=[dst_ob, src_ob], selected_editable_objects=[dst_ob, src_ob]):
            skeleton_menu.join_skeleton(context, dst_ob, src_ob)
    with _edit(dst_ob) as ebs:
        frames = _frames(ebs, {src_name, *(b.name for b in ebs[src_name].children_recursive)})
        try:
            frames.update(skeleton_menu.connect_joint(dst_ob, src_name, dst_name, 'PARENT' if pm else 'CONNECT'))
        except RuntimeError as ex:
            raise RuntimeError(f"connectJoint: {ex}") from None
    _keep_orients(dst_ob, turns)
    _finish(dst_ob, frames)
    _shim.select(clear=True)
    return None


def reroot(*args, **kwargs):
    """``reroot joint2`` = Skeleton > Reroot Skeleton: the joint becomes the root; the joints on the way to the old
    root are re-parented the other way round (names and positions stay, world frames kept)."""
    f = _Flags("reroot", kwargs)
    f.done()
    names = [str(n) for n in _flatten(args)] or _sel_joints(_shim.ls(selection=True) or [])
    if len(names) != 1:
        raise RuntimeError("reroot: name one joint")
    arm, bone = _hit(names[0], "reroot")
    if bone.parent is None:
        return None
    from ..operators.joint_common import stamp_last
    turns = _turns(arm)
    name = bone.name
    with _edit(arm) as ebs:
        b = ebs[name]
        path, p = [], b.parent
        while p is not None:
            path.append(p)
            p = p.parent
        frames = _frames(ebs, {name, *(e.name for e in path)})
        b.use_connect = False
        b.parent = None
        prev = b
        for eb in path:
            eb.use_connect = False
            eb.parent = prev
            stamp_last(eb)
            prev = eb
        for eb in (b, *path):
            for c in eb.children:
                c.use_connect = False        # a joint's position never follows its parent's new tail
        for eb in (b, *path):
            _retail(eb)
        from ..operators import skeleton_menu
        for eb in (b, *path):
            skeleton_menu._store(eb, frames[eb.name])
    _keep_orients(arm, turns)
    _finish(arm, frames)
    _shim.select(name, replace=True)
    return None


# --- dagPose -------------------------------------------------------------------------------------------------------

def _bind_skeletons(names):
    from ..operators import skin_basics
    arms = []
    for n in names:
        hit = find_joint(n)
        ob = hit[0] if hit is not None else bpy.data.objects.get(str(n))
        if ob is not None and ob.type == 'ARMATURE' and ob not in arms:
            arms.append(ob)
    if not names:
        arms = [o for o in bpy.context.scene.objects if o.type == 'ARMATURE' and skin_basics.BIND_POSE in o]
    return arms


def _bind_pose_names():
    from ..operators import skin_basics
    arms = [o for o in bpy.context.scene.objects if o.type == 'ARMATURE' and skin_basics.BIND_POSE in o]
    return [f"bindPose{i + 1}" for i in range(len(arms))], arms


def dagPose(*args, **kwargs):
    """``dagPose joint1 -restore -global -bindPose`` = Skin > Go to Bind Pose (every joint of the skeleton back to
    its transform at bind); ``-save -bindPose`` stores the current pose as the bind pose; ``-q -bindPose`` = the
    bindPose node names; ``-q -atPose`` = whether the skeleton is at its bind pose."""
    from ..operators import skin_basics
    f = _Flags("dagPose", kwargs)
    query = f.get("query", "q", False)
    restore = f.get("restore", "r", False)
    save = f.get("save", "s", False)
    bp = f.get("bindPose", "bp", False)
    at = f.get("atPose", "ap", False)
    f.get("global", "g", False)
    f.get("name", "n")
    f.get("selection", "sl", False)
    for long, short in (("reset", "rs"), ("addToPose", "a"), ("remove", "rm"), ("members", "m"),
                        ("worldParent", "wp")):
        if f.get(long, short):
            raise RuntimeError(f"dagPose: -{long} is not supported in Maya Workflow Kit")
    f.done()
    names = [str(n) for n in _flatten(args)]
    names = [n for n in names if not n.startswith("bindPose")] or \
        ([] if any(str(n).startswith("bindPose") for n in _flatten(args)) else
         _sel_joints(_shim.ls(selection=True) or []))
    arms = _bind_skeletons(names)
    if query:
        if at:
            _view_layer()
            for arm in arms:
                stored = arm.get(skin_basics.BIND_POSE) or {}
                for pb in arm.pose.bones:
                    v = stored.get(pb.name)
                    if v is None:
                        continue
                    m = Matrix([list(v)[i:i + 4] for i in range(0, 16, 4)])
                    if any(abs(a - b) > 1e-6 for r1, r2 in zip(m, pb.matrix_basis) for a, b in zip(r1, r2)):
                        return False
            return True
        pose_names, all_arms = _bind_pose_names()
        out = [pose_names[all_arms.index(a)] for a in arms if a in all_arms]
        return out or None
    if save:
        for arm in arms:
            skin_basics.store_bind_pose(arm)
        return [f"bindPose{i + 1}" for i in range(len(arms))] if bp else None
    if restore:
        for arm in arms:
            skin_basics.go_to_bind_pose(arm)
        _view_layer()
        return None
    raise RuntimeError("dagPose: use -restore, -save or -query")


# --- jointDisplayScale -----------------------------------------------------------------------------------------------

def jointDisplayScale(*args, **kwargs):
    """``jointDisplayScale 2`` = Display > Animation > Joint Size; ``-q`` = the scene's joint display scale."""
    from ..operators import joint_display
    f = _Flags("jointDisplayScale", kwargs)
    query = f.get("query", "q", False)
    f.get("absolute", "a", False)
    if f.get("ikfk", "ikfk") is not None:
        raise RuntimeError("jointDisplayScale: -ikfk is not supported in Maya Workflow Kit")
    f.done()
    scene = bpy.context.scene
    if query:
        return float(joint_display.joint_size(scene))
    vals = [float(v) for v in _flatten(args)]
    if not vals:
        raise RuntimeError("jointDisplayScale: give the scale")
    setattr(scene, joint_display.JOINT_SIZE, max(0.01, vals[0]))
    try:
        joint_display.joints_changed()
    except (AttributeError, RuntimeError):
        pass
    return None


# --- pointOnPolyConstraint -------------------------------------------------------------------------------------------

def _poly_target(name):
    """(mesh object, vertex ids or None) of ``pPlane1.vtx[2]`` / ``.f[0]`` / a bare mesh."""
    import re
    m = re.match(r"^(.+)\.(vtx|f)\[(\d+)(?::(\d+))?\]$", str(name))
    if m is None:
        ob = _shim._object(name)
        if ob.type != 'MESH':
            raise RuntimeError(f"pointOnPolyConstraint: {ob.name} is not a polygon mesh")
        return ob, None
    ob = _shim._object(m.group(1))
    if ob.type != 'MESH':
        raise RuntimeError(f"pointOnPolyConstraint: {ob.name} is not a polygon mesh")
    a = int(m.group(3))
    b = int(m.group(4)) if m.group(4) is not None else a
    if m.group(2) == "vtx":
        ids = list(range(a, b + 1))
    else:
        ids = sorted({v for i in range(a, b + 1) for v in ob.data.polygons[i].vertices})
    for i in ids:
        if not 0 <= i < len(ob.data.vertices):
            raise RuntimeError(f"pointOnPolyConstraint: {name} does not exist")
    return ob, ids


def _uv_point_weights(mesh, u=0.0, v=0.0, eps=1e-6):
    """{vertex: barycentric weight} of the mesh point at UV (u, v) of the active UV map (the first triangle of a
    polygon fan that holds it), else None."""
    me = mesh.data
    uvl = me.uv_layers.active
    if uvl is None:
        return None
    data = uvl.data
    for poly in me.polygons:
        loops = list(poly.loop_indices)
        for k in range(1, len(loops) - 1):
            ids = (loops[0], loops[k], loops[k + 1])
            (x0, y0), (x1, y1), (x2, y2) = (tuple(data[i].uv) for i in ids)
            det = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
            if abs(det) < 1e-15:
                continue
            a = ((y1 - y2) * (u - x2) + (x2 - x1) * (v - y2)) / det
            b = ((y2 - y0) * (u - x2) + (x0 - x2) * (v - y2)) / det
            c = 1.0 - a - b
            if min(a, b, c) >= -eps:
                out = {}
                for li, w in zip(ids, (a, b, c)):
                    vi = me.loops[li].vertex_index
                    out[vi] = out.get(vi, 0.0) + max(0.0, w)
                return {vi: w for vi, w in out.items() if w > 1e-12}
    return None


def pointOnPolyConstraint(*args, **kwargs):
    """``pointOnPolyConstraint pPlane1.vtx[2] locator1``: the object's translate on the mesh point at the node's UV
    (0 0, as Maya's command leaves it; a mesh without UVs: the named vertices' centre; a bare mesh: the closest
    surface point). Returns ['<object>_pointOnPolyConstraintN']; -q -tl / -wal / -w like the other constraint
    nodes."""
    from .cmds_constraints import _reweigh
    from .cmds_rig_common import _aliases, _cons, _target
    f = _Flags("pointOnPolyConstraint", kwargs)
    query = f.get("query", "q", False)
    weight = f.get("weight", "w")
    name = f.get("name", "n")
    tl = f.get("targetList", "tl", False)
    wal = f.get("weightAliasList", "wal", False)
    f.get("maintainOffset", "mo", False)
    f.get("offset", "o")
    f.get("layer", "l")
    for long, short in (("skip", "sk"), ("edit", "e"), ("remove", "rm")):
        if f.get(long, short):
            raise RuntimeError(f"pointOnPolyConstraint: -{long} is not supported in Maya Workflow Kit")
    f.done()
    mtype = "pointOnPolyConstraint"
    names = [str(n) for n in _flatten(args)] or (_shim.ls(selection=True) or [])
    if not names:
        raise RuntimeError(f"{mtype}: Nothing selected")
    owner = _shim._object(names[-1])
    node = _node_of_type(owner, mtype)
    if query:
        if node is None:
            return None
        entry = _registry(owner)[node]
        if tl:
            return [_target(c).name for c in _cons(owner, entry) if _target(c) is not None]
        if wal:
            return _aliases(owner, entry)
        if weight:
            return [float(i["w"]) for i in entry["targets"].values()]
        return node
    if len(names) < 2:
        raise RuntimeError(f"{mtype}: Select the target(s) and then the object to constrain")
    reg = _registry(owner)
    if node is None:
        node = _new_node_name(owner, mtype, name)
        entry = {"type": mtype, "targets": {}, "next": 0}
    else:
        entry = reg[node]
    _view_layer()
    for t in names[:-1]:
        mesh, ids = _poly_target(t)
        i = int(entry["next"])
        if ids is None:
            con = owner.constraints.new('SHRINKWRAP')
            con.target = mesh
            con.shrinkwrap_type = 'NEAREST_SURFACE'
        else:
            # Maya's node follows its <target>U0 / V0 (the command leaves them 0 0: the point at UV 0 0, whatever
            # component was named, parity 986); no UVs: the named vertices' centre
            weights = _uv_point_weights(mesh) or {vi: 1.0 for vi in ids}
            vg = mesh.vertex_groups.new(name=f"{node}_{i}")
            for vi, w in weights.items():
                vg.add([vi], float(w), 'REPLACE')
            con = owner.constraints.new('COPY_LOCATION')
            con.target = mesh
            con.subtarget = vg.name
        con.name = node if not entry["targets"] else f"{node} {i}"
        entry["targets"][con.name] = {"i": i, "w": float(1.0 if weight is None else weight)}
        entry["next"] = i + 1
    _reweigh(owner, entry)
    reg[node] = entry
    _store(owner, reg)
    _view_layer()
    return [node]


# --- pointCurveConstraint --------------------------------------------------------------------------------------------

POC = "allset_point_on_curve"       # curve object: [{loc, u, base cvs (object space), ...}] as JSON
# Maya's leastSquaresModifier is a damped least squares: CV i moves by B_i d / (sum B_j^2 + 1e-4) (parity 961: the
# curve point lands 0.99977 d from where it was)
POC_DAMP = 1e-4


def _poc_apply(curve):
    """Move the curve's CVs so each Point On Curve locator's curve point sits on it (Maya leastSquaresModifier):
    CVs = the CVs at creation + B_i(u) d / sum B_j(u)^2 per locator, d = locator - its point at creation."""
    import json
    from ..operators import curves_maya
    try:
        recs = json.loads(curve.data.get(POC, "[]"))
    except ValueError:
        return
    if not recs:
        return
    base = [Vector(p) for p in recs[0]["base"]]
    cvs = [p.copy() for p in base]
    inv = curve.matrix_world.inverted()
    for r in recs:
        loc = bpy.data.objects.get(r["loc"])
        if loc is None:
            continue
        d = inv.to_3x3() @ (loc.matrix_world.translation - Vector(r["at"]))
        row = r["row"]
        ss = sum(w * w for w in row) + POC_DAMP
        for i, w in enumerate(row):
            if w:
                cvs[i] += d * (w * float(r.get("weight", 1.0)) / ss)
    c = curves_maya.maya_curve(curve)
    if all((Vector(a) - b).length < 1e-9 for a, b in zip(c.cvs, cvs)):
        return
    new = curves_maya.MCurve([tuple(p) for p in cvs], c.knots, c.degree, c.weights, c.periodic)
    curves_maya.set_maya_curve(curve, new)


def _poc_handler(scene, depsgraph=None):
    for ob in list(scene.objects):
        if ob.type == 'CURVE' and POC in ob.data:
            _poc_apply(ob)


def _ensure_handler():
    hs = bpy.app.handlers.depsgraph_update_post
    if not any(getattr(h, "__name__", "") == "_poc_handler" and getattr(h, "__module__", "") == __name__ for h in hs):
        hs.append(_poc_handler)


def pointCurveConstraint(*args, **kwargs):
    """``pointCurveConstraint curve1.ep[1] -ch 1`` = Deform > Point On Curve: ``locatorN`` at the curve point (an
    edit point or a CV's point on the curve); moving it bends the curve through it with the smallest CV change.
    Returns [locatorN, leastSquaresModifierN]."""
    import json
    import re
    from ..operators import curves_maya, curves_math as cm
    f = _Flags("pointCurveConstraint", kwargs)
    f.get("constructionHistory", "ch", True)
    weight = float(f.get("weight", "w", 1.0))
    f.get("position", "p")
    f.get("pointWeight", "pw")
    f.get("replaceOriginal", "rpo")
    f.get("name", "n")
    f.get("caching", "cch")
    f.get("nodeState", "nds")
    f.done()
    out = []
    for n in _flatten(args):
        m = re.match(r"^(.+)\.(ep|cv|u)\[([0-9.]+)\]$", str(n))
        if m is None:
            raise RuntimeError(f"pointCurveConstraint: {n} is not a curve point (curve.ep[i], .cv[i], .u[u])")
        curve = _shim._object(m.group(1))
        if curve.type != 'CURVE':
            raise RuntimeError(f"pointCurveConstraint: {curve.name} is not a NURBS curve")
        c = curves_maya.maya_curve(curve)
        full = cm.full(list(c.knots))
        p = c.degree
        lo, hi = full[p], full[len(full) - p - 1]
        kind, val = m.group(2), float(m.group(3))
        if kind == "ep":
            spans = sorted(set(full[p:len(full) - p]))
            u = spans[int(val)]
        elif kind == "u":
            u = val
        else:                      # a CV: its Greville parameter
            i = int(val)
            u = sum(full[i + 1:i + p + 1]) / p
        u = min(max(u, lo), hi)
        row = [float(x) for x in cm._row(full, p, len(c.cvs), u, 0)]
        at = sum((Vector(cp) * w for cp, w in zip(c.cvs, row)), Vector())
        world = curve.matrix_world @ at
        # Maya: the point is the locator shape's local position (translate 0)
        loc = _shim._object(_shim.spaceLocator(p=[_shim._from_bu(x) for x in _shim.to_maya(world)])[0])
        _view_layer()
        world = loc.matrix_world.translation.copy()
        recs = json.loads(curve.data.get(POC, "[]"))
        base = recs[0]["base"] if recs else [list(cp) for cp in c.cvs]
        mods = sum(1 for o in bpy.data.objects if o.type == 'CURVE' for _r in json.loads(o.data.get(POC, "[]")))
        node = f"leastSquaresModifier{mods + 1}"
        recs.append({"loc": loc.name, "row": row, "at": list(world), "base": base, "weight": weight, "node": node})
        curve.data[POC] = json.dumps(recs)
        out += [loc.name, node]
    _ensure_handler()
    _view_layer()
    if out:
        _shim._select_only([bpy.data.objects[out[-2]]])
    return out


def _extend_shim():
    """Re-register the Point On Curve handler (a file load drops it)."""
    _ensure_handler()


__all__ = ["insertJoint", "disconnectJoint", "connectJoint", "reroot", "dagPose", "jointDisplayScale",
           "pointOnPolyConstraint", "pointCurveConstraint"]
