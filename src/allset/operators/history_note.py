# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya-named history nodes for modeling commands the kit runs without an editable node (#204).

Maya leaves a node for every modeling command (polyConnectComponents1, polyMergeVert1, polyPoke1 ...) upstream of
the shape, and keeps the creation node below them. The kit can't replay these commands, so it only names them:
``note`` adds the node to the creation node's chain (operators/prim_history.py ``note_node``), which Channel Box
INPUTS / ``listHistory`` list newest first above polyCube1 (read-only names, like Maya's nodes after Delete History
would not be). Commands that make their own kit record (extrude, bevel, smooth, triangulate) are not noted twice.

- ``node(...)``: class decorator for a kit operator: after FINISHED its edited meshes get the node.
- ``allset.noted``: runs a Blender operator (``op``, its ``props`` as JSON) and notes ``node``; the menu map points
  Collapse / Poke / Flip Triangle Edge / Quadrangulate / Merge to Center at it.

``node`` may depend on the component mode: "VERT=polyDelVertex,EDGE=polyDelEdge,FACE=polyCollapseF".
"""

import json

import bpy
from bpy.props import BoolProperty, StringProperty


def _node_type(spec, context):
    if "=" not in spec:
        return spec
    table = dict(part.split("=", 1) for part in spec.split(",") if "=" in part)
    mode = tuple(context.scene.tool_settings.mesh_select_mode)
    kind = 'FACE' if mode[2] else 'EDGE' if mode[1] else 'VERT'
    return table.get(kind) or next(iter(table.values()))


def _meshes(context):
    if context.mode == 'EDIT_MESH':
        return [ob for ob in context.objects_in_mode_unique_data if ob.type == 'MESH']
    seen, out = set(), []
    for ob in context.selected_objects:
        if ob.type == 'MESH' and ob.data not in seen:
            seen.add(ob.data)
            out.append(ob)
    return out


def _records(obs):
    from . import extrude
    return {ob.name: extrude.RECORDS.get(ob.name) for ob in obs}


def note(context, obs, spec, before=None):
    """Note a ``spec`` node on each of ``obs`` that didn't get a new kit record (``before``: RECORDS before)."""
    from . import extrude, prim_history
    node_type = _node_type(spec, context)
    for ob in obs:
        if before is not None and extrude.RECORDS.get(ob.name) is not before.get(ob.name):
            continue                     # the command made its own node
        prim_history.note_node(ob, prim_history.next_node_name(node_type), node_type)


def node(spec):
    """Class decorator: ``execute`` notes a ``spec`` node on the meshes it ran on."""
    def deco(cls):
        run = cls.execute

        def execute(self, context):
            obs = _meshes(context)
            before = _records(obs)
            result = run(self, context)
            if 'FINISHED' in result:
                note(context, obs, spec, before)
            return result
        execute.__doc__ = run.__doc__
        cls.execute = execute
        return cls
    return deco


class ALLSET_OT_noted(bpy.types.Operator):
    """Run a Blender modeling command and name its Maya history node (Channel Box INPUTS)"""
    bl_idname = "allset.noted"
    bl_label = "Modeling Command"
    bl_options = {'REGISTER', 'UNDO', 'INTERNAL'}

    op: StringProperty(options={'HIDDEN', 'SKIP_SAVE'})
    node: StringProperty(options={'HIDDEN', 'SKIP_SAVE'})
    props: StringProperty(default="{}", options={'HIDDEN', 'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return context.mode in {'EDIT_MESH', 'OBJECT'}

    def execute(self, context):
        try:
            props = json.loads(self.props or "{}")
        except ValueError:
            return {'CANCELLED'}
        return run(self, context, self.op, props, self.node)


def run(op_self, context, op, props, spec):
    """Run Blender operator ``op`` with ``props``, give its result Maya's ids (maya_ids.HOOKS, edit mode) and note
    the ``spec`` node."""
    import bmesh
    from . import maya_ids
    try:
        mod, name = op.split(".")
        fn = getattr(getattr(bpy.ops, mod), name)
    except (ValueError, AttributeError):
        return {'CANCELLED'}
    obs = _meshes(context)
    before = _records(obs)
    hook = maya_ids.HOOKS.get(op) if context.mode == 'EDIT_MESH' else None
    snaps = {}
    if hook is not None:
        for ob in obs:
            snaps[ob.name] = hook[0](bmesh.from_edit_mesh(ob.data))
    try:
        result = fn('EXEC_DEFAULT', **props)
    except RuntimeError as err:
        op_self.report({'WARNING'}, str(err).split("\n")[0].replace("Error: ", ""))
        return {'CANCELLED'}
    if 'FINISHED' not in result:
        return result
    for ob in obs:
        snap = snaps.get(ob.name)
        if snap is not None and ob.mode == 'EDIT':
            bm = bmesh.from_edit_mesh(ob.data)
            hook[1](bm, snap)
            bmesh.update_edit_mesh(ob.data)
    note(context, obs, spec, before)
    return {'FINISHED'}


class ALLSET_OT_delete_edge_vertex(bpy.types.Operator):
    """Delete the selected edges / vertices and keep the faces whole (Maya Delete Edge/Vertex: polyDelEdge /
    polyDelVertex)"""
    bl_idname = "allset.delete_edge_vertex"
    bl_label = "Delete Edge/Vertex"
    bl_options = {'REGISTER', 'UNDO'}

    use_verts: BoolProperty(name="Clean Vertices", default=False,
                            description="Also delete the vertices left with two edges (Maya -cleanVertices)")

    @classmethod
    def poll(cls, context):
        return context.mode == 'EDIT_MESH'

    def execute(self, context):
        return run(self, context, "mesh.dissolve_mode", {"use_verts": self.use_verts},
                   "VERT=polyDelVertex,EDGE=polyDelEdge,FACE=polyDelFacet")


def noted(op, node_type, **props):
    """A menu map entry: ``op`` with ``props``, noting ``node_type``."""
    return ("allset.noted", {"op": op, "node": node_type, "props": json.dumps(props)})


classes = (ALLSET_OT_noted, ALLSET_OT_delete_edge_vertex)
