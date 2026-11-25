# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: parentConstraint, pointConstraint, orientConstraint, scaleConstraint and aimConstraint as
Blender constraints, one per target, whose influences give Maya's weighted blend (-q / -e / -rm / -w / -mo / -n,
target lists, weight aliases); ``delete_node`` removes a node and keeps the channels at their last value. Node
registry and channel values: cmds_rig_common.py; re-exported by cmds_rig.py."""

import bpy
from mathutils import Matrix, Vector

from .. import axis_display
from .cmds_shim import (_Flags, _flatten, _object, _selection, _view_layer, from_maya, matrix_to_maya,
                        matrix_from_maya)
from .cmds_rig_common import (UP_PREFIX, CHANNELS, _registry, _store, find_node, _node_of_type, _cons, _target,
                              _aliases, _new_node_name, _keys_of, _foreign_keys, _own_world, _no_scale,
                              evaluated_local, target_weights, group_targets)

# a node with two or more targets is a kit multi-target group (operators/constrain_multi.py: one weight property per
# target, keyable; Maya's weighted average, geometric mean for scale, interpType for rotations, Maintain Offset per
# target); a one-target node stays one plain Blender constraint
GROUP_TYPE = {"parentConstraint": 'CHILD_OF', "pointConstraint": 'COPY_LOCATION',
              "orientConstraint": 'COPY_ROTATION', "scaleConstraint": 'COPY_SCALE'}


def _requested_keys(mtype, skip=(), skip_t=(), skip_r=()):
    out = set()
    for c in CHANNELS[mtype]:
        sk = set(skip) | set(skip_t if c == "t" else skip_r if c == "r" else ())
        out |= {c + a for a in "xyz" if a not in sk}
    return out


def _axes(value):
    if value in (None, False):
        return ()
    vals = value if isinstance(value, (list, tuple)) else [value]
    out = set()
    for v in vals:
        v = str(v).lower()
        if v == "none":
            continue
        out.add(v)
    return tuple(out)


def _bake(ob, keys):
    """Write the constrained values of ``keys`` into ``ob``'s own channels (Maya: a deleted constraint leaves the
    channels at their last value)."""
    if not keys:
        return
    _view_layer()
    m = evaluated_local(ob)
    t, _q, s = m.decompose()
    order = ob.rotation_mode if ob.rotation_mode in ('XYZ', 'YZX', 'ZXY', 'XZY', 'YXZ', 'ZYX') else 'XYZ'
    e = m.to_3x3().normalized().to_euler(order, ob.rotation_euler)
    for i, a in enumerate("xyz"):
        a = _maya_letter(i)          # Blender component i carries this Maya axis (Y-up display)
        if "t" + a in keys:
            ob.location[i] = t[i]
        if "r" + a in keys and ob.rotation_mode == order:
            ob.rotation_euler[i] = e[i]
        if "s" + a in keys:
            ob.scale[i] = s[i]


def _maya_letter(blender_index):
    """The Maya axis letter (x / y / z) of Blender axis ``blender_index`` (Y-up display: Blender y is Maya z)."""
    return axis_display.axis_letter(blender_index).lower()


def _up_helper(node, world_up):
    """A hidden empty (no scene, fake user) whose Z axis is ``world_up``: the space an aim node's Track To runs in."""
    h = bpy.data.objects.get(UP_PREFIX + node) or bpy.data.objects.new(UP_PREFIX + node, None)
    h.use_fake_user = True
    h.rotation_mode = 'QUATERNION'
    w = Vector(world_up)
    h.rotation_quaternion = Vector((0.0, 0.0, 1.0)).rotation_difference(w.normalized() if w.length else w)
    h.matrix_world = h.matrix_basis.copy()
    return h


def _axis(v, what):
    from ..operators import rig_tools
    a = rig_tools.axis_of(v)
    if a is None:
        raise RuntimeError(f"aimConstraint: Blender aims along an axis: the {what} vector must be +-X, +-Y or +-Z")
    return a


def _local(owner, v):
    """Blender local direction of ``owner``'s Maya-axis vector ``v``: Y-up mapped, and a level camera's / light's rest
    turn (``axis_display.rest_offset``) taken into account (Maya's camera aim 0 0 -1 is Blender's camera -Z)."""
    d = Vector(from_maya(v))
    off = axis_display.rest_offset(owner)
    return Matrix.Rotation(-off, 3, 'X') @ d if off else d


