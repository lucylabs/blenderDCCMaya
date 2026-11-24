# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Bezier curve anchors: ``bezierAnchorPreset`` (Curves > Bezier Curves > Anchor Presets) and
``bezierAnchorState`` (Tangent Options) on the picked anchors (``bz.cv[3]``: cv[3k] = anchor k) through the kit's
operators (operators/curves_maya.py)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten


def _on_anchors(cmd, args, opid, **props):
    names = [str(n) for n in _flatten(args)]
    if names:
        _shim.select(names, replace=True)
    if bpy.context.mode != 'EDIT_CURVE':
        raise RuntimeError(f"{cmd}: select Bezier anchors (bezierCurve CVs)")
    mod, name = opid.split(".")
    getattr(getattr(bpy.ops, mod), name)('EXEC_DEFAULT', **props)
    return None


def bezierAnchorPreset(*args, **kwargs):
    """``bezierAnchorPreset -p 2`` on picked anchors: -preset 0 Bezier (smooth tangents), 1 Bezier Corner (broken
    tangents), 2 Corner (the tangents onto the anchor)."""
    f = _Flags("bezierAnchorPreset", kwargs)
    p = int(f.get("preset", "p", 0))
    f.done()
    if p not in (0, 1, 2):
        raise RuntimeError(f"bezierAnchorPreset: -preset {p} is not 0, 1 or 2")
    return _on_anchors("bezierAnchorPreset", args, "allset.bezier_anchor_preset", preset=str(p))


def bezierAnchorState(*args, **kwargs):
    """``bezierAnchorState -smooth 1`` / ``-even 1`` on picked anchors: -smooth 1 Smooth (0 Break) Anchor Tangents,
    -even 1 Even (0 Uneven) Anchor Tangents."""
    f = _Flags("bezierAnchorState", kwargs)
    sm = f.get("smooth", "sm")
    ev = f.get("even", "e")
    f.done()
    if sm is None and ev is None:
        raise RuntimeError("bezierAnchorState: give -smooth or -even")
    if sm is not None:
        _on_anchors("bezierAnchorState", args, "allset.bezier_anchor_state", state='SMOOTH' if sm else 'BREAK')
        args = ()
    if ev is not None:
        _on_anchors("bezierAnchorState", args, "allset.bezier_anchor_state", state='EVEN' if ev else 'UNEVEN')
    return None


__all__ = ["bezierAnchorPreset", "bezierAnchorState"]
