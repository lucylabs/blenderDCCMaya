# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, gaps lane: Trax Match Clips (values from Maya 2027.3, measured in mayapy, parity 2931-2935).

- ``clipMatching -clipSrc <clip> <0-1> -clipDst <clip> <0-1> -matchTranslation 0|1|2 -matchRotation 0|1|2`` with the
  character and the match element selected (or named): the source clip gets the offset that puts its offset object
  (the character's clip ghost root, Set Clip Ghost Root) at the source percentage onto the destination clip's pose at
  the destination percentage (0 None, 1 Full, 2 Projected on the ground plane; operators/trax_match.py has the rules).
  The current time ends at the destination's match time (Maya). No ghost root: "No offset object has been specified for the selected character." (Maya's Match Clips message). A
  match element under the ghost root is matched through its current offset from the root.
- ``getAttr <clip>.offsetXform`` (``.oxf``): the clip's offset matrix, 16 numbers row major (identity when unmatched).
- ``select`` remembers the character names it was given (``SELECTED_CHARACTERS``, for clipMatching); a character
  named with other nodes (``select char1 box``, which the kit's select refuses) selects the other nodes.

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["getAttr", "select"]
__all__ = _WRAPPED + ["clipMatching"]
MEL_PROCS = ()

_BASE = {}
SELECTED_CHARACTERS = "allset_selected_characters"     # scene: character names the last select picked
MSG_NO_OFFSET = "No offset object has been specified for the selected character."
MSG_NO_CLIP = "clipMatching: no clip named '{}'"


def _extend_shim():
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _characters(scene):
    from ..operators import character_sets as cs
    return {ks.bl_label: ks for ks in cs.characters(scene)}


def _clip_strip(scene, name):
    from ..operators import trax_clips
    for ob, _tr, st in trax_clips.clip_strips(scene):
        if st.name == name:
            return ob, st
    return None, None


# --- select / getAttr ---------------------------------------------------------------------------------------------

def select(*args, **kwargs):
    """Maya ``select``: the selection as before; character names are also kept as the selected characters (a
    character with other nodes, ``select char1 box``, selects the nodes and keeps the character for clipMatching)."""
    scene = bpy.context.scene
    names = list(_flatten(args))
    chars = _characters(scene)
    picked = [n for n in names if isinstance(n, str) and n in chars]
    adding = kwargs.get("add") or kwargs.get("af") or kwargs.get("tgl") or kwargs.get("toggle")
    if picked:
        scene[SELECTED_CHARACTERS] = picked
    elif not adding and SELECTED_CHARACTERS in scene:
        del scene[SELECTED_CHARACTERS]
    rest = [n for n in names if n not in picked]
    if not picked or not rest:
        return _BASE["select"](*args, **kwargs)
    try:
        return _BASE["select"](*args, **kwargs)
    except ValueError:
        return _BASE["select"](*rest, **kwargs)


def getAttr(*args, **kwargs):
    """``getAttr <clip>.offsetXform``: the Match Clips offset (16 floats, identity when unmatched)."""
    names = list(_flatten(args))
    if len(names) == 1 and isinstance(names[0], str) and "." in names[0] and not kwargs:
        node, attr = names[0].split(".", 1)
        if attr in ("offsetXform", "oxf"):
            scene = bpy.context.scene
            _ob, st = _clip_strip(scene, node)
            if st is not None:
                from ..operators import trax_eval, trax_match
                xf = trax_eval.attrs(scene, node)["offsetXform"]
                return list(xf) if xf else list(trax_match.IDENTITY)
    return _BASE["getAttr"](*args, **kwargs)


# --- clipMatching -------------------------------------------------------------------------------------------------

def _pose(scene, ob, st, pct, with_offset):
    """The ghost root's pose (Maya translate, rotate degrees) clip ``st`` gives at ``pct`` of its source range."""
    from ..operators import trax_eval, trax_match
    from .. import compat
    s = st.action_frame_start + float(pct) * (st.action_frame_end - st.action_frame_start)
    fcs = {(f.data_path, f.array_index): f for f in compat.action_fcurves(st.action, st.action_slot)
           if f.data_path in (trax_match.LOC, trax_match.ROT) and not f.mute}
    vals = {}
    for path in (trax_match.LOC, trax_match.ROT):
        cur = getattr(ob, path)
        vals[path] = [fcs[(path, i)].evaluate(s) if (path, i) in fcs else cur[i] for i in range(3)]
    t, r = trax_match.to_maya_pose(vals[trax_match.LOC], vals[trax_match.ROT])
    if with_offset:
        xf = trax_eval.attrs(scene, st.name)["offsetXform"]
        if xf:
            t, r = trax_match.apply(t, r, xf, trax_match.maya_order(ob))
    return t, r


def _element_pose(root, node, pose):
    """The match element's pose when the root has ``pose``: its current offset from the root carried along."""
    if node is None or node == root:
        return pose
    from mathutils import Matrix
    from ..operators import trax_match
    order = trax_match.maya_order(root)
    t, r = pose
    rel = root.matrix_world.inverted() @ node.matrix_world
    loc, rot = trax_match.to_maya_pose(rel.to_translation(), rel.to_euler(root.rotation_mode))
    # column form: world = P_root @ rel
    pr = Matrix.Translation(t) @ trax_match.rot_col(r, order).to_4x4()
    rr = Matrix.Translation(loc) @ trax_match.rot_col(rot, order).to_4x4()
    w = pr @ rr
    import math
    e = w.to_3x3().to_euler(order.upper())
    return w.to_translation(), tuple(math.degrees(a) for a in e)


def clipMatching(*args, **kwargs):
    """``clipMatching -cs clip pct -cd clip pct -mt n -mr n`` (module notes); returns None like Maya."""
    from ..operators import trax_eval, trax_match
    from . import cmds_trax_ops
    f = _Flags("clipMatching", kwargs)
    src = f.get("clipSrc", "cs")
    dst = f.get("clipDst", "cd")
    mt = int(f.get("matchTranslation", "mt", 0))
    mr = int(f.get("matchRotation", "mr", 0))
    f.done()
    if not src or not dst:
        raise RuntimeError("clipMatching: give -clipSrc and -clipDst")
    scene = bpy.context.scene
    (sname, spct), (dname, dpct) = src, dst
    sob, sst = _clip_strip(scene, sname)
    dob, dst_st = _clip_strip(scene, dname)
    if sst is None:
        raise RuntimeError(MSG_NO_CLIP.format(sname))
    if dst_st is None:
        raise RuntimeError(MSG_NO_CLIP.format(dname))
    roots = scene.get(cmds_trax_ops.ROOT) or {}
    names = [n for n in _flatten(args) if isinstance(n, str)]
    chars = [n for n in names if n in _characters(scene)] or list(scene.get(SELECTED_CHARACTERS) or [])
    root_name = next((roots[c] for c in chars if c in roots), None)
    if root_name is None and not chars:
        root_name = sob.name if sob.name in set(roots.values()) else None
    root = bpy.data.objects.get(root_name) if root_name else None
    if root is None:
        raise RuntimeError(MSG_NO_OFFSET)
    elems = [bpy.data.objects.get(n) for n in names if n not in chars] if names else \
        [o for o in bpy.context.selected_objects]
    node = next((o for o in elems if o is not None), None)
    ps = _element_pose(root, node, _pose(scene, root, sst, spct, False))
    pd = _element_pose(root, node, _pose(scene, root, dst_st, dpct, True))
    xf = trax_match.offset(ps, pd, mt, mr, trax_match.maya_order(root))
    trax_eval.set_attr(scene, sname, "offsetXform", xf)
    # Maya leaves the current time at the destination clip's match time (mayapy, parity 2931-2935)
    scale = dst_st.scale if dst_st.scale > 1e-9 else 1.0
    _shim.currentTime(dst_st.frame_start + float(dpct) * (dst_st.action_frame_end - dst_st.action_frame_start) * scale)
    return None
