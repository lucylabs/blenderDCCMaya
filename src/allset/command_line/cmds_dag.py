# SPDX-License-Identifier: GPL-3.0-or-later
"""``maya.cmds`` scene / DAG commands of the kit's look-alike (Issue #115): delete, rename, objExists,
listRelatives, parent, group, duplicate, spaceLocator.

Maya's behaviour: return
values, names, selection after each command, world positions kept. They go through the kit's own operations —
``parenting``, ``group``, ``duplicate``, ``dag.delete_hierarchy``, ``create`` — so a script
gives what the menus give.
"""

import re

import bpy
from mathutils import Matrix

from .cmds_shim import (DEFAULT_CAMERAS, _Flags, _flatten, _object, _objects, _selection, _select_only, _is_shape_name,
                        _long_name, _view_layer, channel_keys, set_name, shape_of, type_matches,
                        unique_name, _to_bu, from_maya, new_rotation_mode, note_pivot)


# --- delete / rename / objExists -----------------------------------------------------------------------------------

def _history_owner(name):
    """(object, owner) whose kit creation node is called ``name`` (polyCube1, makeNurbCircle1), else None."""
    from ..operators import prim_history
    for ob in bpy.context.scene.objects:
        owner = prim_history.owner_of(ob)
        if owner is not None and prim_history.node_dict(owner).get("name") == name:
            return ob, owner
    return None


def delete(*args, **kwargs):
    """``delete`` = the nodes and everything below them (Maya DAG rule); ``-ch`` = Edit > Delete by Type >
    History (the object stays); a creation node's name (polyCube1) deletes only that history. Returns None."""
    f = _Flags("delete", kwargs)
    ch = f.get("constructionHistory", "ch", False)
    channels = f.get("channels", "c", False)
    static = f.get("staticChannels", "sc", False)
    constraints = f.get("constraints", "cn", False)
    motion_paths = f.get("motionPaths", "mp", False)
    f.get("hierarchy", "hi", None)          # Maya deletes what is below a node anyway (the DAG rule)
    f.get("inputConnectionsAndNodes", "icn", False)
    every = f.get("all", None, False)
    f.get("shape", "s", False)
    f.done()
    names = list(_flatten(args))
    if every and not names and (ch or channels or static or constraints or motion_paths):
        # Edit > Delete All by Type: the whole scene
        names = [o for o in bpy.context.scene.objects if o.name not in DEFAULT_CAMERAS]
        if not names:
            return None
        if ch:
            names = [o for o in names if o.type == 'MESH' or o.type in ('CURVE', 'SURFACE')]
            if not names:
                return None
    if channels or static or constraints or motion_paths:
        return _delete_by_type(names, channels, static, constraints, motion_paths)
    context = bpy.context
    nodes = [n for n in names if not isinstance(n, bpy.types.Object) and _history_owner(str(n)) is not None
             and bpy.data.objects.get(str(n)) is None]
    if nodes:
        from ..operators import prim_history
        for n in nodes:
            prim_history.drop(_history_owner(str(n))[0])
        names = [n for n in names if n not in nodes]
        if not names:
            return None
    obs = _objects(names)
    if ch:
        from ..operators import history
        history.delete_history(context, obs, share=True)      # an instance's shared mesh, for all of them
        from .cmds_nodes import HISTORY_PROP
        for ob in obs:                       # the node names commands recorded (polyExtrudeFace1, polyUnite1 ...)
            if ob.type == 'MESH' and HISTORY_PROP in ob.data:
                del ob.data[HISTORY_PROP]
        return None
    from ..operators import dag
    dag.delete_hierarchy(context, obs)
    _view_layer()
    return None


