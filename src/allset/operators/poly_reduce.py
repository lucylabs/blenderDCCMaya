# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya Mesh > Reduce (polyReduce): a Decimate modifier (Channel Box INPUTS polyReduceN) at Maya's default
Percentage 50, so the menu item reduces the mesh at once like Maya (Blender's own default ratio 1 reduced nothing).

- Percentage is the share of the mesh's vertices removed (Maya 2027, polyReduce version 1: a 20 x 20 sphere's 382
  vertices reduce to 191 at 50 and to 267 at 30). Blender's ratio counts triangles, so the Ratio is searched until the
  reduced mesh has Maya's vertex count (``ratio_for_vertices``); the face and edge counts still differ from Maya's
  (Maya 255 faces at 50, Blender 276: which edges collapse, and so how many quads stay, is Maya's own quadric order).
- Points moved by hand before the reduce: Maya's polyTweakN goes in under polyReduceN (``prim_history.note_tweak``).
- Not like Maya: Keep Quads Weight (``-kqw 1`` on a 12 x 12 plane at 30: Maya 110 vertices, the vertex count here
  118), Keep Border, Triangulate and the symmetry options are not read.
"""

import bpy

PERCENTAGE = 50.0          # polyReduce -percentage default
STEPS = 24                 # ratio search steps (a 2^-24 ratio step: one triangle in 16 million)


def _vertex_count(ob, mod, ratio):
    """Vertices of ``ob`` evaluated with Decimate ``mod`` at ``ratio``."""
    mod.ratio = ratio
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    n = len(me.vertices)
    ev.to_mesh_clear()
    return n


def ratio_for_vertices(ob, mod, target):
    """The Decimate ratio that leaves ``target`` vertices (Maya's count), else the nearest found. The vertex count
    rises with the ratio, so it is a bisection; the smallest ratio with that count is kept."""
    lo, hi = 0.0, 1.0
    best = (abs(_vertex_count(ob, mod, hi) - target), hi)
    for _ in range(STEPS):
        mid = 0.5 * (lo + hi)
        n = _vertex_count(ob, mod, mid)
        if abs(n - target) <= best[0]:
            best = (abs(n - target), mid)
        if n >= target:
            hi = mid
        else:
            lo = mid
    return best[1]


class ALLSET_OT_reduce(bpy.types.Operator):
    """Reduce the selected meshes to half their vertices (Maya Mesh > Reduce, Percentage 50): a Decimate
    modifier, its Ratio editable as the polyReduce node"""
    bl_idname = "allset.reduce"
    bl_label = "Reduce"
    bl_options = {'REGISTER', 'UNDO'}

    percentage: bpy.props.FloatProperty(name="Percentage", default=PERCENTAGE, min=0.0, max=100.0,
                                        options={'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return context.mode in {'OBJECT', 'EDIT_MESH'}

    def execute(self, context):
        from . import maya_errors
        try:
            maya_errors.check_modifier(context, 'DECIMATE')     # Maya's polyReduce selection errors
        except maya_errors.MayaError as err:
            self.report({'ERROR'}, err.text)
            return {'CANCELLED'}
        obs = [o for o in context.selected_objects if o.type == 'MESH']
        if not obs and context.active_object is not None and context.active_object.type == 'MESH':
            obs = [context.active_object]
        if not obs:
            return {'CANCELLED'}
        from . import prim_history
        for ob in obs:
            dg = context.evaluated_depsgraph_get()
            ev = ob.evaluated_get(dg)
            me = ev.to_mesh()
            before = len(me.vertices)
            ev.to_mesh_clear()
            prim_history.note_tweak(ob)
            mod = ob.modifiers.new("Decimate", 'DECIMATE')
            pct = max(0.0, min(100.0, self.percentage))
            mod.ratio = 1.0 - pct / 100.0
            if 0.0 < pct < 100.0 and before:
                mod.ratio = ratio_for_vertices(ob, mod, int(round(before * (1.0 - pct / 100.0))))
        return {'FINISHED'}


classes = (ALLSET_OT_reduce,)
