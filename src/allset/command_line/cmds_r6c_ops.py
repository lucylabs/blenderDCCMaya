# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 6 (curves):

- fitBspline = Curves > Fit B-spline: the cubic through a linear curve's CVs (``curves_math.fit_bspline``) as a new
  ``fitBsplineCurveN``; returns [fitBsplineCurveN, fitBsplineN] and selects the new curve.
- alignCurve = Curves > Align (position + tangent continuity, ``curves_math.align_ends``): the first curve moves
  onto the nearest end of the second; returns [curve1, curve2, alignCurveN], the second curve selected.
- polyLayoutUV -layout 1 -scale 2 (along U, stretch to square; no turns): the UV shells side by side along U in
  face order, bottoms on v = 0, then the row stretched to fill the 0-1 square (parity 338; Maya leaves no space
  between the shells here). Other layouts go on to the kit's Layout.
- LockCurveLength / UnlockCurveLength = Curves > Lock / Unlock Length on the selected curves (the shape's
  lockLength). Maya keeps the length under the CV manipulator, not for ``move`` commands: a ``move`` of a locked
  curve's CVs goes through as given (parity 1012).

Loaded by cmds_shim.py (``__all__`` are new commands, ``_extend_shim`` keeps the commands it wraps)."""

import re

import bmesh
import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_BASE = {}

def _curve_object(name, cmd):
    ob = _shim._object(str(name))
    if ob.type != 'CURVE' or not ob.data.splines:
        raise RuntimeError(f"{cmd}: {ob.name} is not a NURBS curve")
    return ob


# --- fitBspline -----------------------------------------------------------------------------------------------------

def fitBspline(*args, **kwargs):
    """``fitBspline curve -ch 1 -tol 0.01``: a new cubic ``fitBsplineCurveN`` through the CVs of a linear curve."""
    from ..operators import curves_maya, curves_math as cm, naming, scene_axes
    from .cmds_curve_ops import _node
    f = _Flags("fitBspline", kwargs)
    f.get("constructionHistory", "ch", True)
    f.get("tolerance", "tol", 0.01)
    f.get("caching", "cch", False)
    f.get("nodeState", "nds", 0)
    name = f.get("name", "n")
    f.done()
    names = [str(n) for n in _flatten(args)] or [o.name for o in _shim._selection()]
    if not names:
        raise RuntimeError("fitBspline: select a curve")
    out = []
    made = []
    for n in names:
        src = _curve_object(n, "fitBspline")
        c = curves_maya.maya_curve(src, world=True)
        if c.degree != 1 or c.periodic or len(c.cvs) < 2:
            raise RuntimeError(f"fitBspline: {src.name} is not a linear (degree 1) open curve")
        cvs, knots, deg = cm.fit_bspline(c.cvs)
        data = bpy.data.curves.new("fitBsplineCurveShape", 'CURVE')
        data.dimensions = '3D'
        ob = bpy.data.objects.new("fitBsplineCurve", data)
        scene_axes.new_object(ob)
        (bpy.context.collection or bpy.context.scene.collection).objects.link(ob)
        naming.apply_maya_name(ob, "fitBsplineCurve")
        curves_maya.set_maya_curve(ob, curves_maya.MCurve([tuple(p) for p in cvs], list(knots), deg))
        if name:
            _shim.set_name(ob, str(name))
        made.append(ob)
        out += [ob.name, _node("fitBspline", {"input": src.name, "output": ob.name})]
    _shim._view_layer()
    _shim._select_only(made)
    return out


# --- alignCurve -----------------------------------------------------------------------------------------------------

def alignCurve(*args, **kwargs):
    """``alignCurve crv1 crv2 -rpo 1``: crv1 moves onto the nearest end of crv2 (position and tangent, the kit's Align);
    returns [crv1, crv2, alignCurveN]."""
    from ..operators import curves_maya, curves_math as cm
    from .cmds_curve_ops import _node
    f = _Flags("alignCurve", kwargs)
    f.get("constructionHistory", "ch", True)
    f.get("replaceOriginal", "rpo", True)
    f.get("attach", "at", False)
    f.get("positionalContinuity", "pc", True)
    f.get("tangentContinuity", "tc", True)
    f.get("caching", "cch", False)
    f.get("nodeState", "nds", 0)
    f.done()
    names = [str(n) for n in _flatten(args)] or [o.name for o in _shim._selection()]
    if len(names) != 2:
        raise RuntimeError("alignCurve: give two curves")
    a, b = (_curve_object(n, "alignCurve") for n in names)
    ca = curves_maya.maya_curve(a, world=True)
    cb = curves_maya.maya_curve(b, world=True)
    if ca.periodic or cb.periodic or len(ca.cvs) < 2 or len(cb.cvs) < 2:
        raise RuntimeError("alignCurve: both curves must be open")
    new = cm.align_ends(ca.cvs, cb.cvs)
    curves_maya.set_maya_curve(a, curves_maya.MCurve([tuple(p) for p in new], ca.knots, ca.degree, ca.weights),
                               world=True)
    node = _node("alignCurve", {"input": [a.name, b.name]})
    _shim._view_layer()
    _shim._select_only([b])
    return [a.name, b.name, node]


# --- Lock / Unlock Length --------------------------------------------------------------------------------------------

def _set_lock(on):
    from ..operators import curves_207
    obs = [o for o in _shim._selection() if o.type == 'CURVE']
    for ob in obs:
        ob.data[curves_207.LOCK] = bool(on)
        if on:
            curves_207.remember(ob)
        else:
            curves_207._last.pop(ob.data.as_pointer(), None)
    return None


def LockCurveLength(*args, **kwargs):
    """Runtime command LockCurveLength (Curves > Lock Length) on the selected curves."""
    _Flags("LockCurveLength", kwargs).done()
    return _set_lock(True)


def UnlockCurveLength(*args, **kwargs):
    """Runtime command UnlockCurveLength (Curves > Unlock Length) on the selected curves."""
    _Flags("UnlockCurveLength", kwargs).done()
    return _set_lock(False)


_CV = re.compile(r"^(.+)\.(cv|ep)\[")


def _locked_curves(args):
    from ..operators import curves_207
    out = []
    for n in _flatten(args):
        m = _CV.match(n) if isinstance(n, str) else None
        ob = bpy.data.objects.get(m.group(1)) if m else None
        if ob is not None and ob.type == 'CURVE' and ob.data.get(curves_207.LOCK) and ob not in out:
            out.append(ob)
    return out


def _chain_move():
    """``move`` of CVs of a length-locked curve: the CVs go where the command puts them (Maya's lockLength works in
    the manipulator only). Wraps the ``move`` intercept (curve CVs are moved there, cmds_deform_ops2.py)."""
    from . import cmds_rig
    old = cmds_rig._INTERCEPT.get("move")
    if old is None or getattr(old, "_r6c", False):
        return

    def handler(fn, args, kwargs):
        from ..operators import curves_207
        locked = _locked_curves(args)
        if not locked:
            return old(fn, args, kwargs)
        curves_207._busy[0] = True
        try:
            result = old(fn, args, kwargs)
            if result is cmds_rig.PASS:
                result = fn(*args, **kwargs)
            _shim._view_layer()
        finally:
            curves_207._busy[0] = False
        for ob in locked:
            curves_207.remember(ob)
        return result
    handler._r6c = True
    cmds_rig._INTERCEPT["move"] = handler


# --- polyLayoutUV along U ---------------------------------------------------------------------------------------------

def _shells(bm, faces, uv):
    """UV shells of ``faces``: faces joined by an edge whose two ends have the same UVs in both, in face order."""
    key = {f.index: n for n, f in enumerate(faces)}
    parent = list(range(len(faces)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def same(a, b):
        return (a - b).length < 1e-6
    for f in faces:
        for loop in f.loops:
            other = loop.link_loop_radial_next
            if other is loop or other.face.index not in key:
                continue
            # the other face runs the edge the other way: its loop starts at this loop's end
            if same(loop[uv].uv, other.link_loop_next[uv].uv) and same(loop.link_loop_next[uv].uv, other[uv].uv):
                a, b = root(key[f.index]), root(key[other.face.index])
                if a != b:
                    parent[max(a, b)] = min(a, b)
    groups = {}
    for n, f in enumerate(faces):
        groups.setdefault(root(n), []).append(f)
    return [groups[k] for k in sorted(groups)]


def _layout_along_u(ob, ids, stretch):
    me = ob.data
    bm = bmesh.new()
    bm.from_mesh(me)
    try:
        uv = bm.loops.layers.uv.active
        if uv is None:
            raise RuntimeError(f"polyLayoutUV: {ob.name} has no UVs")
        bm.faces.ensure_lookup_table()
        faces = list(bm.faces) if ids is None else [bm.faces[i] for i in sorted(set(ids))]
        x = height = 0.0
        moves = []
        for shell in _shells(bm, faces, uv):
            us = [lp[uv].uv.x for f in shell for lp in f.loops]
            vs = [lp[uv].uv.y for f in shell for lp in f.loops]
            moves.append((shell, x - min(us), -min(vs)))
            x += max(us) - min(us)
            height = max(height, max(vs) - min(vs))
        if x <= 0.0 or height <= 0.0:
            return
        su, sv = (1.0 / x, 1.0 / height) if stretch else (1.0 / max(x, height),) * 2
        for shell, du, dv in moves:
            for f in shell:
                for lp in f.loops:
                    p = lp[uv].uv
                    lp[uv].uv = ((p.x + du) * su, (p.y + dv) * sv)
        bm.to_mesh(me)
        me.update()
    finally:
        bm.free()


def polyLayoutUV(*args, **kwargs):
    """``polyLayoutUV -l 1 -sc 2`` (along U, stretched to the square, shells not turned): the shells in a row
    along U, filling the square; any other layout: the kit's Layout (cmds_uv_ops.py)."""
    def flag(long, short, default):
        return kwargs.get(long, kwargs.get(short, default))
    if int(flag("layout", "l", 0)) != 1 or int(flag("scale", "sc", 1)) != 2 or int(flag("rotateForBestFit", "rbf", 0)):
        return _BASE["polyLayoutUV"](*args, **kwargs)
    from .cmds_poly_ops import _history, _ignored
    from .cmds_poly_ops2 import finish, inputs, targets
    f = _Flags("polyLayoutUV", kwargs)
    f.get("layout", "l")
    f.get("scale", "sc")
    f.get("rotateForBestFit", "rbf")
    f.get("percentageSpace", "ps")
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyLayoutUV", (("layoutMethod", "lm", None), ("flipReversed", "fr", None),
                                 ("separate", "se", None), ("worldSpace", "ws", None), ("uvSetName", "uvs", None),
                                 ("caching", "cch", None), ("nodeState", "nds", None)))
    f.done()
    context = bpy.context
    found = targets("polyLayoutUV", args, "f")
    if not found:
        raise RuntimeError("polyLayoutUV: no mesh or faces given or selected")
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            before = inputs(ob)
            _layout_along_u(ob, ids, True)
            n = finish(context, ob, before, "polyLayoutUV", ch)
            if n is not None:
                out.append(n)
    _shim._select_only(list(found))
    return out


def _extend_shim():
    _chain_move()
    for fn in (polyLayoutUV,):
        old = getattr(_shim, fn.__name__)
        _BASE[fn.__name__] = old
        fn.__wrapped__ = old
        setattr(_shim, fn.__name__, fn)


__all__ = ["fitBspline", "alignCurve", "LockCurveLength", "UnlockCurveLength"]
