# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 18a (values from GUI Maya 2027.3): Shape Editor groups, Buffer Curve >
Reference and the Trax Editor's Copy Channel Offsets / Group / Ungroup.

- ``select bs1`` picks a blendShape node (the mesh's shape-key block, kept beside the object selection like other
  non-DAG nodes; ``ls -sl`` lists it).
- Shape Editor > Edit > Group (``ShapeEditorNewGroup``, MEL ``blendShapeCreateGroupForSelected``): a new target
  directory ("Group 1", "Group 2" ... beside the root directory "Group") holding the targets picked in the Shape
  Editor; with none picked, the blendShape's newest target (the row Maya's editor keeps highlighted after the
  targets are made: GUI Maya moves ``tgt2`` of ``blendShape tgt tgt2 base``, parity 2855). The group takes the
  place of its first target in that target's directory. ``getAttr bs.targetDirectory[i].directoryName /
  .childIndices`` (targets >= 0, directories as -index) ``/ .parentIndex``, ``bs.parentDirectory[target]`` and
  ``-multiIndices`` of both read the tree (a blendShape without groups: one root directory holding every target).
- Graph Editor > Curves > Buffer Curve > Reference (``makeReferenceBufferCurve <editor>``): the buffer curve of each
  curve with selected keys becomes the referenced file's curve (a library override's reference); a curve that
  isn't from a reference keeps its buffer (GUI Maya: no error, Swap Buffer Curve still brings back the Snapshot,
  parity 2907).
- Trax Editor > Edit > Copy Channel Offsets (``copyClipChannelOffsets``): the source clip then the destination clip
  picked (one destination, same character). Every channel of a kit clip is Absolute (Maya's default; the NLA strips
  replace the channels), so the destination already has the source's offsets: nothing changes (parity 2912).
- Trax Editor > Edit > Group / Ungroup (``createCharacterSummary {}`` / ``removeFromCharacterSummary {}``): the
  picked clips join a new clip group of their character (no new character, the clips and their times unchanged,
  parity 2913 / 2914); Ungroup removes the groups of the picked clips.

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import re

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _flatten

_WRAPPED = ["select", "getAttr"]
_RUNTIME = ["ShapeEditorNewGroup"]
_PROCS = ["blendShapeCreateGroupForSelected", "makeReferenceBufferCurve", "copyClipChannelOffsets",
          "createCharacterSummary", "removeFromCharacterSummary"]
__all__ = _WRAPPED + _RUNTIME + _PROCS
MEL_PROCS = tuple(_PROCS)

_BASE = {}
DIRS = "allset_target_directories"      # Key: {"<index>": {"name", "parent", "children": ["t:<target>" | "d:<i>"]}}
GROUPS = "allset_clip_groups"           # scene: {"<group>": {"character": name, "clips": [instance names]}}
ROOT_NAME = "Group"
MSG_NO_BLEND_SHAPE = "Select a blendShape node or a mesh with a blendShape."
MSG_NO_TARGETS = "Select one or more targets in the Shape Editor."
MSG_TWO_CLIPS = "Select the source clip, then the destination clip."
MSG_SAME_CHARACTER = "Channel offsets can only be copied between clips of the same character."
MSG_NOT_GROUPED = "Select a clip in a group."


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


# --- blendShape nodes ------------------------------------------------------------------------------------------------

def _bs_key(name):
    """The shape-key block of blendShape node ``name`` (a mesh's Key), else None."""
    from ..ui import shape_editor
    key = bpy.data.shape_keys.get(str(name).rsplit("|", 1)[-1])
    if key is None or bpy.data.objects.get(key.name) is not None or shape_editor.owner(key) is None:
        return None
    return key


def select(*args, **kwargs):
    """``select``; also blendShape nodes (kept beside the object selection like other non-DAG nodes)."""
    from . import cmds_nodes
    names = [str(n) for n in _flatten(args)]
    nodes = [n for n in names if _bs_key(n) is not None]
    other = set(kwargs) - {"replace", "r", "add", "af", "addFirst"}
    if not nodes or other:
        return _BASE["select"](*args, **kwargs)
    add = any(kwargs.get(k) for k in ("add", "af", "addFirst"))
    rest = [n for n in names if n not in nodes]
    if rest:
        _BASE["select"](*rest, **kwargs)
    keep = add or bool(rest)
    items = cmds_nodes.extra_selection() if add else []
    items += [n for n in nodes if n not in items]
    cmds_nodes.select_nodes(items, keep_objects=keep)
    return None


def _target_names(key):
    from .cmds_deform_ops import _targets_of
    return [kb.name for kb in _targets_of(key)]