def _add_blender(owner, node, entry, target, mtype, mo, skip):
    """The Blender constraint for one more target of ``node``; returns it."""
    cons = owner.constraints
    _view_layer()
    tw = target.matrix_world.copy()
    if mtype == "aimConstraint":
        a = _axis(_local(owner, entry["aim"]), "aim")      # the node keeps Maya's numbers (Y-up display)
        track = ("TRACK_" if a[1] > 0 else "TRACK_NEGATIVE_") + a[0]
        if entry["wut"] == "none":
            con = cons.new('DAMPED_TRACK')
            con.track_axis = track
        else:
            u = _axis(_local(owner, entry["up"]), "up")
            if u[1] < 0 or u[0] == a[0]:
                raise RuntimeError("aimConstraint: Blender's Track To needs an up vector along a positive axis other "
                                   "than the aim vector's")
            con = cons.new('TRACK_TO')
            con.track_axis, con.up_axis, con.use_target_z = track, "UP_" + u[0], False
            con.owner_space = con.target_space = 'CUSTOM'
            con.space_object = _up_helper(node, from_maya(entry["wu"]))
        con.target = target
        return con
    if not mo and mtype == "pointConstraint":
        con = cons.new('COPY_LOCATION')
    elif not mo and mtype == "orientConstraint":
        con = cons.new('COPY_ROTATION')
    elif not mo and mtype == "scaleConstraint":
        con = cons.new('COPY_SCALE')
    else:
        con = cons.new('CHILD_OF')
    con.target = target
    if con.type in ('COPY_LOCATION', 'COPY_ROTATION', 'COPY_SCALE'):
        for i, a in enumerate("xyz"):
            setattr(con, "use_" + a, _maya_letter(i) not in skip.get(CHANNELS[mtype], ()))
        if entry.get("offset") is not None and not entry["targets"]:
            _apply_offset(owner, con, entry["offset"], skip.get(CHANNELS[mtype], ()))
        elif entry.get("offset") is not None and con.type == 'COPY_LOCATION':
            con.use_offset = True        # every target adds: own (the offset) + sum of influence x target (_reweigh)
        return con
    # Child Of: parent (t r), or the one channel group of a point / orient / scale node with Maintain Offset
    groups = CHANNELS[mtype]
    for c, prop in (("t", "use_location_"), ("r", "use_rotation_"), ("s", "use_scale_")):
        for i, a in enumerate("xyz"):
            setattr(con, prop + a, c in groups and _maya_letter(i) not in skip.get(c, ()))
    if mtype == "parentConstraint":
        con.inverse_matrix = _no_scale(tw if mo else _own_world(owner)).inverted_safe()
    elif mtype == "pointConstraint":
        con.inverse_matrix = Matrix.Translation(-tw.translation)
    elif mtype == "orientConstraint":
        con.inverse_matrix = tw.to_quaternion().to_matrix().to_4x4().inverted_safe()
    else:
        con.inverse_matrix = Matrix.Diagonal(Vector([*tw.to_scale(), 1.0])).inverted_safe()
    con.set_inverse_pending = False
    return con


def _apply_offset(owner, con, offset, skip=()):
    """Maya's ``-offset`` of a point / orient node (no Maintain Offset): the owner's own channels hold it and the first
    Copy Location adds them (``use_offset``: translate = target + offset) / Copy Rotation puts the target's rotation
    before them (``mix_mode`` BEFORE: the offset turns in the owner's local space, like Maya's)."""
    if con.type == 'COPY_LOCATION':
        from .cmds_shim import _to_bu
        v = from_maya([_to_bu(float(x)) for x in offset])      # Maya units -> Blender units
        for i in range(3):
            if _maya_letter(i) not in skip:
                owner.location[i] = v[i]
        con.use_offset = True
    elif con.type == 'COPY_ROTATION':
        import math
        from mathutils import Euler
        r = matrix_from_maya(Euler([math.radians(float(x)) for x in offset], 'XYZ').to_matrix().to_4x4()).to_3x3()
        off = axis_display.rest_offset(owner)
        if off:
            r = r @ Matrix.Rotation(off, 3, 'X')
        if owner.rotation_mode == 'QUATERNION':
            owner.rotation_quaternion = r.to_quaternion()
        elif owner.rotation_mode == 'AXIS_ANGLE':
            ax, ang = r.to_quaternion().to_axis_angle()
            owner.rotation_axis_angle = (ang, *ax)
        else:
            owner.rotation_euler = r.to_euler(owner.rotation_mode, owner.rotation_euler)
        con.mix_mode = 'BEFORE'