def _delete_by_type(names, channels, static, constraints, motion_paths=False):
    """Edit > Delete by Type > Channels / Static Channels / Constraints / Motion Paths (``history.delete_by_type``)
    on the named or selected objects. Maya leaves the channels at the values they show: a channel loses its curve at
    the current frame's value; a constrained object keeps the place its constraint gave it; an object loses its
    motion path (and the path's position markers) and goes back to its own channel values."""
    from ..operators import history
    context = bpy.context
    obs = _objects(names)
    if motion_paths:
        history.delete_by_type(context, 'MOTION_PATHS', obs)
        _view_layer()
    if constraints:
        context.view_layer.update()
        held = {ob: ob.matrix_world.copy() for ob in obs if ob.constraints}
        from .. import maya_pivots
        gs = {ob: maya_pivots._g(ob) for ob in held if maya_pivots.has_model(ob)}
        history.delete_by_type(context, 'CONSTRAINTS', obs)
        for ob, mw in held.items():
            if ob in gs:                          # separate pivots: Maya's world matrix through the model
                maya_pivots.set_maya_world(ob, mw @ gs[ob])
            else:
                ob.matrix_world = mw
        _view_layer()
    if channels:
        history.delete_by_type(context, 'CHANNELS', obs)
    if static:
        history.delete_by_type(context, 'STATIC_CHANNELS', obs)
    return None


_INVALID = re.compile(r"[^A-Za-z0-9_:|#]")


def clean_name(name):
    """Maya's node name rules: characters other than letters, digits and _ become _, a leading digit gets a _
    (Maya: "my box" -> my_box, "1box" -> _1box)."""
    name = _INVALID.sub("_", str(name))
    head, _sep, short = name.rpartition(":")
    if short[:1].isdigit():
        short = "_" + short
    return f"{head}:{short}" if head else short


def _hash_name(name, ob):
    """Maya's ``#`` in a new name: the lowest number past the taken ones (``box#`` -> box1, box2 ...)."""
    from ..operators import naming
    base, _h, tail = name.partition("#")
    taken = {o.name for o in bpy.data.objects if o is not ob}
    n = naming.next_number(base, taken)
    while f"{base}{n}{tail}" in taken:
        n += 1
    return f"{base}{n}{tail.replace('#', '')}"


def rename(*args, **kwargs):
    """``rename [object] newName``: Maya increments a taken name (hero -> hero1) and renames the shape with it
    (pCube1 -> box10 gives boxShape10, -> hero gives heroShape). Returns the new name."""
    f = _Flags("rename", kwargs)
    ignore_shape = f.get("ignoreShape", "is", False)
    f.done()
    names = list(_flatten(args))
    if len(names) == 1:
        sel = _selection()
        if not sel:
            raise RuntimeError("rename: Nothing selected")
        ob, new = sel[-1], names[0]
    elif len(names) == 2:
        ob, new = _object(names[0]), names[1]
    else:
        raise ValueError("rename: expected [object] newName")
    new = clean_name(new)
    if "#" in new:
        new = _hash_name(new, ob)
    return set_name(ob, new, shape=not ignore_shape)


def objExists(name, **kwargs):
    """True for an object, a shape, a kit creation node (polyCube1) or an attribute (``pCube1.tx``)."""
    _Flags("objExists", kwargs).done()
    name = str(name)
    if "." in name.rsplit("|", 1)[-1]:
        node, attr = name.rsplit("|", 1)[-1].split(".", 1)
        try:
            ob = _object(node)
        except (ValueError, RuntimeError):
            return False
        return channel_keys(ob, attr) is not None or attr in ("rotateOrder", "ro", "worldMatrix", "matrix")
    try:
        _object(name)
    except (ValueError, RuntimeError):
        return _history_owner(name) is not None
    return True


# --- listRelatives ---------------------------------------------------------------------------------------------------

def _children(ob):
    """Maya children of a transform: its shape first, then the child transforms."""
    out = [('S', ob)] if shape_of(ob) else []
    kids = list(ob.children)
    if len(kids) > 1:                     # Maya's child order: creation order (the kit Outliner's numbers)
        from ..ui import outliner_order
        order = dict(outliner_order.numbers(list(bpy.context.scene.objects)))
        kids.sort(key=lambda o: order.get(o, 0))
    return out + [('T', c) for c in kids]


def _branch(item):
    """``item`` after everything under it (the order of Maya's ``listRelatives -ad``)."""
    kind, ob = item
    if kind == 'S':
        return [item]
    out = []
    for c in _children(ob):
        out += _branch(c)
    return out + [item]


