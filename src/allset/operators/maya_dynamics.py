# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya dynamics nodes on Blender's own simulation data (command_line/cmds_dyn_ops.py makes them).

- Fields (airField, dragField, gravityField, newtonField, radialField, turbulenceField, uniformField, vortexField,
  volumeAxisField): a force-field Empty tagged ``allset_node_type`` with the Maya attributes in ``DYN_ATTRS``.
- particle / nParticle shapes: a Point Cloud object (its data is the shape) tagged ``allset_shape_type``.
- nCloth / nRigid: an Empty transform with the shape name (``nClothShape1``) whose mesh carries a Cloth / Collision
  modifier of that name; ``nucleus1``, ``pointEmitter``, ``instancer``, ``rigidConstraint``: tagged Empties.
- rigidBody: Blender's rigid body on the object, the Maya node name in ``RIGID_BODY``; ``rigidSolver``: the scene's
  Rigid Body World.

A mesh lists the modifiers these nodes put on it in ``DYN_MODS``: Maya's ``listHistory`` doesn't show the nCloth /
nRigid / emitter node, it shows ``time1`` (an nCloth's output mesh: first; a soft body: last), then a connected rest
shape mesh's history, see ``history``."""

import bpy

DYN_ATTRS = "allset_dyn_attrs"       # Maya attribute values of a dynamics node (a dict ID property)
DYN_MODS = "allset_dyn_mods"         # names of the modifiers dynamics nodes put on a mesh
DYN_INPUT = "allset_dyn_input"       # an nCloth / nRigid / soft body transform: its mesh object
RIGID_BODY = "allset_rigid_body"     # the Maya rigidBody node name of an object's Blender rigid body
RB_IGNORE = "allset_rb_ignore"
HELPER = "allset_dyn_helper"         # a hidden Blender helper no Maya node stands for (interpenetration pair)
SHOW_INPUT = "allset_dyn_show_input"  # an nCloth mesh showing its input shape (Display Input Mesh): the output's name
REST_MESH = "allset_dyn_rest_mesh"    # an nCloth mesh: the mesh object connected as its rest shape
TIME_INPUT = "allset_dyn_time_input"  # a mesh fed by time1 alone (nParticle to Polygons' output mesh)
TIME_FIRST = ('CLOTH',)
TIME_LAST = ('SOFT_BODY',)


def dyn_modifiers(ob):
    names = ob.get(DYN_MODS) if hasattr(ob, "get") else None
    if not names:
        return []
    names = set(names)
    return [md for md in getattr(ob, "modifiers", ()) if md.name in names]


def history(ob, entries):
    """Maya ``listHistory`` order of ``entries`` (rmb_nodes tuples) for a mesh with dynamics modifiers: the
    modifiers go, ``time1`` comes in (before the creation node for an nCloth, after it for a soft body)."""
    mods = dyn_modifiers(ob)
    if not mods:
        if ob.get(TIME_INPUT) and not any(e[0] == "time1" for e in entries):
            return list(entries) + [("time1", "time", ob, "A:time1", None, None)]
        return entries
    mine = {md.name for md in mods}
    out = [e for e in entries if not (len(e) > 5 and isinstance(e[5], bpy.types.Modifier) and e[5].id_data == ob
                                      and e[5].name in mine)]
    if ob.get(SHOW_INPUT):
        return out                 # Display Input Mesh: the input shape's own history
    names = {e[0] for e in out}
    entry = ("time1", "time", ob, "A:time1", None, None)
    if "time1" in names:
        pass
    elif any(md.type in TIME_FIRST for md in mods):
        out.insert(0, entry)
    elif any(md.type in TIME_LAST for md in mods):
        out.append(entry)
    rest = bpy.data.objects.get(str(ob.get(REST_MESH, "")))
    if rest is not None and rest is not ob:
        # Connect Selected Mesh to Rest Shape: Maya's listHistory goes on through restShapeMesh
        from ..marking import rmb_nodes
        names = {e[0] for e in out}
        out += [tuple(e) for e in rmb_nodes.input_nodes(rest) if e[0] not in names]
    return out
