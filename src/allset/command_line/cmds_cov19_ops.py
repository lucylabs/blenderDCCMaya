# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity coverage batch 19 (parity scenarios 3000-3006; values from Maya 2027.3): the
Shape Editor menu commands.

- Shape Editor > Shapes > Merge Targets (``blendShape bs -e -mergeSource i -mergeSource j ... -mergeTarget k``): target
  k becomes the sum of the source targets' deltas, each times its current weight, plus k's own delta when k isn't a
  source itself (parity 3002-3004). The sources and every weight stay; a target index the blendShape doesn't have
  changes nothing.
- ``select bs.<target>`` (a blendShape target's weight plug) selects that plug: ``ls -sl`` lists it (Maya's
  ``ls -sl -objectsOnly`` gives the blendShape node), objects are deselected; other names go on to ``select`` as
  before. A plug selection is not a Shape Editor pick (GUI Maya with the editor closed, parity 3005).
- Shape Editor > Create > Add Combination Target (``AddCombinationTarget``): a new target driven by the targets
  picked in the Shape Editor (their product), like the editor's menu item. With no picks but a blendShape (or its
  target plugs) selected, GUI Maya still adds the target (``<base>N``) and its combinationShape node, with no
  driver targets: its weight stays 0 (parity 3005).
- Shape Editor > Edit > Deselect All (``ShapeEditorSelectNone``): clears the selection and the Shape Editor's picks.

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _flatten

_WRAPPED = ["blendShape", "select"]
_RUNTIME = ["AddCombinationTarget", "ShapeEditorSelectNone"]
__all__ = _WRAPPED + _RUNTIME
MEL_PROCS = ()

_BASE = {}
MSG_MERGE_EDIT = "blendShape: -mergeSource / -mergeTarget need -edit and the blendShape node"
MSG_NO_PICKS = "Select the targets that drive the combination in the Shape Editor"


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _pop(kw, long, short):
    out = None
    for k in (long, short):
        if k in kw:
            out = kw.pop(k)
    return out


# --- Merge Targets -----------------------------------------------------------------------------------------------------

def _merge(key, sources, target):
    """Target ``target`` (index among the Maya targets) = sum of weight * delta of ``sources`` (+ its own delta when
    it isn't a source)."""
    from .cmds_deform_ops import _targets_of
    blocks = _targets_of(key)
    if not 0 <= target < len(blocks):
        return False
    dst = blocks[target]
    ref = dst.relative_key or key.reference_key
    n = len(ref.data)
    total = [0.0] * (3 * n)
    if target not in sources:
        for i, (p, r) in enumerate(zip(dst.data, ref.data)):
            for a in range(3):
                total[3 * i + a] = p.co[a] - r.co[a]
    for s in sources:
        if not 0 <= s < len(blocks):
            continue
        kb = blocks[s]
        w = kb.value
        base = kb.relative_key or key.reference_key
        for i, (p, r) in enumerate(zip(kb.data, base.data)):
            for a in range(3):
                total[3 * i + a] += w * (p.co[a] - r.co[a])
    for i, r in enumerate(ref.data):
        dst.data[i].co = (r.co[0] + total[3 * i], r.co[1] + total[3 * i + 1], r.co[2] + total[3 * i + 2])
    return True


def blendShape(*args, **kwargs):
    """``blendShape``; also ``-e -mergeSource i ... -mergeTarget k`` (Shape Editor > Shapes > Merge Targets)."""
    if not any(k in kwargs for k in ("mergeSource", "mgs", "mergeTarget", "mgt")):
        return _BASE["blendShape"](*args, **kwargs)
    from .cmds_deform_ops import _shape_key
    kw = dict(kwargs)
    src = _pop(kw, "mergeSource", "mgs")
    dst = _pop(kw, "mergeTarget", "mgt")
    edit = any(kw.pop(k, False) for k in ("edit", "e"))
    if kw:
        raise TypeError("blendShape: Invalid flag '%s'" % sorted(kw)[0])
    names = [str(n) for n in _flatten(args)]
    if not edit or not names or src is None or dst is None:
        raise RuntimeError(MSG_MERGE_EDIT)
    sources = [int(s) for s in _flatten([src])]
    base, key = _shape_key(names[0])
    if _merge(key, sources, int(dst)):
        base.data.update()
        _shim._view_layer()
    return None


