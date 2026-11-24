# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity coverage batch 11 (parity scenarios 1600-1729):

- ``blendShape bs -e -rm -t (base, index, target, weight)`` = Deform > Blend Shape > Remove: the target's shape
  key, its in-betweens and its combination record go.
- ``combinationShape -bs bs -cti i -dti j k`` = Shape Editor > Shapes > Set as Combination Target: target i's weight
  becomes the product of targets j, k (operators/blend_shapes_227.set_combination); returns None like Maya.
- ``lattice ffd -e -latticeReset`` / ``-removeTweaks`` = Deform > Lattice > Reset Lattice / Remove Lattice Tweaks:
  every lattice point back where the lattice's divisions put it.
- MakeShadowLinks = Lighting/Shading > Make Shadow Links on the selection (lightlink -make -shadow
  -useActiveLights -useActiveObjects): the selected lights cast shadows from the selected objects.
- ToggleJointLabels = Display > Animation > Joint Labels (displayJointLabels 2): the selected joints and the joints
  below them show / hide their labels (allset.joint_label_toggle).
- OptimizeScene = File > Optimize Scene Size (cleanUpScene 1, default options): empty transforms (no shape, no
  children, also once their empty children are gone) and unused materials / shading nodes go
  (cmds_hypershade_ops.delete_unused).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

__all__ = ["blendShape", "combinationShape", "lattice", "MakeShadowLinks", "ToggleJointLabels", "OptimizeScene"]

_BASE = {}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in ("blendShape", "lattice"):
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


# --- blendShape -e -rm / combinationShape ------------------------------------------------------------------------------

def _remove_target(key, name):
    from ..operators import blend_shapes_227 as bs
    from ..ui import shape_editor
    for w, _n in bs.inbetweens(key).get(name, []):
        bs.remove_inbetween(key, name, w)
    bs.remove_combination(key, name)
    ob = shape_editor.owner(key)
    with shape_editor._object_mode(ob):
        bs._drop_block(ob, key, bs.fix_name(name))
        bs._drop_block(ob, key, name)


def blendShape(*args, **kwargs):
    """``blendShape bs -e -rm -t (base, index, target, weight)``: Deform > Blend Shape > Remove of target ``index``
    (a list of tuples removes several). Everything else goes on to the blendShape registered before."""
    rm = kwargs.get("remove", kwargs.get("rm"))
    if not rm:
        return _BASE["blendShape"](*args, **kwargs)
    from .cmds_deform_ops import _shape_key, _targets_of
    f = _Flags("blendShape", kwargs)
    edit = f.get("edit", "e", False)
    f.get("remove", "rm")
    target = f.get("target", "t")
    f.done()
    names = list(_flatten(args))
    if not edit or not names or target is None:
        raise RuntimeError("blendShape: -remove needs -edit, the blendShape node and -target")
    _base, key = _shape_key(names[0])
    items = [target] if not isinstance(target[0], (list, tuple)) else list(target)
    blocks = _targets_of(key)
    doomed = []
    for item in items:
        index = int(item[1])
        if not 0 <= index < len(blocks):
            raise RuntimeError(f"blendShape: {names[0]} has no target {index}")
        doomed.append(blocks[index].name)
    for name in doomed:
        _remove_target(key, name)
    _shim._view_layer()
    return None


def combinationShape(*args, **kwargs):
    """``combinationShape -blendShape bs -combinationTargetIndex i -driverTargetIndex j k [-combineMethod 0]``:
    target i is driven by the product of targets j, k (Shape Editor > Shapes > Set as Combination Target)."""
    from ..operators import blend_shapes_227 as bs
    from .cmds_deform_ops import _shape_key, _targets_of
    f = _Flags("combinationShape", kwargs)
    node = f.get("blendShape", "bs")
    cti = f.get("combinationTargetIndex", "cti")
    dti = f.get("driverTargetIndex", "dti")
    method = int(f.get("combineMethod", "cm", 0))
    f.done()
    if node is None or cti is None or dti is None:
        raise RuntimeError("combinationShape: -blendShape, -combinationTargetIndex and -driverTargetIndex are needed")
    if list(_flatten(args)):
        raise TypeError("combinationShape takes no arguments")
    if not 0 <= method < len(bs.METHOD_IDS):
        raise RuntimeError(f"combinationShape: -combineMethod {method} is not supported")
    _base, key = _shape_key(node)
    blocks = _targets_of(key)
    drivers = [dti] if isinstance(dti, int) else list(_flatten(dti))
    try:
        target = blocks[int(cti)].name
        inputs = [blocks[int(i)].name for i in drivers]
    except IndexError:
        raise RuntimeError(f"combinationShape: {node} has no such target") from None
    bs.set_combination(key, target, inputs, bs.METHOD_IDS[method])
    _shim._view_layer()
    return None