def _reweigh(owner, entry):
    """Influence of target i = w_i / (w_1 + ... + w_i): the stack gives Maya's weighted blend. A point node with an
    offset (Copy Locations with Offset, each adding to the last): influence w_i / (w_1 + ... + w_n), the sum of the
    weighted targets plus the offset."""
    cons = [owner.constraints.get(c) for c in entry["targets"]]
    if entry.get("offset") is not None and cons and all(c is not None and c.type == 'COPY_LOCATION' and c.use_offset
                                                         for c in cons):
        total = sum(max(0.0, float(i["w"])) for i in entry["targets"].values())
        for con, info in zip(cons, entry["targets"].values()):
            con.influence = (max(0.0, float(info["w"])) / total) if total > 0 else 0.0
        return
    total = 0.0
    for cname, info in entry["targets"].items():
        con = owner.constraints.get(cname)
        if con is None:
            continue
        total += max(0.0, float(info["w"]))
        con.influence = (float(info["w"]) / total) if total > 0 else 0.0


def _remove_node(owner, node, bake=True):
    reg = _registry(owner)
    entry = reg.pop(node, None)
    if entry is None:
        return
    cons = _cons(owner, entry)
    if bake:
        _bake(owner, _keys_of(cons))
    if entry.get("group"):
        from ..operators import constrain_multi
        constrain_multi.remove_group(owner, entry["group"])
        cons = []
    for con in cons + [owner.constraints.get(n) for n in entry.get("limits", ())]:
        if con is not None:
            owner.constraints.remove(con)       # limits: a parent node's skipped channels (cmds_r12a_ops)
    h = bpy.data.objects.get(UP_PREFIX + node)
    if h is not None:
        bpy.data.objects.remove(h)
    _store(owner, reg)
    _view_layer()


def delete_node(name):
    """Delete a Maya constraint node (Maya: the channels keep their last value). True if it was one."""
    hit = find_node(name)
    if hit is None:
        return False
    _remove_node(hit[0], hit[1])
    return True


def _resolve(mtype, names):
    """(constrained object, its ``mtype`` node or None, target objects) of a constraint command's objects."""
    if len(names) == 1:
        hit = find_node(names[0])
        if hit is not None:
            return hit[0], hit[1], []
        ob = _object(names[0])
        return ob, _node_of_type(ob, mtype), []
    obs = [_object(n) for n in names]
    return obs[-1], _node_of_type(obs[-1], mtype), obs[:-1]


def _target_index(owner, entry, target):
    """Index of ``target`` among a node's targets, else None."""
    return next((i for i, (t, _w) in enumerate(target_weights(owner, entry)) if t is target), None)


def _groupable(mtype, entry, skip_by):
    return (mtype in GROUP_TYPE and entry.get("offset") is None
            and not any(skip_by.values()) and not entry.get("skip"))


def _regroup(owner, entry, targets):
    """Make node ``entry``'s Blender side the kit multi-target group of ``targets`` [(object, weight)] (Maya target
    order): the old constraints / group go without baking (the owner is back on its own channels, the pose the node
    was made at), then constrain_multi.build with the node's Maintain Offset and the weights."""
    from ..operators import constrain_interp, constrain_multi
    mode = None
    if entry.get("group"):
        mode = constrain_interp.mode_of(owner, entry["group"])
        constrain_multi.remove_group(owner, entry["group"])
    else:
        for con in _cons(owner, entry):
            owner.constraints.remove(con)
    _view_layer()
    first = constrain_multi.build(bpy.context, owner, [(t, "") for t, _w in targets], GROUP_TYPE[entry["type"]],
                                  bool(entry.get("mo")), 1.0)
    group = constrain_multi.member(first, owner).group
    entry["group"] = group
    entry["targets"] = {}
    for (_t, prop, _a), (_t2, w) in zip(group_targets(owner, entry), targets):
        owner[prop] = float(w)
    if mode is not None and mode != constrain_interp.mode_of(owner, group) and \
            group_kind_rot(owner, group):
        constrain_interp.set_mode(bpy.context, owner, group, mode)
    _group_changed(owner, entry)
    return entry


def group_kind_rot(owner, group):
    from ..operators import constrain_interp
    return constrain_interp.group_kind(owner, group) in ("orientConstraint", "parentConstraint")


def _group_changed(owner, entry):
    """Weights changed: drivers re-read them; the Interp Type blend (a handler-kept helper) is computed now."""
    from ..operators import constrain_interp
    owner.update_tag()
    _view_layer()
    if constrain_interp.blend_constraint(owner, entry["group"]) is not None:
        constrain_interp.update(owner, entry["group"])
        _view_layer()


def _con_of_target(owner, entry, target):
    for cname in entry["targets"]:
        con = owner.constraints.get(cname)
        if con is not None and _target(con) is target:
            return cname
    return None


def _vec(v, default):
    return [float(x) for x in (v if v is not None else default)]


