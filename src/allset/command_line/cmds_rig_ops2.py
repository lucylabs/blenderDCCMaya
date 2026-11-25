# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: geometryConstraint, normalConstraint and tangentConstraint.

- geometryConstraint = Constrain > Geometry: a Blender Shrinkwrap (Nearest Surface Point) per target, the
  constrained object's pivot on the closest point of the target surface; like Maya it drives Translate (the Channel
  Box / getAttr read the constrained value, ui/cb_inputs.constrained_keys).
- normalConstraint / tangentConstraint = Constrain > Normal / Tangent (operators/constrain_199.add_surface_constraint:
  a Track To at a hidden helper the kit keeps along Maya's interpolated normal / curve tangent at the closest point;
  the helper lives in the kit's hidden helper collection, so no extra object shows).

Each command's node is registered like the other constraint nodes (cmds_rig_common ``NODES``: ``<object>_<type>N``,
one Blender constraint per target with its weight / alias index), so getAttr / setAttr of ``<target>W0``,
``-q -targetList / -weightAliasList / -weight``, ``-e -weight``, ls -type, nodeType, delete and objExists work through
cmds_rig like for the point / orient / aim nodes. Maya vectors (aim / up / world up) are in Maya's axes.
"""

import bpy

from .cmds_shim import _Flags, _flatten, _object, _selection, _view_layer
from .cmds_rig_common import (_registry, _store, _node_of_type, _new_node_name, _aliases, _target, _cons,
                              find_node)
from .cmds_constraints import _reweigh, _local

_SURFACE_TYPES = {"normalConstraint": {'MESH'}, "tangentConstraint": {'CURVE'}}
_WORLD_UP = {"vector": "Vector", "scene": "Scene up", "none": "None"}


def _resolve(mtype, names):
    if len(names) == 1:
        hit = find_node(names[0])
        if hit is not None:
            return hit[0], hit[1], []
        ob = _object(names[0])
        return ob, _node_of_type(ob, mtype), []
    obs = [_object(n) for n in names]
    return obs[-1], _node_of_type(obs[-1], mtype), obs[:-1]


def _surface_constraint(mtype, args, kwargs):
    f = _Flags(mtype, kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    weight = f.get("weight", "w")
    name = f.get("name", "n")
    tl = f.get("targetList", "tl", False)
    wal = f.get("weightAliasList", "wal", False)
    aim = up = wu = wut = None
    if mtype != "geometryConstraint":
        aim = f.get("aimVector", "aim")
        up = f.get("upVector", "u")
        wu = f.get("worldUpVector", "wu")
        wut = f.get("worldUpType", "wut")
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
        if tl:
            return [(_target(c).get("allset_aim_surface") if _target(c) is not None and
                     "allset_aim_surface" in _target(c).keys() else _target(c)).name
                    for c in _cons(owner, entry) if _target(c) is not None]
        if wal:
            return _aliases(owner, entry)
        if weight:
            return [float(i["w"]) for i in entry["targets"].values()]
        if aim:
            return list(entry.get("aim", (1.0, 0.0, 0.0)))
        if up:
            return list(entry.get("up", (0.0, 1.0, 0.0)))
        if wut:
            return entry.get("wut", "vector")
        return node
    if edit:
        if node is None:
            raise RuntimeError(f"{mtype}: {owner.name} has no {mtype}")
        reg = _registry(owner)
        entry = reg[node]
        if weight is not None:
            for t in (targets or [None]):
                for cname, info in entry["targets"].items():
                    con = owner.constraints.get(cname)
                    if t is None or (con is not None and _surface_of(con) is t):
                        info["w"] = max(0.0, float(weight))
        _reweigh(owner, entry)
        reg[node] = entry
        _store(owner, reg)
        _view_layer()
        return [node]
    if not targets:
        raise RuntimeError(f"{mtype}: Select the target(s) and then the object to constrain")
    reg = _registry(owner)
    if node is None:
        node = _new_node_name(owner, mtype, name)
        entry = {"type": mtype, "targets": {}, "next": 0}
        if mtype != "geometryConstraint":
            entry.update(aim=[float(x) for x in (aim or (1, 0, 0))], up=[float(x) for x in (up or (0, 1, 0))],
                         wu=[float(x) for x in (wu or (0, 1, 0))], wut=str(wut or "vector").lower())
    else:
        entry = reg[node]
    _view_layer()
    for t in targets:
        if t is owner:
            raise RuntimeError(f"{mtype}: an object can't constrain itself")
        if any(_surface_of(c) is t for c in _cons(owner, entry)):
            continue
        i = int(entry["next"])
        if mtype == "geometryConstraint" and t.type == 'CURVE':
            from ..operators import constrain_199
            con = constrain_199.add_curve_point(bpy.context, owner, t)     # Shrinkwrap needs a mesh
        elif mtype == "geometryConstraint":
            con = owner.constraints.new('SHRINKWRAP')
            con.target = t
            con.shrinkwrap_type = 'NEAREST_SURFACE'
        else:
            if t.type not in _SURFACE_TYPES[mtype]:
                raise RuntimeError(f"{mtype}: {t.name} is not a valid target")
            from ..operators import constrain_199
            kind = "normal" if mtype == "normalConstraint" else "tangent"
            if entry["wut"] not in _WORLD_UP:
                raise RuntimeError(f"{mtype}: world up type '{entry['wut']}' is not supported in Maya Workflow Kit")
            con = constrain_199.add_surface_constraint(
                bpy.context, kind, owner, t, tuple(_local(owner, entry["aim"])), tuple(_local(owner, entry["up"])),
                _WORLD_UP[entry["wut"]], 1.0, world_up_vector=tuple(entry["wu"]))
        con.name = node if not entry["targets"] else f"{node} {i}"
        entry["targets"][con.name] = {"i": i, "w": float(1.0 if weight is None else weight)}
        entry["next"] = i + 1
    _reweigh(owner, entry)
    reg[node] = entry
    _store(owner, reg)
    _view_layer()
    if mtype != "geometryConstraint":
        from ..operators import constrain_199
        constrain_199.update(bpy.context.evaluated_depsgraph_get())
        _view_layer()
    return [node]


def _surface_of(con):
    """The Maya target of a node's Blender constraint: a normal / tangent helper's surface, else the target."""
    t = _target(con)
    if t is not None and "allset_aim_surface" in t.keys():
        return t["allset_aim_surface"]
    return t


def geometryConstraint(*args, **kwargs):
    """``geometryConstraint surface object``: the object's pivot on the closest point of the surface (Shrinkwrap,
    Nearest Surface Point). Returns ['<object>_geometryConstraintN']; -q / -e / -w / -n / -tl / -wal like Maya."""
    return _surface_constraint("geometryConstraint", args, kwargs)


def normalConstraint(*args, **kwargs):
    """``normalConstraint surface object``: the aim vector along the surface normal at the closest point, the up
    vector towards the world up (defaults like Maya: aim 1 0 0, up 0 1 0, world up type vector 0 1 0)."""
    return _surface_constraint("normalConstraint", args, kwargs)


def tangentConstraint(*args, **kwargs):
    """``tangentConstraint curve object``: the aim vector along the curve tangent at the closest point."""
    return _surface_constraint("tangentConstraint", args, kwargs)


def _extend_shim():
    """Nothing to wrap: the DAG commands reach these nodes through cmds_rig.intercept (the node registry)."""


__all__ = ["geometryConstraint", "normalConstraint", "tangentConstraint"]
