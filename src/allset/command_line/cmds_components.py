# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: ``move`` / ``rotate`` / ``scale`` on joints (pose bones of a kit skeleton) and ``move`` /
``delete`` on mesh components (``pCube1.vtx[3]``, ``pCube1.e[0:3]``, ``pCube1.f[*]``). Reached through
``cmds_rig.intercept``: the shim's own commands handle objects.

Joints follow the shim's joint model (cmds_rig_common: translate in the parent joint's axes, rotate after the
jointOrient, xyz order): ``rotate`` sets / adds the rotate values (``-r``: about the joint's own axes), ``move`` puts
the joint at a world point (``-r``: by a world offset), its children follow like Maya's. Component ``move`` is a world
offset (``-r``) or a world position for each point (absolute); ``delete`` removes faces (and the points / edges only
they used), dissolves edges and vertices (Maya Delete Edge / Vertex)."""

import re

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector

from . import cmds_shim as _shim

COMPONENT = re.compile(r"^(.+)\.(f|vtx|e|map|cv)\[(\*|\d+)(?::(\d+))?\]$")


def is_component(name):
    return isinstance(name, str) and COMPONENT.match(name) is not None


def components(names):
    """{object: {kind: [ids] or None (= all)}} of component names."""
    out = {}
    for n in names:
        m = COMPONENT.match(str(n))
        if m is None:
            raise RuntimeError(f"{n} is not a component")
        ob = _shim._object(m.group(1))
        kinds = out.setdefault(ob, {})
        if m.group(3) == "*":
            kinds[m.group(2)] = None
            continue
        a = int(m.group(3))
        b = int(m.group(4)) if m.group(4) is not None else a
        if m.group(2) in kinds and kinds[m.group(2)] is None:
            continue
        kinds.setdefault(m.group(2), []).extend(range(a, b + 1))
    return out


class _Mesh:
    """bmesh of a mesh object in object or edit mode, written back on exit."""

    def __init__(self, ob):
        if ob.type != 'MESH':
            raise RuntimeError(f"{ob.name}: components of a {ob.type.lower()} are not supported")
        self.ob, self.edit = ob, ob.mode == 'EDIT'

    def __enter__(self):
        if self.edit:
            self.bm = bmesh.from_edit_mesh(self.ob.data)
        else:
            self.bm = bmesh.new()
            self.bm.from_mesh(self.ob.data)
        for seq in (self.bm.verts, self.bm.edges, self.bm.faces):
            seq.ensure_lookup_table()
        return self.bm

    def __exit__(self, exc, *_rest):
        if exc is None:
            if self.edit:
                bmesh.update_edit_mesh(self.ob.data)
            else:
                self.bm.to_mesh(self.ob.data)
                self.ob.data.update()
        if not self.edit:
            self.bm.free()
        return False


def _pick(seq, ids, ob, kind):
    if ids is None:
        return list(seq)
    out = []
    for i in sorted(set(ids)):
        if not 0 <= i < len(seq):
            raise RuntimeError(f"{ob.name}.{kind}[{i}] does not exist")
        out.append(seq[i])
    return out


def _verts(bm, ob, kinds):
    vs = set()
    for kind, ids in kinds.items():
        if kind == "vtx":
            vs.update(_pick(bm.verts, ids, ob, kind))
        elif kind == "e":
            vs.update(v for e in _pick(bm.edges, ids, ob, kind) for v in e.verts)
        elif kind == "f":
            vs.update(v for f in _pick(bm.faces, ids, ob, kind) for v in f.verts)
        else:
            raise RuntimeError(f"{ob.name}.{kind}[]: not supported here")
    return vs


def move_components(names, values, relative, object_space=False):
    """Maya ``move [-r] x y z comp...`` (world space; ``-os``: in the object's space, its rotate and scale, parity
    2307: a cube turned 45 in Z, its points moved -r -os 2 0 0 go 1.414 1.414 0 in the world)."""
    from ..operators import normals_maya, prim_history
    v = _shim.from_maya([_shim._to_bu(x) for x in values])
    bpy.context.view_layer.update()
    for ob, kinds in components(names).items():
        inv = ob.matrix_world.inverted_safe()
        listed = prim_history.listed_node(ob)[1] is not None
        # the object's space: Maya's (no pivot offset: the kit's delta_location is Maya's pivot)
        space = _shim.maya_world(ob) if object_space else None
        with _Mesh(ob) as bm:
            for vert in _verts(bm, ob, kinds):
                world = ob.matrix_world @ vert.co
                if space is not None:
                    target = world + space.to_3x3() @ v if relative else space @ v
                else:
                    target = world + v if relative else v
                vert.co = inv @ target
        # moved points: the creation node no longer rebuilds this shape; Maya still lists it (polyTweak later)
        prim_history.tweak(ob, listed)
        normals_maya.reapply_object(ob)        # locked normals stay as they are (Maya)
    return None


def transform_components(names, values, kind, relative):
    """Maya ``scale`` / ``rotate`` of components about the object's pivot (the command's default without ``-p`` /
    ``-cp``: parity 118, a cube's top vertices scaled Y 2 go from 0.5 to 1), world axes; absolute values act like
    relative ones from the points' current places."""
    from ..operators import normals_maya, prim_history
    bpy.context.view_layer.update()
    if kind == "scale":
        sc = _shim.from_maya(values, "SCALE")
        m = Matrix.Diagonal(sc)
    else:
        m = _shim.matrix_from_maya(Euler([_shim._to_rad(x) for x in values], 'XYZ').to_matrix().to_4x4()).to_3x3()
    for ob, kinds in components(names).items():
        inv = ob.matrix_world.inverted_safe()
        listed = prim_history.listed_node(ob)[1] is not None
        with _Mesh(ob) as bm:
            vs = list(_verts(bm, ob, kinds))
            pts = [ob.matrix_world @ v.co for v in vs]
            if not pts:
                continue
            c = ob.matrix_world.translation.copy()
            for v, p in zip(vs, pts):
                v.co = inv @ (c + m @ (p - c))
        prim_history.tweak(ob, listed)
        normals_maya.reapply_object(ob)
    return None


def delete_components(names):
    """Maya ``delete comp...``: faces go (with points / edges only they used), edges and vertices dissolve."""
    from ..operators import prim_history
    for ob, kinds in components(names).items():
        with _Mesh(ob) as bm:
            faces = _pick(bm.faces, kinds["f"], ob, "f") if "f" in kinds else []
            edges = _pick(bm.edges, kinds["e"], ob, "e") if "e" in kinds else []
            verts = _pick(bm.verts, kinds["vtx"], ob, "vtx") if "vtx" in kinds else []
            if faces:
                bmesh.ops.delete(bm, geom=faces, context='FACES')
            edges = [e for e in edges if e.is_valid]
            if edges:
                bmesh.ops.dissolve_edges(bm, edges=edges, use_verts=True)
            verts = [v for v in verts if v.is_valid]
            if verts:
                bmesh.ops.dissolve_verts(bm, verts=verts)
        # Maya: a deleteComponentN node over the shape's history (polyCube1 stays listed, read-only)
        prim_history.note_node(ob, prim_history.next_node_name("deleteComponent"), "deleteComponent")
    return None


# --- joints --------------------------------------------------------------------------------------------------------

def _set_joint_local(arm, bone, local):
    """Give joint ``bone`` the local matrix ``local`` (Blender axes, the shim's joint model) by its pose."""
    from .cmds_rig_common import _joint_parent_world
    world = _joint_parent_world(arm, bone) @ local
    _set_joint_world(arm, bone, world)


def _set_joint_world(arm, bone, world):
    from .cmds_rig_common import rest_turn
    a = arm.matrix_world.inverted_safe() @ world
    t, q, s = a.decompose()
    turn = q.to_matrix() @ rest_turn(bone).inverted()
    rot = turn @ bone.matrix_local.to_3x3().normalized()
    pb = arm.pose.bones[bone.name]
    pb.matrix = Matrix.LocRotScale(t, rot.to_quaternion(), pb.matrix.to_scale())
    bpy.context.view_layer.update()


def rotate_joints(hits, values, relative):
    from .cmds_rig_common import joint_rotate_local, orient_turn
    rad = [_shim._to_rad(x) for x in values]
    turn = _shim.matrix_from_maya(Euler(rad, 'XYZ').to_matrix().to_4x4()).to_3x3()
    for arm, bone in hits:
        bpy.context.view_layer.update()
        t, q, s = joint_rotate_local(arm, bone).decompose()
        rot = q.to_matrix() @ turn if relative else turn
        local = Matrix.LocRotScale(t, (orient_turn(bone) @ rot).to_quaternion(), s)
        _set_joint_local(arm, bone, local)
    return None


def _free_connected(arm, bone):
    """A connected bone can't take a pose translate; Maya joints always can (``move -r 0 1 0 joint2``, parity 116):
    the bone is disconnected (rest unchanged). Returns the bone (fresh after the edit-mode round trip)."""
    if not bone.use_connect:
        return bone
    from ..operators.joint_common import _InEditMode
    vl = bpy.context.view_layer
    prev = vl.objects.active
    if prev is not None and prev != arm and prev.mode != 'OBJECT':
        return bone
    name = bone.name
    vl.objects.active = arm
    try:
        with _InEditMode(arm) as ebs:
            ebs[name].use_connect = False
    finally:
        vl.objects.active = prev
    return arm.data.bones[name]


def move_joints(hits, values, relative):
    from .cmds_rig_common import joint_world
    v = _shim.from_maya([_shim._to_bu(x) for x in values])
    for arm, bone in hits:
        bone = _free_connected(arm, bone)
        bpy.context.view_layer.update()
        world = joint_world(arm, bone)
        world.translation = world.translation + v if relative else v
        _set_joint_world(arm, bone, world)
    return None


def scale_joints(hits, values, relative):
    from .cmds_rig_common import joint_local
    sc = _shim.from_maya(values, "SCALE")
    for arm, bone in hits:
        bpy.context.view_layer.update()
        t, q, s = joint_local(arm, bone).decompose()
        new = [s[i] * sc[i] if relative else sc[i] for i in range(3)]
        _set_joint_local(arm, bone, Matrix.LocRotScale(t, q, new))
    return None


__all__ = ["is_component", "components", "move_components", "transform_components", "delete_components",
           "rotate_joints", "move_joints",
           "scale_joints"]