def _tree(key):
    """{index: {"name", "parent", "children"}} of ``key``'s target directories: the stored tree with removed
    targets / directories left out and targets it doesn't hold added to the root."""
    targets = _target_names(key)
    stored = key.get(DIRS)
    tree = {}
    if stored is not None:
        for i, d in stored.items():
            tree[int(i)] = {"name": str(d.get("name", ROOT_NAME)), "parent": int(d.get("parent", 0)),
                            "children": [str(c) for c in d.get("children", ())]}
    if 0 not in tree:
        tree[0] = {"name": ROOT_NAME, "parent": 0, "children": []}
    seen = set()
    for d in tree.values():
        kept = []
        for c in d["children"]:
            kind, _, ref = c.partition(":")
            ok = (kind == "t" and ref in targets and ref not in seen) or (kind == "d" and ref.isdigit() and
                                                                           int(ref) in tree and int(ref) != 0)
            if ok:
                kept.append(c)
                if kind == "t":
                    seen.add(ref)
        d["children"] = kept
    tree[0]["children"] += ["t:" + n for n in targets if n not in seen]
    return tree


def _store_tree(key, tree):
    key[DIRS] = {str(i): {"name": d["name"], "parent": d["parent"], "children": list(d["children"])}
                 for i, d in tree.items()}


def _child_indices(key, tree, i):
    targets = _target_names(key)
    out = []
    for c in tree[i]["children"]:
        kind, _, ref = c.partition(":")
        out.append(targets.index(ref) if kind == "t" else -int(ref))
    return out


def _parent_of(tree, entry):
    return next((i for i, d in tree.items() if entry in d["children"]), 0)


def _group_name(tree):
    taken = {d["name"] for d in tree.values()}
    if ROOT_NAME not in taken:
        return ROOT_NAME
    n = 1
    while f"{ROOT_NAME} {n}" in taken:
        n += 1
    return f"{ROOT_NAME} {n}"


def _directory_plug(key, plug, multi):
    """getAttr of a targetDirectory / parentDirectory plug, else None."""
    tree = _tree(key)
    targets = _target_names(key)
    if plug in ("targetDirectory", "tdr") and multi:
        return sorted(tree)
    if plug in ("parentDirectory", "pdr") and multi:
        return list(range(len(targets))) or None
    m = re.match(r"^(?:targetDirectory|tdr)\[(\d+)\]\.(directoryName|dtn|childIndices|chi|parentIndex|pnid)$", plug)
    if m and not multi:
        i = int(m.group(1))
        if i not in tree:
            return None
        attr = m.group(2)
        if attr in ("directoryName", "dtn"):
            return tree[i]["name"]
        if attr in ("childIndices", "chi"):
            return _child_indices(key, tree, i)
        return tree[i]["parent"]
    m = re.match(r"^(?:parentDirectory|pdr)\[(\d+)\]$", plug)
    if m and not multi:
        i = int(m.group(1))
        if i < len(targets):
            return _parent_of(tree, "t:" + targets[i])
    return None


def getAttr(*args, **kwargs):
    """``getAttr``; also a blendShape's targetDirectory / parentDirectory (Shape Editor groups)."""
    names = list(_flatten(args))
    multi = bool(kwargs.get("multiIndices", kwargs.get("mi", False)))
    if len(names) == 1 and not set(kwargs) - {"multiIndices", "mi"} and "." in str(names[0]):
        node, plug = str(names[0]).split(".", 1)
        key = _bs_key(node)
        if key is not None:
            value = _directory_plug(key, plug, multi)
            if value is not None:
                return value
    return _BASE["getAttr"](*args, **kwargs)


def _group_key():
    """The blendShape Shape Editor > Group works on: a selected blendShape node, the editor's current row, else the
    selected mesh's."""
    from . import cmds_nodes
    from ..ui import shape_editor
    for n in cmds_nodes.extra_selection():
        key = _bs_key(n)
        if key is not None:
            return key
    key = shape_editor._key_of(bpy.context)
    if key is None:
        raise RuntimeError(MSG_NO_BLEND_SHAPE)
    return key


def blendShapeCreateGroupForSelected(*args):
    """Shape Editor > Edit > Group: a new target directory holding the picked targets (see the module notes)."""
    from ..ui import shape_editor
    key = _group_key()
    targets = _target_names(key)
    picked = [n for n in shape_editor.picked_targets(bpy.context, key) if n in targets]
    if not picked:
        if not targets:
            raise RuntimeError(MSG_NO_TARGETS)
        picked = [targets[-1]]
    tree = _tree(key)
    entries = ["t:" + n for n in picked]
    parent = _parent_of(tree, entries[0])
    at = tree[parent]["children"].index(entries[0])
    new = max(tree) + 1
    for d in tree.values():
        d["children"] = [c for c in d["children"] if c not in entries]
    tree[parent]["children"].insert(min(at, len(tree[parent]["children"])), f"d:{new}")
    tree[new] = {"name": _group_name(tree), "parent": parent, "children": entries}
    _store_tree(key, tree)
    return tree[new]["name"]