# --- target plug selection, Shape Editor picks -------------------------------------------------------------------------

def _target_plug(name):
    """(Key, target name) of ``bs.<target>``, else None."""
    from .cmds_r18a_ops import _bs_key
    from .cmds_deform_ops import _targets_of
    node, dot, attr = str(name).partition(".")
    if not dot or not attr:
        return None
    key = _bs_key(node)
    if key is None or attr not in {kb.name for kb in _targets_of(key)}:
        return None
    return key, attr


def _set_picks(key, names):
    wm = bpy.context.window_manager
    if hasattr(wm, "allset_se_picked"):
        wm.allset_se_picked = f"{key.name}/" + "\t".join(names) if key is not None and names else ""


def select(*args, **kwargs):
    """``select``; a blendShape target plug (``bs.t0``) is kept selected beside the objects (``ls -sl``), like
    other non-DAG selections."""
    from . import cmds_nodes
    names = [str(n) for n in _flatten(args)]
    plugs = [n for n in names if _target_plug(n) is not None]
    other = set(kwargs) - {"replace", "r", "add", "af", "addFirst"}
    if not plugs or other:
        return _BASE["select"](*args, **kwargs)
    add = any(kwargs.get(k) for k in ("add", "af", "addFirst"))
    rest = [n for n in names if n not in plugs]
    if rest:
        _BASE["select"](*rest, **kwargs)
    items = cmds_nodes.extra_selection() if add or rest else []
    items += [n for n in plugs if n not in items]
    cmds_nodes.select_nodes(items, keep_objects=add or bool(rest))
    return None


def _selected_key():
    """The Key of the first selected blendShape node or target plug (``bs`` / ``bs.t0``), else None."""
    from . import cmds_nodes
    from .cmds_r18a_ops import _bs_key
    for n in cmds_nodes.extra_selection():
        key = _bs_key(str(n).partition(".")[0])
        if key is not None:
            return key
    return None


def _add_undriven(key):
    """GUI Maya's Add Combination Target with no targets picked: a new target (``<base>N``) with a combinationShape
    node and no drivers (weight 0)."""
    from ..operators import blend_shapes_227 as bs
    from ..ui import shape_editor
    ob = shape_editor.owner(key)
    with shape_editor._object_mode(ob):
        kb = ob.shape_key_add(name=shape_editor.add_target_name(key, ob), from_mix=False)
    kb.value = 0.0
    if key.get(bs.COMB) is None:
        key[bs.COMB] = {}
    key[bs.COMB][kb.name] = {"inputs": [], "method": 0}
    bs.rebuild_combination(key, kb.name)
    ob.data.update()
    return kb


def AddCombinationTarget(*args, **kwargs):
    """Shape Editor > Create > Add Combination Target (runtime command): a new target driven by the picked targets."""
    if list(_flatten(args)) or kwargs:
        raise TypeError("AddCombinationTarget takes no arguments (it works on the Shape Editor's picks)")
    wm = bpy.context.window_manager
    name, _, rest = getattr(wm, "allset_se_picked", "").partition("/")
    key = bpy.data.shape_keys.get(name) if name else None
    picks = [n for n in rest.split("\t") if n] if key is not None else []
    if not picks:
        key = _selected_key()
        if key is None:
            raise RuntimeError(MSG_NO_PICKS)
        _add_undriven(key)
        _shim._view_layer()
        return None
    r = bpy.ops.allset.shape_add_combination(key=key.name, targets="\t".join(picks))
    if r != {'FINISHED'}:
        raise RuntimeError("AddCombinationTarget: the kit's Add Combination Target did not run")
    _shim._view_layer()
    return None


def ShapeEditorSelectNone(*args, **kwargs):
    """Shape Editor > Edit > Deselect All (runtime command): nothing selected, no target picked."""
    if list(_flatten(args)) or kwargs:
        raise TypeError("ShapeEditorSelectNone takes no arguments")
    _shim.select(clear=True)
    _set_picks(None, [])
    return None