def _name(item, full):
    kind, ob = item
    if kind == 'S':
        return f"{_long_name(ob)}|{shape_of(ob)}" if full else shape_of(ob)
    return _long_name(ob) if full else ob.name


def listRelatives(*args, **kwargs):
    f = _Flags("listRelatives", kwargs)
    parent_ = f.get("parent", "p", False)
    all_parents = f.get("allParents", "ap", False)
    all_desc = f.get("allDescendents", "ad", False)
    f.get("children", "c", False)
    shapes = f.get("shapes", "s", False)
    full = f.get("fullPath", "f", False)
    f.get("path", "pa", False)
    f.get("noIntermediate", "ni", False)
    typ = f.get("type", "typ")
    f.done()
    names = list(_flatten(args))
    if names:
        items = [('S' if _is_shape_name(n) else 'T', _object(n)) for n in names]
    else:
        items = [('T', o) for o in _selection()]
    out = []
    for kind, ob in items:
        if parent_ or all_parents:
            if kind == 'S' and all_parents and ob.data is not None:   # an instanced shape: every transform
                rel = [('T', o) for o in bpy.context.scene.objects if o.data is ob.data]
            elif kind == 'S':                    # a shape's parent is its transform
                rel = [('T', ob)]
            else:
                rel = [('T', ob.parent)] if ob.parent is not None else []
        elif kind == 'S':
            rel = []
        elif shapes:
            rel = [('S', ob)] if shape_of(ob) else []
        elif all_desc:
            rel = [it for c in _children(ob) for it in _branch(c)]
        else:
            rel = _children(ob)
        if typ is not None:
            types = typ if isinstance(typ, (list, tuple)) else [typ]
            rel = [it for it in rel if any(type_matches(t, it[0], it[1]) for t in types)]
        for it in rel:
            n = _name(it, full)
            if n not in out:
                out.append(n)
    return out or None  # Maya returns None when there is nothing


# --- parent / group ------------------------------------------------------------------------------------------------

def parent(*args, **kwargs):
    """``parent child... parent`` / ``parent -w child...``: world positions kept (``-r``: local values kept), the
    children end up selected; returns their names."""
    from ..operators import parenting
    f = _Flags("parent", kwargs)
    world = f.get("world", "w", False)
    relative = f.get("relative", "r", False)
    f.get("absolute", "a", False)
    shape = f.get("shape", "s", False)
    f.done()
    names = list(_flatten(args))
    if shape:
        return _parent_shape(names, relative)
    obs = [_object(n) for n in names] if names else _selection()
    if world:
        if not obs:
            raise RuntimeError("parent: Nothing selected")
        _view_layer()                    # world matrices after earlier moves of the parents
        parenting.unparent(obs, preserve=not relative)
        children = obs
    else:
        if len(obs) < 2:
            raise RuntimeError("parent: Not enough objects or values.")
        children, target = obs[:-1], obs[-1]
        _view_layer()
        done, cycles = parenting.parent_maya(children, target, preserve=not relative)
        if cycles:
            raise RuntimeError(f"Cannot parent components or objects in the underworld: '{cycles[0].name}' is "
                               f"above '{target.name}'.")
        children = done
    _view_layer()
    _select_only(children)
    return [o.name for o in children]


def _shape_target(name):
    """A joint (pose bone) or an object for ``parent -s``'s last argument."""
    if isinstance(name, bpy.types.Object):
        return name
    short = str(name).rsplit("|", 1)[-1]
    if bpy.data.objects.get(short) is None:
        from .cmds_rig import find_joint
        found = find_joint(short)
        if found is not None:
            arm, bone = found
            return arm.pose.bones[bone.name]
    return _object(name)