# --- lattice -e -latticeReset / -removeTweaks --------------------------------------------------------------------------

def _lattice_object(name):
    name = str(name)
    for cand in (name, name + "Lattice"):
        ob = bpy.data.objects.get(cand)
        if ob is not None and ob.type == 'LATTICE':
            return ob
    ob = _shim._object(name)
    if ob is None or ob.type != 'LATTICE':
        raise RuntimeError(f"lattice: No lattice deformer named {name}")
    return ob


def lattice(*args, **kwargs):
    """``lattice ffd1 -e -latticeReset`` / ``-removeTweaks``: the lattice's points back to their undeformed grid
    (Deform > Lattice > Reset Lattice / Remove Lattice Tweaks). Everything else goes on to the lattice registered
    before."""
    edit = kwargs.get("edit", kwargs.get("e"))
    mine = {"edit", "e", "latticeReset", "lr", "removeTweaks", "rt"}
    if not edit or not set(kwargs) <= mine or len(set(kwargs) & (mine - {"edit", "e"})) == 0:
        return _BASE["lattice"](*args, **kwargs)
    f = _Flags("lattice", kwargs)
    f.get("edit", "e")
    reset = f.get("latticeReset", "lr", False)
    tweaks = f.get("removeTweaks", "rt", False)
    f.done()
    if not (reset or tweaks):
        return None
    names = list(_flatten(args))
    obs = [_lattice_object(n) for n in names] if names else [o for o in _shim._selection() if o.type == 'LATTICE']
    if not obs:
        raise RuntimeError("lattice: name the lattice deformer")
    for ob in obs:
        for p in ob.data.points:
            p.co_deform = p.co
        ob.data.update_tag()
    _shim._view_layer()
    return None


# --- runtime commands ------------------------------------------------------------------------------------------------

def MakeShadowLinks(*args, **kwargs):
    """Lighting/Shading > Make Shadow Links: the selected lights shadow the selected objects again."""
    _runtime("MakeShadowLinks", args, kwargs)
    sel = _shim._selection()
    lights = [o for o in sel if o.type == 'LIGHT']
    objs = [o for o in sel if o.type != 'LIGHT']
    if not lights or not objs:
        raise RuntimeError("MakeShadowLinks: select lights and objects")
    _shim.lightlink(make=True, shadow=True, light=[o.name for o in lights], object=[o.name for o in objs])
    return None


def ToggleJointLabels(*args, **kwargs):
    """Display > Animation > Joint Labels: the selected joints and the joints below them toggle their labels."""
    _runtime("ToggleJointLabels", args, kwargs)
    bpy.ops.allset.joint_label_toggle()
    _shim._view_layer()
    return None


def _empty_transforms():
    out = []
    for ob in bpy.context.scene.objects:
        if ob.type != 'EMPTY' or ob.children or _shim.shape_of(ob):
            continue
        try:
            if _shim.nodeType(ob.name) != "transform":
                continue
        except (RuntimeError, ValueError):
            continue
        out.append(ob)
    return out


def OptimizeScene(*args, **kwargs):
    """File > Optimize Scene Size (default options): empty transforms and unused materials / shading nodes go."""
    from . import cmds_hypershade_ops
    _runtime("OptimizeScene", args, kwargs)
    while True:
        doomed = _empty_transforms()
        if not doomed:
            break
        for ob in doomed:
            bpy.data.objects.remove(ob)
    cmds_hypershade_ops.delete_unused()
    _shim._view_layer()
    return None
