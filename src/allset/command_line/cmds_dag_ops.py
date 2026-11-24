# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: object commands run through the kit's menu operators (what the menu item gives):
``ungroup`` (Edit > Ungroup, ``allset.ungroup``), ``instance`` (Edit > Duplicate Special > Instance,
``allset.duplicate_special``), ``matchTransform`` (Modify > Match Transformations, ``allset.match_transform``) and
``polyCBoolOp`` (Mesh > Booleans, ``allset.boolean``). The named objects are picked in order (the kit's pick order:
Maya's lead last) before the operator runs."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten


def _pick(names):
    """Select ``names`` one by one in the kit's pick order (the last one active); returns the objects."""
    from ..operators import pick_order
    obs = [_shim._object(n) for n in names] if names else _shim._selection()
    if not obs:
        raise RuntimeError("Nothing given or selected")
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    vl, scene = context.view_layer, context.scene
    _shim._select_only(obs[:1])
    vl.objects.active = obs[0]
    pick_order._sync(scene, vl)
    for o in obs[1:]:
        o.select_set(True)
        vl.objects.active = o
        pick_order._sync(scene, vl)
    return obs


def _run(label, op, **props):
    r = op(**props)
    if r != {'FINISHED'}:
        raise RuntimeError(f"{label}: the kit's operator did not run ({', '.join(sorted(r))})")


def ungroup(*args, **kwargs):
    """``ungroup [-w] [-r] group``: the children go to the group's parent (``-w`` the world), keeping their world
    place (``-r``: their local values); the group goes. Returns None."""
    f = _Flags("ungroup", kwargs)
    world = f.get("world", "w", False)
    relative = f.get("relative", "r", False)
    f.get("absolute", "a", True)
    f.get("parent", "p")
    f.done()
    from . import cmds_select_ops
    before = set(_shim._selection())
    groups = _pick(list(_flatten(args)))
    order = cmds_select_ops.dag_order()
    # Maya selects the children of a group that was selected (or of every group with -w); nothing else stays
    kids = [c for g in groups if world or g in before
            for c in sorted(g.children, key=lambda o: order.get(o, 0))]
    _run("ungroup", bpy.ops.allset.ungroup, under='WORLD' if world else 'PARENT', preserve_position=not relative)
    _shim._select_only(kids)
    cmds_select_ops._remember(kids)
    return None


def instance(*args, **kwargs):
    """``instance pCube1``: an instance (shared shape) of each object; returns the new transforms' names."""
    f = _Flags("instance", kwargs)
    name = f.get("name", "n")
    f.get("leaf", "lf", False)
    f.get("smartTransform", "st", False)
    f.done()
    _pick(list(_flatten(args)))
    before = set(bpy.data.objects)
    _run("instance", bpy.ops.allset.duplicate_special, geometry_type='INSTANCE')
    new = [o for o in bpy.data.objects if o not in before]
    made = [o for o in new if o.parent not in new]          # the top copies (their children come with them)
    if name and made:
        _shim.set_name(made[0], str(name), shape=False)
    return [o.name for o in made]


def matchTransform(*args, **kwargs):
    """``matchTransform a b`` = Modify > Match Transformations: the objects take the last one's translate / rotate /
    scale (``-pos`` / ``-rot`` / ``-scl``: only that; all by default; ``-piv``: Match Pivots). The selection stays.
    Returns None."""
    f = _Flags("matchTransform", kwargs)
    pos = f.get("position", "pos", False)
    rot = f.get("rotation", "rot", False)
    scl = f.get("scale", "scl", False)
    piv = f.get("pivots", "piv", False)
    f.done()
    names = list(_flatten(args))
    if piv:
        # Modify > Match Transformations > Match Pivots: the objects' pivots go to the last one's (nothing moves)
        from ..operators import pivot
        obs = [_shim._object(n) for n in names] if names else _shim._selection()
        if len(obs) < 2:
            raise RuntimeError("matchTransform: needs the objects and a target")
        bpy.context.view_layer.update()
        point = obs[-1].matrix_world.translation.copy()
        for ob in obs[:-1]:
            pivot.match_pivot(ob, point)
            _shim.note_pivot(ob)
        bpy.context.view_layer.update()
        if not (pos or rot or scl):
            return None
    if not (pos or rot or scl):
        pos = rot = scl = True
    if pos and rot and scl:
        kind = 'ALL'
    elif [bool(pos), bool(rot), bool(scl)].count(True) == 1:
        kind = 'TRANSLATE' if pos else ('ROTATE' if rot else 'SCALE')
    else:
        raise RuntimeError("matchTransform: give one of -pos / -rot / -scl, or none (all)")
    keep = _shim._selection()
    _pick(names)
    _run("matchTransform", bpy.ops.allset.match_transform, kind=kind)
    _shim._select_only(keep)
    return None




def prim_history_on():
    from ..operators import prim_history
    return prim_history.history_on(bpy.context)


def polyCBoolOp(*args, **kwargs):
    """``polyCBoolOp a b -op 1`` (1 union, 2 difference, 3 intersection, 4 difference B - A, 5 slice, 6 hole punch,
    7 cut out, 8 split edges) = Mesh > Booleans; returns [new mesh (polySurfaceN), its history node]; ``-ch 0``: no
    node (baked)."""
    f = _Flags("polyCBoolOp", kwargs)
    op = int(f.get("operation", "op", 1))
    ch = f.get("constructionHistory", "ch", prim_history_on())
    f.get("classification", "cls")
    f.get("preserveColor", "pcr")
    name = f.get("name", "n")
    f.done()
    from ..operators import mesh_maya, prim_history
    if op not in mesh_maya.MAYA_OPS:
        raise RuntimeError(f"polyCBoolOp: -operation {op} is not one of 1-8")
    _pick(list(_flatten(args)))
    wm = bpy.context.window_manager
    was = prim_history.history_on(bpy.context)
    if hasattr(wm, "allset_construction_history"):
        wm.allset_construction_history = bool(ch)
    try:
        _run("polyCBoolOp", bpy.ops.allset.boolean, operation=mesh_maya.MAYA_OPS[op])
    finally:
        if hasattr(wm, "allset_construction_history"):
            wm.allset_construction_history = was
    ob = bpy.context.view_layer.objects.active        # the new polySurfaceN
    if name:
        _shim.set_name(ob, str(name))
    from ..marking import rmb_nodes
    nodes = rmb_nodes.input_nodes(ob)
    return [ob.name] + ([nodes[0][0]] if nodes and ch else [])


__all__ = ["ungroup", "instance", "matchTransform", "polyCBoolOp"]