def _parent_shape(names, relative):
    """``parent -s [-r] curveShape... joint|curve``: the curve
    shapes become the joint's control shape (bone Custom Shape) or join the target curve. Returns the shape names."""
    from ..operators import control_shapes
    if names:
        sources, target = [_object(n) for n in names[:-1]], _shape_target(names[-1]) if len(names) > 1 else None
    else:
        sel = _selection()
        sources, target = sel[:-1], sel[-1] if sel else None
        if target is not None and target.type == 'ARMATURE' and target.mode == 'POSE' and target.data.bones.active:
            target = target.pose.bones[target.data.bones.active.name]      # the selected joint
    if target is None or not sources:
        raise RuntimeError("parent: Not enough objects or values.")
    out = []
    for ob in sources:
        if ob.type != 'CURVE':
            raise RuntimeError(f"parent: {ob.name} has no curve shape to move.")
        out.append(ob.data.name)
        try:
            control_shapes.parent_shape(ob, target, relative=bool(relative))
        except ValueError as ex:
            raise RuntimeError(str(ex))
    _view_layer()
    return out


def _empty(context, kind, name):
    from ..operators import create
    ob = create.create(context, kind)
    new_rotation_mode(ob)
    if name:
        set_name(ob, name, shape=False)
    return ob


def group(*args, **kwargs):
    """``group`` = Ctrl+G: a new transform at the origin of the common parent (``-w`` world, ``-p`` under a given
    node), the objects under it keeping their world positions, its pivot at their bounding-box centre like Maya's
    command; ``-em`` = an empty group ``nullN`` (pivot at its origin). The group is selected; returns its name."""
    from ..operators import parenting
    from ..operators.group import common_parent
    f = _Flags("group", kwargs)
    empty = f.get("empty", "em", False)
    name = f.get("name", "n")
    world = f.get("world", "w", False)
    under = f.get("parent", "p")
    f.get("absolute", "a", False)
    f.get("relative", "r", False)
    f.done()
    context = bpy.context
    obs = [] if empty else ([_object(n) for n in _flatten(args)] or _selection())
    target = _object(under) if under else None if world else (common_parent(obs) if obs else None)
    grp = _empty(context, 'EMPTY_GROUP', None)
    from ..operators import naming
    if name:
        set_name(grp, name, shape=False)
    elif not empty:
        grp.name = f"group{naming.next_number('group', {o.name for o in bpy.data.objects if o is not grp})}"
    if obs and obs[0].users_collection and grp.users_collection != obs[0].users_collection:
        for c in list(grp.users_collection):
            c.objects.unlink(grp)
        obs[0].users_collection[0].objects.link(grp)
    if target is not None:
        from ..operators.freeze import frame_inverse
        grp.parent = target
        grp.matrix_parent_inverse = frame_inverse(target)     # in a frozen parent's frame, like Edit > Group
    grp.matrix_basis = Matrix.Identity(4)
    _view_layer()
    for ob in obs:
        parenting.set_parent_maya(ob, grp)
    _view_layer()
    if obs:
        # Maya's group command puts the new group's rotate / scale pivot at the centre of its children's bounding
        # box, translate staying 0 (parity scenario 08): the kit's pivot = the group's origin + delta_location
        # (Modify > Center Pivot)
        from ..operators import freeze
        freeze.center_pivot(context, [grp])
        note_pivot(grp)
        _view_layer()
    _select_only([grp])
    return grp.name


# --- duplicate / spaceLocator ---------------------------------------------------------------------------------------

def _preorder(ob):
    out = []
    for c in ob.children:
        out += [c] + _preorder(c)
    return out


def duplicate(*args, **kwargs):
    """``duplicate`` = Ctrl+D: each root with everything under it, as it shows now, without its creation node,
    deformers, shape keys or animation, Maya names (one past the highest number; a shape not named
    ``<base>Shape<N>`` becomes ``<copy>Shape``). ``-un`` gives the copies their own copies of the inputs, ``-ic``
    lets them share the original's (Duplicate Special's input graph / input connections). Returns the copies' roots
    and, without ``-rr``, the transforms under them; they end up selected. Maya allows the same child name
    under two parents, Blender doesn't: copied children get new numbers (pCube1 under rig1 -> pCube2)."""
    from ..operators import duplicate as dup
    import re
    f = _Flags("duplicate", kwargs)
    name = f.get("name", "n")
    roots_only = f.get("returnRootsOnly", "rr", False)
    f.get("renameChildren", "rc", False)
    connections = f.get("inputConnections", "ic", False)
    upstream = f.get("upstreamNodes", "un", False)
    leaf = f.get("instanceLeaf", "ilf", False)
    smart = f.get("smartTransform", "st", False)
    parent_only = f.get("parentOnly", "po", False)
    f.done()
    inputs = dup.INPUT_GRAPH if upstream else dup.INPUT_CONNECTIONS if connections else dup.PLAIN
    obs = _objects(args)
    picked = set(_selection())
    out, made, pairs = [], [], {}
    bpy.context.view_layer.update()
    for root in dup.selected_roots(obs):
        sources = [root] + _preorder(root)
        new = dup.copy_subtree(root, inputs=inputs)
        copies = [new] + _preorder(new)
        if parent_only:                    # Maya -po: the node without what is below it
            for cp in reversed(copies[1:]):
                bpy.data.objects.remove(cp)
            sources, copies = sources[:1], copies[:1]
        if leaf:                           # Maya -ilf: new transforms, the shapes shared (instanced)
            for src, cp in zip(sources, copies):
                if src.data is not None and cp.data is not src.data:
                    own = cp.data
                    cp.data = src.data
                    cp[dup.INSTANCE_TAG] = src.name
                    if own.users == 0:
                        _remove_data(own)
        if smart:                          # Edit > Duplicate with Transform: repeat the last copy's offset
            src = bpy.data.objects.get(dup.PAIRS.get(root.name, ""))
            if src is not None and src is not root:
                delta = root.matrix_world @ src.matrix_world.inverted_safe()
                new.matrix_world = delta @ root.matrix_world
        pairs[new.name] = root.name
        for src, cp in zip(sources, copies):
            sh = shape_of(src)
            base = re.sub(r"\d+$", "", src.name)
            if cp.data is not None and sh is not None and not re.fullmatch(re.escape(base) + r"Shape\d+", sh) \
                    and cp.data.users == 1:
                cp.data.name = f"{cp.name}Shape"       # Maya: box -> box1 / box1Shape
        if name:
            set_name(new, name)
        made.append(new)
        out.append(new.name)
        if not roots_only:
            out += [c.name for c in _preorder(new)]
    dup.PAIRS.clear()
    if smart or roots_only:
        # the copies Duplicate with Transform repeats from: Maya's Ctrl+D (duplicate -rr) and -smartTransform record
        # them; a scripted duplicate without -rr doesn't (parity 898: duplicate, move, duplicate -st copies in place)
        dup.PAIRS.update(pairs)
    _view_layer()
    if not args or any(o in picked for o in obs):
        _select_only(made)          # Maya: the copies replace a selected original; else the selection stays
    return out


def _remove_data(data):
    bpy.data.batch_remove([data])


def spaceLocator(*args, **kwargs):
    """``spaceLocator`` = Create > Locator (``locatorN`` / ``locatorShapeN``, selected). ``-p`` is the shape's
    local position (``maya_pivots.set_local_position``): translate and the pivots stay 0 and the locator draws there,
    turning about the transform's origin like Maya's."""
    f = _Flags("spaceLocator", kwargs)
    name = f.get("name", "n")
    pos = f.get("position", "p")
    f.get("absolute", "a", False)
    f.get("relative", "r", False)
    f.done()
    if args:
        raise TypeError("spaceLocator takes no objects")
    ob = _empty(bpy.context, 'LOCATOR', name)
    if name:
        # Maya: ``spaceLocator -n p0`` names its shape p0Shape (the default locator1 / locatorShape1 split the number)
        from ..operators import create
        from .cmds_shim import PLAIN_SHAPE
        ob[create.LOCATOR_PROP] = PLAIN_SHAPE
    if pos is not None:
        # separate pivots (maya_pivots): the shape's localPosition, the pivots stay at the transform's origin
        from .. import maya_pivots
        maya_pivots.set_local_position(ob, [_to_bu(float(x)) for x in pos])
    _view_layer()
    _select_only([ob])
    return [ob.name]


__all__ = ["delete", "rename", "objExists", "listRelatives", "parent", "group", "duplicate", "spaceLocator",
           "unique_name"]
