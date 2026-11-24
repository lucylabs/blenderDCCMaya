# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 7 (runtime commands run from a script):

- CutCurve = Curves > Cut (default options: cut all crossing curves): the kit's Cut Curve (operators/curves_maya.py).
  Maya names curve C's piece k ``<C>detachedCurve<k>`` (k from 2; the curve keeps the first piece) and selects each
  cut curve's new pieces, then the curve (parity 1148).
- Symmetrize = Edit Mesh > Symmetrize: the tool waits for a click on the seam edge (operators/poly_symmetrize.py);
  run from a script it moves nothing and, like GUI Maya 2027, leaves nothing selected (parity 1143).
- FlipMesh = Edit Mesh > Flip on an object selection: Maya changes nothing (parity 1144); flipping picked components
  is not supported here.
- AddTargetShape = Shape Editor > Create > Add Target on the Shape Editor's current blendShape row (ui/shape_editor.py);
  Maya run from a script, with no Shape Editor row picked, adds nothing even with the base selected (parity 1468).
- KeyBlendShapeTargetsWeight = Key > Set Blend Shape Target Weight Keys: GUI and headless Maya 2027 key nothing when
  it runs from a script with the base selected (parity 1474); the kit's menu item keys the weights (what its name
  says, operators/deformer_order.py).

Loaded by cmds_shim.py (``__all__`` are new commands)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

__all__ = ["CutCurve", "Symmetrize", "FlipMesh", "AddTargetShape", "KeyBlendShapeTargetsWeight"]


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _components_picked():
    return [s for s in (_shim.ls(selection=True) or []) if "." in str(s)]


def CutCurve(*args, **kwargs):
    """Curves > Cut on the selected curves: the pieces past each crossing become new curves."""
    from . import cmds_nodes
    _runtime("CutCurve", args, kwargs)
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    before = set(bpy.data.objects)
    picked = [o for o in _shim._selection() if o.type == 'CURVE']
    r = bpy.ops.allset.curve_cut('EXEC_DEFAULT')
    if r != {'FINISHED'}:
        print("# Warning: CutCurve: select two or more crossing curves")
        return None
    new = [o for o in bpy.data.objects if o not in before]
    order = []
    for ob in picked:
        base = f"{ob.name}detachedCurve"
        pieces = sorted((o for o in new if o.name.startswith(base) and o.name[len(base):].isdigit()),
                        key=lambda o: int(o.name[len(base):]))
        if pieces:
            order += [o.name for o in pieces] + [ob.name]
    cmds_nodes.select_nodes(order, keep_objects=True)
    return None


def Symmetrize(*args, **kwargs):
    """Edit Mesh > Symmetrize: the tool starts and waits for the seam edge; from a script nothing moves and the
    selection is cleared (GUI Maya 2027)."""
    _runtime("Symmetrize", args, kwargs)
    _shim.select(clear=True)
    return None


def FlipMesh(*args, **kwargs):
    """Edit Mesh > Flip: on an object selection Maya leaves the mesh as it is (a warning only)."""
    _runtime("FlipMesh", args, kwargs)
    if _components_picked():
        raise RuntimeError("FlipMesh: flipping picked components is not supported in Maya Workflow Kit; use the "
                           "Edit Mesh > Flip menu item")
    print("# Warning: FlipMesh: select the components to flip")
    return None


def AddTargetShape(*args, **kwargs):
    """Shape Editor > Create > Add Target: a new empty target on the Shape Editor's current blendShape."""
    from ..ui import shape_editor
    _runtime("AddTargetShape", args, kwargs)
    key, _index = shape_editor.current(bpy.context)
    if key is None:
        print("# Warning: AddTargetShape: select a blendShape in the Shape Editor")
        return None
    if bpy.ops.allset.shape_add_target('EXEC_DEFAULT') != {'FINISHED'}:
        raise RuntimeError("AddTargetShape: the kit's Add Target did not run")
    _shim._view_layer()
    return None


def KeyBlendShapeTargetsWeight(*args, **kwargs):
    """Key > Set Blend Shape Target Weight Keys run from a script: Maya 2027 sets no key."""
    from ..operators.deformer_order import SHAPE_TYPES
    _runtime("KeyBlendShapeTargetsWeight", args, kwargs)
    if not any(o.type in SHAPE_TYPES for o in _shim._selection()):
        raise RuntimeError("No shape was selected.")
    return None