def ShapeEditorNewGroup(*args, **kwargs):
    """Shape Editor > Edit > Group (runtime command)."""
    if list(_flatten(args)) or kwargs:
        raise TypeError("ShapeEditorNewGroup takes no arguments (it works on the selection)")
    return blendShapeCreateGroupForSelected()


# --- Buffer Curve > Reference ----------------------------------------------------------------------------------------

def makeReferenceBufferCurve(*args):
    """Graph Editor > Curves > Buffer Curve > Reference: the referenced file's curve as the buffer curve of each
    curve with selected keys; curves not from a reference keep their buffer. Returns how many buffers were set."""
    from ..operators import graph_buffers
    from .cmds_key_ops2 import has_selected_keys, scene_curves
    done = 0
    for ob, k, fc in scene_curves():
        if not has_selected_keys(fc):
            continue
        over = getattr(ob, "override_library", None)
        ref = getattr(over, "reference", None) if over is not None else None
        if ref is None or getattr(ref, "animation_data", None) is None:
            continue
        src = _ref_fcurve(ref, fc)
        if src is None:
            continue
        graph_buffers.snapshot(fc)
        owner = graph_buffers.graph_weights.owner(fc)
        owner[graph_buffers.PROP][graph_buffers.curve_key(fc)] = graph_buffers.read_keys(src)
        done += 1
    return done


def _ref_fcurve(ref, fc):
    """The F-curve of ``ref``'s action animating the same channel as ``fc``, else None."""
    from bpy_extras import anim_utils
    ad = ref.animation_data
    if ad is None or ad.action is None:
        return None
    bag = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
    if bag is None:
        return None
    return bag.fcurves.find(fc.data_path, index=fc.array_index)


# --- Trax Editor: Copy Channel Offsets, Group, Ungroup ---------------------------------------------------------------

def _cov18():
    from . import cmds_cov18_ops
    return cmds_cov18_ops


def _character(name):
    from ..operators import trax_clips
    for _ob, _tr, st in trax_clips.instances(bpy.context.scene, name):
        if st.action is not None:
            return str(st.action.get(trax_clips.CHARACTER, ""))
    return ""


def copyClipChannelOffsets(*args):
    """Trax Editor > Edit > Copy Channel Offsets: the first picked clip's channel offsets to the second."""
    clips = _cov18()._picked_clips(2)
    if len(clips) != 2:
        raise RuntimeError(MSG_TWO_CLIPS)
    if _character(clips[0]) != _character(clips[1]):
        raise RuntimeError(MSG_SAME_CHARACTER)
    return None             # every kit clip channel is Absolute: the destination already matches


def _groups(scene):
    """{group: {"character", "clips"}} with deleted clips left out (and empty groups dropped)."""
    from ..operators import trax_clips
    alive = set(trax_clips.instance_names(scene))
    out = {}
    for name, g in dict(scene.get(GROUPS, {})).items():
        clips = [str(c) for c in g.get("clips", ()) if str(c) in alive]
        if clips:
            out[str(name)] = {"character": str(g.get("character", "")), "clips": clips}
    return out


def _store_groups(scene, groups):
    scene[GROUPS] = groups


def createCharacterSummary(*args):
    """Trax Editor > Edit > Group: the picked clips into a new group of their character (a clip leaves its old
    group). Returns the group name."""
    from ..operators.naming import next_number
    scene = bpy.context.scene
    clips = _cov18()._picked_clips(1)
    groups = _groups(scene)
    for g in groups.values():
        g["clips"] = [c for c in g["clips"] if c not in clips]
    groups = {n: g for n, g in groups.items() if g["clips"]}
    name = f"group{next_number('group', set(groups))}"
    groups[name] = {"character": _character(clips[0]), "clips": list(clips)}
    _store_groups(scene, groups)
    return name


def removeFromCharacterSummary(*args):
    """Trax Editor > Edit > Ungroup: the groups of the picked clips removed (their clips stay on their tracks)."""
    scene = bpy.context.scene
    clips = _cov18()._picked_clips(1)
    groups = _groups(scene)
    hit = [n for n, g in groups.items() if set(g["clips"]) & set(clips)]
    if not hit:
        raise RuntimeError(MSG_NOT_GROUPED)
    _store_groups(scene, {n: g for n, g in groups.items() if n not in hit})
    return hit