def _constrain(mtype, args, kwargs):
    f = _Flags(mtype, kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    remove = f.get("remove", "rm", False)
    mo = f.get("maintainOffset", "mo", False)
    weight = f.get("weight", "w")
    name = f.get("name", "n")
    tl = f.get("targetList", "tl", False)
    wal = f.get("weightAliasList", "wal", False)
    offset = f.get("offset", "o")
    skip = _axes(f.get("skip", "sk"))
    skip_t = _axes(f.get("skipTranslate", "st")) if mtype == "parentConstraint" else ()
    skip_r = _axes(f.get("skipRotate", "sr")) if mtype == "parentConstraint" else ()
    aim = f.get("aimVector", "aim") if mtype == "aimConstraint" else None
    up = f.get("upVector", "u") if mtype == "aimConstraint" else None
    wu = f.get("worldUpVector", "wu") if mtype == "aimConstraint" else None
    wut = f.get("worldUpType", "wut") if mtype == "aimConstraint" else None
    f.get("layer", "l")
    f.done()
    names = [str(n) for n in _flatten(args)] or [o.name for o in _selection()]
    if not names:
        raise RuntimeError(f"{mtype}: Nothing selected")
    owner, node, targets = _resolve(mtype, names)

    if query:
        if node is None:
            return None
        entry = _registry(owner)[node]
        if tl and entry.get("group"):
            return [t.name if t is not None else "" for t, _w in target_weights(owner, entry)]
        if tl:
            out = []
            for con in _cons(owner, entry):
                tgt = _target(con)
                out.append(tgt.name if tgt is not None else "")
            return out
        if wal:
            return _aliases(owner, entry)
        if weight and entry.get("group"):
            tws = target_weights(owner, entry)
            if targets:
                picked = [tws[i][1] for i in (_target_index(owner, entry, t) for t in targets) if i is not None]
                return float(picked[0]) if len(picked) == 1 else picked
            return [w for _t, w in tws]
        if weight:
            infos = list(entry["targets"].items())
            if targets:
                picked = [entry["targets"][c]["w"] for c in (_con_of_target(owner, entry, t) for t in targets)
                          if c is not None]
                return float(picked[0]) if len(picked) == 1 else [float(w) for w in picked]
            return [float(i["w"]) for _c, i in infos]
        if offset:
            return [float(x) for x in entry.get("offset", (0.0, 0.0, 0.0))]
        if aim:
            return [float(x) for x in entry["aim"]]
        if up:
            return [float(x) for x in entry["up"]]
        if wu:
            return [float(x) for x in entry["wu"]]
        if wut:
            return entry["wut"]
        if mo:
            return bool(entry.get("mo", False))
        return node

    if remove:
        if node is None:
            raise RuntimeError(f"{mtype}: {owner.name} has no {mtype}")
        reg = _registry(owner)
        entry = reg[node]
        if entry.get("group"):
            rest = [(t, w) for t, w in target_weights(owner, entry) if t not in targets]
            if not rest:
                _remove_node(owner, node)
                return None
            if len(rest) < len(target_weights(owner, entry)):
                _regroup(owner, entry, rest)
                reg[node] = entry
                _store(owner, reg)
            return [node]
        for t in targets:
            cname = _con_of_target(owner, entry, t)
            if cname is None:
                continue
            if len(entry["targets"]) == 1:          # the last target: the node goes, the channels stay
                _remove_node(owner, node)
                return None
            owner.constraints.remove(owner.constraints[cname])
            del entry["targets"][cname]
        _reweigh(owner, entry)
        reg[node] = entry
        _store(owner, reg)
        _view_layer()
        return [node]

    if edit:
        if node is None:
            raise RuntimeError(f"{mtype}: {owner.name} has no {mtype}")
        reg = _registry(owner)
        entry = reg[node]
        if weight is not None and entry.get("group"):
            for t, prop, _a in group_targets(owner, entry):
                if not targets or t in targets:
                    owner[prop] = max(0.0, float(weight))
            _group_changed(owner, entry)
            return [node]
        if weight is not None:
            for t in (targets or [_target(c) for c in _cons(owner, entry)]):
                cname = _con_of_target(owner, entry, t)
                if cname is not None:
                    entry["targets"][cname]["w"] = float(weight)
        if offset is not None and mtype in ("pointConstraint", "orientConstraint") and not entry.get("mo"):
            entry["offset"] = [float(x) for x in offset]
            first = next(iter(_cons(owner, entry)), None)
            if first is not None and first.type in ('COPY_LOCATION', 'COPY_ROTATION'):
                _apply_offset(owner, first, entry["offset"])
        _reweigh(owner, entry)
        reg[node] = entry
        _store(owner, reg)
        _view_layer()
        return [node]

    if not targets:
        raise RuntimeError(f"{mtype}: Select the target(s) and then the object to constrain")
    if mo and mtype == "aimConstraint":
        raise RuntimeError("aimConstraint -maintainOffset is not supported in Maya Workflow Kit")
    want = _requested_keys(mtype, skip, skip_t, skip_r)
    busy = want & _foreign_keys(owner, node)
    if busy:
        key = sorted(busy)[0]
        long = {"t": "translate", "r": "rotate", "s": "scale"}[key[0]] + key[1].upper()
        raise RuntimeError(f"{mtype}: '{owner.name}.{long}' is already connected: Object is already connected.")
    reg = _registry(owner)
    if node is None:
        node = _new_node_name(owner, mtype, name)
        entry = {"type": mtype, "targets": {}, "next": 0, "mo": bool(mo)}
        if mtype == "aimConstraint":
            entry.update(aim=_vec(aim, (1, 0, 0)), up=_vec(up, (0, 1, 0)), wu=_vec(wu, (0, 1, 0)),
                         wut=str(wut or "vector").lower())
            if entry["wut"] == "scene":
                entry["wu"] = [0.0, 1.0, 0.0]
            elif entry["wut"] not in ("vector", "none"):
                raise RuntimeError(f"aimConstraint: world up type '{wut}' is not supported in Maya Workflow Kit")
        if offset is not None and not mo and mtype in ("pointConstraint", "orientConstraint"):
            entry["offset"] = [float(x) for x in offset]
    else:
        entry = reg[node]
    skip_by = {"t": tuple(set(skip) | set(skip_t)), "r": tuple(set(skip) | set(skip_r)), "s": tuple(skip)}
    _view_layer()
    if any(skip_by.values()):
        entry["skip"] = True
    old = target_weights(owner, entry)
    new = []
    for t in targets:
        if t is owner:
            raise RuntimeError(f"{mtype}: an object can't constrain itself")
        if any(o is t for o, _w in old + new):
            continue
        new.append((t, float(1.0 if weight is None else weight)))
    if _groupable(mtype, entry, skip_by) and len(old) + len(new) > 1:
        if new:
            _regroup(owner, entry, old + new)
        reg[node] = entry
        _store(owner, reg)
        _view_layer()
        return [node]
    for t in targets:
        if t is owner:
            raise RuntimeError(f"{mtype}: an object can't constrain itself")
        if _con_of_target(owner, entry, t) is not None:
            continue
        i = int(entry["next"])
        if mtype == "orientConstraint" and mo and not entry["targets"]:
            off = matrix_to_maya((t.matrix_world.to_quaternion().to_matrix().inverted() @
                                  _own_world(owner).to_quaternion().to_matrix()).to_4x4()).to_3x3().to_euler('XYZ')
            entry["offset"] = [off.x, off.y, off.z]        # Maya's q -offset reads radians
        con = _add_blender(owner, node, entry, t, mtype, mo, skip_by)
        con.name = node if not entry["targets"] else f"{node} {i}"
        entry["targets"][con.name] = {"i": i, "w": float(1.0 if weight is None else weight)}
        entry["next"] = i + 1
    _reweigh(owner, entry)
    reg[node] = entry
    _store(owner, reg)
    _view_layer()
    return [node]


def parentConstraint(*args, **kwargs):
    """``parentConstraint target... object``: the object follows the targets' translate / rotate (Child Of).
    Returns ['<object>_parentConstraintN']; ``-q`` / ``-e`` / ``-rm`` / ``-w`` / ``-mo`` / ``-n`` like Maya."""
    return _constrain("parentConstraint", args, kwargs)


def pointConstraint(*args, **kwargs):
    """``pointConstraint``: the object's pivot on the targets' weighted pivot (Copy Location)."""
    return _constrain("pointConstraint", args, kwargs)


def orientConstraint(*args, **kwargs):
    """``orientConstraint``: the targets' world rotation (Copy Rotation; with ``-mo`` the offset as a rotation)."""
    return _constrain("orientConstraint", args, kwargs)


def scaleConstraint(*args, **kwargs):
    """``scaleConstraint``: the targets' scale (Copy Scale)."""
    return _constrain("scaleConstraint", args, kwargs)


def aimConstraint(*args, **kwargs):
    """``aimConstraint``: the aim vector at the target, the up vector towards the world up vector (defaults
    like Maya: aim 1 0 0, up 0 1 0, world up type vector 0 1 0)."""
    return _constrain("aimConstraint", args, kwargs)
