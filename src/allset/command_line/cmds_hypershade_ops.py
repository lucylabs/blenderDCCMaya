# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Hypershade Edit commands on materials and shading nodes, shared with the Hypershade's Edit
menu (ui/hypershade_ops.py) and Edit > Delete All by Type (operators/hypershade_more.py).

- ``duplicate`` of materials / texture and utility nodes (Hypershade > Edit > Duplicate): Maya's next name (blinn1 ->
  blinn2), unassigned, no connections; ``-upstreamNodes`` duplicates the network feeding it too and connects the
  copies (Duplicate > Shading Network), ``-inputConnections`` keeps the inputs from the originals. The selection is
  left as it was (Maya: duplicate of DG nodes doesn't select them).
- ``delete_unused``: Delete Unused Nodes (MLdeleteUnused): the materials no shape uses (Maya's defaults stay) and the
  texture / utility nodes (and place3dTexture transforms) that feed nothing used.
- ``hyperShade -smn`` (Select Materials from Objects): the selected objects' materials become the selection.
- ``delete_all_materials``: Delete All by Type > Shading Groups and Materials: every material but Maya's defaults,
  assigned ones too; their shapes go back to initialShadingGroup.

Registered by cmds_shim.py after the other modules (wraps their ``duplicate``)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _flatten
from . import cmds_nodes as _nodes
from . import cmds_shading_nodes as _sn


def _material():
    from ..operators import material
    return material


def _kit_material(name):
    """The non-grease-pencil material ``name`` that isn't also a DAG name, or None."""
    if _nodes._dag(name) is not None:
        return None
    mat = bpy.data.materials.get(str(name))
    return mat if mat is not None and not mat.is_grease_pencil else None


def _is_tagged_group_node(node):
    return node.type == 'GROUP' and node.node_tree is not None and node.node_tree.get(_nodes.TEXTURE_PROP)


# --- duplicate ---------------------------------------------------------------------------------------------------

def _copy_group(group, upstream, keep_inputs, done, order):
    """Copy of shading node ``group`` (memoised in ``done``); its inputs remapped to copies when ``upstream``."""
    if group.name in done:
        return done[group.name]
    new = group.copy()
    new.name = _nodes.unique_node_name(group.name)
    new.use_fake_user = True
    entry = _sn.list_entry(group)
    if entry is not None:
        used = [_sn.list_entry(g) for g in _sn.all_nodes() if g is not new and g.get(_sn.LIST_PROP) is not None]
        index = 1 + max((u[1] for u in used if u[0] == entry[0]), default=-1)
        new[_sn.LIST_PROP] = f"{entry[0]}:{index}"
    done[group.name] = new
    order.append(new.name)
    new[_sn.IN_PROP] = _remap(_sn._dict(group, _sn.IN_PROP), upstream, keep_inputs, done, order)
    return new


def _remap(conns, upstream, keep_inputs, done, order):
    """Connections of a copy: sources from shading nodes go to their copies (``upstream``), the others stay with
    ``keep_inputs``, else none."""
    out = {}
    for dst, src in conns.items():
        node, attr = _nodes.split_plug(src)
        g = _sn.group_of(node)
        if upstream and g is not None:
            out[dst] = f"{_copy_group(g, upstream, keep_inputs, done, order).name}.{attr}"
        elif keep_inputs:
            out[dst] = src
    return out


def duplicate_shading(name, upstream=False, keep_inputs=False):
    """Duplicate material or shading node ``name`` (and with ``upstream`` its network); [new names], the copy of
    ``name`` first."""
    done, order = {}, []
    mat = _kit_material(name)
    if mat is None:
        group = _sn.group_of(name)
        if group is None:
            raise ValueError(f"No object matches name: {name}")
        _copy_group(group, upstream, keep_inputs, done, order)
        _sn.refresh()
        return order
    material = _material()
    new = mat.copy()
    taken = _nodes._all_names() - {new.name}
    new.name = _nodes.unique_node_name(mat.name, taken)
    if new.get(material.DEFAULT_PROP) is not None:
        del new[material.DEFAULT_PROP]
    new.use_fake_user = False
    order.append(new.name)
    if mat.get(_sn.IN_PROP) is not None:
        new[_sn.IN_PROP] = _remap(_sn._dict(mat, _sn.IN_PROP), upstream, keep_inputs, done, order)
    tree = new.node_tree
    if tree is not None:                    # a file texture linked straight into the material (older connections)
        for node in [n for n in tree.nodes if _is_tagged_group_node(n) and not n.get(_sn.TAG)]:
            g = _sn.group_of(node.node_tree.name)
            if upstream and g is not None:
                node.node_tree = _copy_group(g, upstream, keep_inputs, done, order)
                node.name = node.label = node.node_tree.name
            elif not keep_inputs:
                tree.nodes.remove(node)
    _sn.refresh()
    return order


def _wrap_duplicate(old):
    def duplicate(*args, **kwargs):
        names = [str(n) for n in _flatten(args)]
        if not names or not all(_kit_material(n) is not None or _sn.group_of(n) is not None for n in names):
            return old(*args, **kwargs)
        f = _shim._Flags("duplicate", kwargs)
        upstream = f.get("upstreamNodes", "un", False)
        keep = f.get("inputConnections", "ic", False)
        new_name = f.get("name", "n")
        f.get("returnRootsOnly", "rr", False)
        f.get("renameChildren", "rc", False)
        f.done()
        out = []
        for n in names:
            made = duplicate_shading(n, upstream, keep)
            if new_name and len(names) == 1:
                made[0] = _rename(made[0], str(new_name))
            out += made
        return out
    return duplicate


def _rename(old_name, new_name):
    taken = _nodes._all_names() - {old_name}
    target = _nodes.unique_node_name(new_name, taken)
    mat = bpy.data.materials.get(old_name)
    if mat is not None:
        mat.name = target
        return mat.name
    group = bpy.data.node_groups.get(old_name)
    group.name = target
    return group.name


# --- deleting ------------------------------------------------------------------------------------------------------

def _defaults():
    material = _material()
    return [m for m in bpy.data.materials if m.get(material.DEFAULT_PROP)]


def _assigned():
    out = set()
    for scene in bpy.data.scenes:
        for ob in scene.objects:
            out.update(s.material for s in ob.material_slots if s.material is not None)
    return out


def _release(mats):
    try:
        from ..ui.hypershade_materials import release_editors
    except ImportError:
        return
    release_editors(mats)


def _drop_from_selection(names):
    """The kit's non-DAG selection without the deleted nodes (Maya: a deleted node leaves the selection)."""
    names = set(names)
    items = _nodes._EXTRA.get("items") or []
    if any(n in names for n in items):
        _nodes._EXTRA["items"] = [n for n in items if n not in names]
        order = _nodes._EXTRA.get("order")
        if order:
            _nodes._EXTRA["order"] = ([n for n in order[0] if n not in names], [n for n in order[1] if n not in names])


def _remove_materials(doomed):
    material = _material()
    gone = [m.name for m in doomed]
    _release(doomed)
    touched = []
    for ob in bpy.data.objects:
        slots = getattr(ob, "material_slots", ())
        if any(s.material in doomed for s in slots):
            for s in slots:
                if s.material in doomed:
                    s.material = None
            touched.append(ob)
    for m in doomed:
        bpy.data.materials.remove(m)
    for ob in touched:      # the shape goes back to initialShadingGroup (Maya Materials: the default surface shader)
        if ob.data is not None and hasattr(ob.data, "materials") and \
                not any(m is not None for m in ob.data.materials):
            if ob.type == 'MESH':
                ob.data.polygons.foreach_set("material_index", [0] * len(ob.data.polygons))
            ob.data.materials.clear()
            if ob.type in material.SHADED_TYPES and material.maya_materials():
                material.give_default(ob)
    return gone


def delete_all_materials():
    """Edit > Delete All by Type > Shading Groups and Materials: every material but Maya's defaults; the deleted
    names."""
    keep = set(_defaults())
    doomed = [m for m in bpy.data.materials if not m.is_grease_pencil and m.library is None and m not in keep]
    gone = _remove_materials(doomed)
    _sn.refresh()
    _drop_from_selection(gone)
    return gone


def delete_unused():
    """Hypershade > Edit > Delete Unused Nodes: unassigned materials (not Maya's defaults), then the shading nodes
    feeding nothing that is kept (an assigned material, an object attribute) and the place3dTexture transforms only
    deleted textures used; the deleted names."""
    used = _assigned() | set(_defaults())
    doomed = [m for m in bpy.data.materials if not m.is_grease_pencil and m.library is None and m not in used]
    gone = _remove_materials(doomed)
    # shading nodes upstream of a kept material or of an object attribute stay
    roots = []
    for m in bpy.data.materials:
        roots += [_nodes.split_plug(s)[0] for s in _sn._dict(m, _sn.IN_PROP).values()] if m.get(_sn.IN_PROP) else []
        if m.node_tree is not None:
            roots += [n.node_tree.name for n in m.node_tree.nodes if _is_tagged_group_node(n)]
    for ob in bpy.data.objects:
        if ob.get(_sn.IN_PROP):
            roots += [_nodes.split_plug(s)[0] for s in _sn._dict(ob, _sn.IN_PROP).values()]
    keep = set(_sn._upstream(roots))
    places = set()
    dead = [g for g in _sn.all_nodes() if g.name not in keep]
    for g in _sn.all_nodes():
        src = _sn._dict(g, _sn.IN_PROP).get("placementMatrix")
        if src:
            (places if g in dead else keep).add(_nodes.split_plug(src)[0])
    for g in dead:
        gone.append(g.name)
        bpy.data.node_groups.remove(g)
    for name in sorted(places - keep):
        ob = bpy.data.objects.get(name)
        if ob is not None and ob.get("allset_node_type") == _sn.PLACE3D:
            gone.append(name)
            bpy.data.objects.remove(ob)
    _sn.refresh()
    _drop_from_selection(gone)
    return gone


def materials_of(obs):
    """The materials of objects ``obs`` in their order, each once (Select Materials from Objects)."""
    out = []
    for ob in obs:
        for slot in getattr(ob, "material_slots", ()):
            if slot.material is not None and slot.material.name not in out:
                out.append(slot.material.name)
    return out


def _wrap_hypershade(old):
    def hyperShade(*args, **kwargs):
        kw = dict(kwargs)
        smn = kw.pop("shaderNetworksSelectMaterialNodes", kw.pop("smn", False))
        if not smn:
            return old(*args, **kwargs)
        if kw or args:
            raise TypeError(f"hyperShade: Invalid flag '{next(iter(kw))}'" if kw else "hyperShade -smn takes no "
                            "objects")
        mats = materials_of(_shim._selection())
        _nodes.select_nodes(mats)
        return None
    return hyperShade


def _extend_shim():
    for name, wrap in (("duplicate", _wrap_duplicate), ("hyperShade", _wrap_hypershade)):
        old = getattr(_shim, name)
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = []
