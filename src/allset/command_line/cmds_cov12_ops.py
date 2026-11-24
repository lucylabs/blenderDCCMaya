# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity coverage batch 12 (parity scenarios 1800-1984; values from Maya 2027.3):

- Hypershade > Create: more utility / texture nodes for ``shadingNode`` (``cmds_shading_nodes.TYPES``, names,
  attributes and defaults from the parity goldens 1800-1874): the Maya 2026 Math and Math Linear utilities (and / or
  / not, quaternion, matrix and conversion nodes), the lookdevKit Float / Color Condition, Mask, Logic and
  (un)premultiply nodes, choice / chooser / curveInfo / surfaceInfo / frameCache, Surf. Luminance, Bulge / Cloth /
  Mandelbrot / Ocean / Crater / Snow / Mandelbrot 3D / Env Chrome / Stencil / Projection, Array Mapper, Blend Device
  and Light Info. ``getAttr`` on an output computes and / or / not, negate, the conditions and (un)premultiply; the
  other nodes keep their values and connections (their outputs read 0 like the kit's other unevaluated utilities).
- Display > NURBS > CVs / Edit Points / Hulls / Surface Origins, Display > Transform Display > Rotate Pivots / Scale
  Pivots / Selection Handles, Display > Animation > Lattice Points / Lattice Shape (``toggle`` and the Toggle*
  runtime commands) and Display > NURBS > Hull / Rough / Medium / Fine: the Maya display attributes
  (``dispCV``, ``displayRotatePivot``, ``dispPoints``, ``curvePrecision`` ...) are kept on the object
  (``DISPLAY_PROP``) for getAttr / setAttr; Blender draws none of these per object.
- Display > Polygons > Custom Polygon Display (option-box defaults: face normals, border width 3, invisible faces).
- Display > Per Camera Visibility: ``perCameraVisibility`` (-exclusive / -hide, -remove, -removeCamera, -removeAll,
  ``perCameraVisibility -c cam -q -ex`` in MEL) kept per camera (``PCV_PROP``); Blender has no per-camera drawing.
- Edit > Delete All by Type > Non-particle Expressions / Controllers / Rigid Constraints / Sculpt Objects,
  Edit > Delete by Type > Non-particle Expressions, Select > All by Type > Rigid Constraints / Sculpt Objects;
  ``ls -type partition / expression / controller``.
- Deform > Wire > Show Base Wire / Parent Base Wire (defaults: the curve and its base wire grouped as
  ``<curve>Wires``).
- Create > Sets > Partition (an empty ``partition1``).
- Key > Scene Time Warp > Select / Enable Scene Time Warp, Skeleton > Enable IK Handle Snap (``ikSystem -snap``),
  Constrain > Modify Constrained Axis (defaults: every axis, no offset), Deform > Display Intermediate Objects.
- Lighting/Shading > Assign Favorite Material (``createAndAssignShader <type> ""``): a new material and its shading
  group on the selection.
- ``selectPref -trackSelectionOrder`` (the kit always keeps the selection order).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from . import cmds_nodes as _nodes
from . import cmds_shading_nodes as _sn

__all__ = ["toggle", "getAttr", "setAttr", "ls", "perCameraVisibility", "ikSystem", "selectPref", "createAndAssignShader",
           "ToggleCVs", "ToggleEditPoints", "ToggleHulls", "ToggleSurfaceOrigin", "ToggleRotationPivots",
           "ToggleScalePivots", "ToggleSelectionHandles", "ToggleLatticePoints", "ToggleLatticeShape",
           "NURBSSmoothnessHull", "NURBSSmoothnessRough", "NURBSSmoothnessMedium", "NURBSSmoothnessFine",
           "CustomPolygonDisplay", "DeleteAllExpressions", "DeleteExpressions", "DeleteAllControllers",
           "DeleteAllRigidConstraints", "SelectAllRigidConstraints", "DeleteAllSculptObjects",
           "SelectAllSculptObjects", "CreatePartition", "SelectTimeWarp", "EnableTimeWarp", "ToggleIKHandleSnap",
           "ModifyConstraintAxis", "DisplayIntermediateObjects", "ShowBaseWire", "ParentBaseWire"]
MEL_PROCS = ("createAndAssignShader", "perCameraVisibility")

_BASE = {}
DISPLAY_PROP = "allset_cov12_display"     # object: {Maya display attribute: value} (NURBS, transform, lattice)
PCV_PROP = "allset_per_camera_vis"        # scene: {camera: {"ex": [objects], "hi": [objects]}}
WARP_OFF_PROP = "allset_timewarp_off"     # scene: the scene time warp is disabled (time1.enableTimewarp 0)


def _extend_shim():
    """Keep the commands this module wraps (as registered before it); add the Hypershade node types."""
    for name in ("toggle", "getAttr", "setAttr", "ls"):
        _BASE.setdefault(name, getattr(_shim, name))
    _add_node_types()


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


# --- Hypershade node types -------------------------------------------------------------------------------------------

F, B, I, V3, M = _sn.F, _sn.B, _sn.I, _sn.V3, _sn.M
_row, _xyz, _rgb = _sn._row, _sn._xyz, _sn._rgb


def _quat(name, default=(0.0, 0.0, 0.0, 1.0)):
    """A quaternion compound as its four children (getAttr / setAttr on X / Y / Z / W)."""
    return [_row(name + c, F, v) for c, v in zip("XYZW", default)]


def _util(rows, out=()):
    return {"cat": _sn.UTILITY, "in": list(rows), "out": list(out), "short": {"i": "input", "o": "output"}}


_OUT = [_row("output", F)]
_OUT_B = [_row("output", B)]
_OUT_V = [_xyz("output")]
_OUT_Q = _quat("outputQuat")
_OUT_M = [_row("outputMatrix", M)]
_OUT_C = [_rgb("outColor"), _row("outAlpha", F)]
_MAT_ROW = [_row("input", I, 0), _row("matrix", M)]
_OUT_4 = [_row("output" + c, F) for c in "XYZW"]
_IDENT = {f"in{r}{c}": 1.0 if r == c else 0.0 for r in range(4) for c in range(4)}

NODE_TYPES = {
    "and": _util([_row("input1", B, False), _row("input2", B, False)], _OUT_B),
    "or": _util([_row("input1", B, False), _row("input2", B, False)], _OUT_B),
    "not": _util([_row("input", B, False)], _OUT_B),
    "axisAngleToQuat": _util([_xyz("inputAxis"), _row("inputAngle", F, 0.0)], _OUT_Q),
    "eulerToQuat": _util([_xyz("inputRotate"), _row("inputRotateOrder", I, 0)], _OUT_Q),
    "quatToAxisAngle": _util(_quat("inputQuat"), [_xyz("outputAxis"), _row("outputAngle", F)]),
    "quatToEuler": _util([*_quat("inputQuat"), _row("inputRotateOrder", I, 0)], [_xyz("outputRotate")]),
    "timeToUnitConversion": _util([_row("input", F, 0.0)], _OUT),
    "unitToTimeConversion": _util([_row("input", F, 0.0)], _OUT),
    "angleBetween": _util([_xyz("vector1", (0.0, 1.0, 0.0)), _xyz("vector2", (0.0, 0.0, 1.0))],
                          [_row("angle", F), _xyz("euler"), _xyz("axis")]),
    "blendWeighted": {**_util([], _OUT), "multi": {"input": {"kind": F}, "weight": {"kind": F}}},
    "negate": _util([_row("input", F, 0.0)], _OUT),
    **{t: _util([*_quat("input1Quat"), *_quat("input2Quat")], _OUT_Q) for t in ("quatAdd", "quatProd", "quatSub")},
    **{t: _util(_quat("inputQuat"), _OUT_Q) for t in ("quatConjugate", "quatInvert", "quatNegate", "quatNormalize")},
    "quatSlerp": _util([_row("inputT", F, 0.0), _row("angleInterpolation", I, 0), *_quat("input1Quat"),
                        *_quat("input2Quat")], _OUT_Q),
    "addMatrix": _util([], [_row("matrixSum", M)]),
    "multMatrix": _util([], [_row("matrixSum", M)]),
    "wtAddMatrix": _util([], [_row("matrixSum", M)]),
    "axisFromMatrix": _util([_row("input", M), _row("axis", I, 0)], _OUT_V),
    "columnFromMatrix": _util(_MAT_ROW, _OUT_4),
    "rowFromMatrix": _util(_MAT_ROW, _OUT_4),
    "determinant": _util([_row("input", M)], _OUT),
    "fourByFourMatrix": _util([_row(k, F, v) for k, v in _IDENT.items()], [_row("output", M)]),
    "holdMatrix": _util([_row("inMatrix", M)], [_row("outMatrix", M)]),
    "inverseMatrix": _util([_row("inputMatrix", M)], _OUT_M),
    "transposeMatrix": _util([_row("inputMatrix", M)], _OUT_M),
    "multiplyPointByMatrix": _util([_xyz("input"), _row("matrix", M)], _OUT_V),
    "multiplyVectorByMatrix": _util([_xyz("input"), _row("matrix", M)], _OUT_V),
    "rotationFromMatrix": _util([_row("input", M), _row("rotateOrder", I, 0)], _OUT_V),
    "scaleFromMatrix": _util([_row("input", M)], _OUT_V),
    "translationFromMatrix": _util([_row("input", M)], _OUT_V),
    "pointMatrixMultDL": _util([_xyz("inPoint"), _row("inMatrix", M), _row("vectorMultiply", B, False)], _OUT_V),
    "choice": {**_util([_row("selector", I, 0)], _OUT), "multi": {"input": {"kind": F}}},
    "chooser": _util([], []),
    "curveInfo": _util([], [_row("arcLength", F)]),
    "surfaceInfo": _util([], []),
    "frameCache": _util([_row("varyTime", F, 0.0), _row("stream", F, 0.0)], [_row("varying", F)]),
    "colorLogic": _util([_rgb("colorA", (1.0, 0.0, 0.5)), _rgb("colorB", (1.0, 0.0, 0.5)), _row("operation", I, 0)],
                        [_row("outBool", B)]),
    "floatLogic": _util([_row("floatA", F, 1.0), _row("floatB", F, 1.0), _row("operation", I, 0)],
                        [_row("outBool", B)]),
    "floatCondition": _util([_row("floatA", F, 1.0), _row("floatB", F, 1.0), _row("condition", B, False)],
                            [_row("outFloat", F)]),
    "floatMask": _util([_row("inFloat", F, 1.0), _row("mask", F, 0.0)], [_row("outFloat", F)]),
    "colorCondition": _util([_rgb("colorA", (1.0, 0.0, 0.0)), _row("alphaA", F, 1.0), _rgb("colorB", (0.0, 1.0, 0.0)),
                             _row("alphaB", F, 1.0), _row("condition", B, False)], _OUT_C),
    "colorMask": _util([_rgb("inColor", (0.3, 0.3, 0.3)), _row("inAlpha", F, 1.0), _row("preserveColor", B, False),
                        _rgb("mask"), _row("maskAlpha", F, 1.0), _row("maskAlphaIsLuminance", B, True)], _OUT_C),
    "premultiply": _util([_rgb("inColor", (0.3, 0.3, 0.3)), _row("inAlpha", F, 0.0)], _OUT_C),
    "unpremultiply": _util([_rgb("inColor", (1.0, 0.0, 0.5)), _row("inAlpha", F, 0.0)], _OUT_C),
    "surfaceLuminance": _util([_xyz("normalCamera", (0.0, 0.0, 1.0))], [_row("outValue", F)]),
    "arrayMapper": _util([_row("minValue", F, 0.0), _row("maxValue", F, 1.0)], []),
    "blendDevice": _util([_row("blender", F, 1.0), _row("time", F, 1.0)], _OUT),
    "lightInfo": _util([_row("lightDirectionOnly", B, False)], [_xyz("lightPosition"), _xyz("lightDirection")]),
    # textures
    "bulge": _sn._tex(2, [_row("uWidth", F, 0.1), _row("vWidth", F, 0.1)]),
    "cloth": _sn._tex(2, [_row("uWidth", F, 0.75), _row("vWidth", F, 0.75)]),
    "mandelbrot": _sn._tex(2, [_row("centerU", F, 0.0), _row("centerV", F, 0.0)]),
    "ocean": _sn._tex(2, [_row("time", F, 0.0), _row("scale", F, 10.0)]),
    "stencil": _sn._tex(2, [_row("mask", F, 0.0), _row("edgeBlend", F, 0.0)]),
    "crater": _sn._tex(3, []),
    "snow": _sn._tex(3, []),
    "mandelbrot3D": _sn._tex(3, []),
    "projection": _sn._tex(3, []),
    "envChrome": _sn._tex("env", []),
}
# Math Linear Utilities: the same nodes on linear (distance) values
LINEAR = {t + "DL": t for t in ("angleBetween", "negate", "axisFromMatrix", "columnFromMatrix", "determinant",
                                "multiplyPointByMatrix", "multiplyVectorByMatrix", "rowFromMatrix", "scaleFromMatrix",
                                "translationFromMatrix")}


def _add_node_types():
    if "and" in _sn.TYPES:
        return
    _sn.TYPES.update(NODE_TYPES)
    _sn.TYPES.update({dl: dict(NODE_TYPES[base]) for dl, base in LINEAR.items()})
    _sn.TYPES["distanceBetweenDL"] = dict(_sn.TYPES["distanceBetween"])
    _sn.TEXTURE_TYPES = tuple(t for t, s in _sn.TYPES.items() if s["cat"] == _sn.TEXTURE)
    _sn.TEXTURE_3D = tuple(t for t, s in _sn.TYPES.items() if s.get("dim") == 3)
    for t in list(NODE_TYPES) + list(LINEAR) + ["distanceBetweenDL"]:
        chain = _sn._chain_of(t, _sn.TYPES[t])
        _sn._CHAINS[t] = chain
        _nodes.CHAINS.setdefault(t, list(chain))
    base = _sn._compute_more
    if getattr(base, "_cov12", False):
        return

    def _compute_more(maya_type, A, g, k, leaf):
        out = _compute(maya_type, A, g, k, leaf)
        return out if out is not None else base(maya_type, A, g, k, leaf)
    _compute_more._cov12 = True
    _sn._compute_more = _compute_more


def _compute(t, A, g, k, leaf):
    """Outputs of the batch-12 nodes that are evaluated (None: not one of them)."""
    t = LINEAR.get(t, t)
    if t == "and":
        return A.min(g("input1"), g("input2"))
    if t == "or":
        return A.max(g("input1"), g("input2"))
    if t == "not":
        return A.sub(1.0, g("input"))
    if t == "negate":
        return A.sub(0.0, g("input"))
    if t == "floatCondition":
        return g("floatA") if k("condition") else g("floatB")
    if t == "colorCondition":
        side = "A" if k("condition") else "B"
        return g("alpha" + side) if leaf == "outAlpha" else g("color" + side + leaf[-1])
    if t in ("premultiply", "unpremultiply"):
        a = g("inAlpha")
        if leaf == "outAlpha":
            return a
        c = g("inColor" + leaf[-1])
        return A.mul(c, a) if t == "premultiply" else A.select(A.gt(a, 0.0), A.div(c, A.max(a, 1e-12)), c)
    return None                 # the rest: 0 like the other utilities whose outputs only a render gives


# --- display attributes kept on the object (NURBS, transform, lattice) -----------------------------------------------

_NURBS = {"dispCV": False, "dispEP": False, "dispHull": False, "dispOrigin": False, "simplifyMode": 0,
          "simplifyU": 1, "simplifyV": 1, "divisionsU": 0, "divisionsV": 0, "curvePrecision": 4,
          "curvePrecisionShaded": 1}
_TRANSFORM = {"displayRotatePivot": False, "displayScalePivot": False, "displayHandle": False}
_LATTICE = {"dispPoints": False, "dispLattice": True}
_SHORTS = {"dcv": "dispCV", "dep": "dispEP", "dh": "dispHull", "dor": "dispOrigin", "dsp": "displayScalePivot",
           "drp": "displayRotatePivot", "dsh": "displayHandle", "dp": "dispPoints", "dl": "dispLattice",
           "smo": "simplifyMode", "su": "simplifyU", "sv": "simplifyV", "du": "divisionsU", "dv": "divisionsV",
           "cpr": "curvePrecision", "cps": "curvePrecisionShaded"}


def _table(ob, shape):
    if shape and ob.type in ('SURFACE', 'CURVE'):
        return _NURBS
    if shape and ob.type == 'LATTICE':
        return _LATTICE
    if not shape:
        return _TRANSFORM
    return {}


def _display_plug(text):
    """(object, attribute, default) of a kept display attribute plug, or None."""
    node, attr = _nodes.split_plug(str(text))
    if not attr:
        return None
    found = _nodes._dag(node)
    if found is None:
        return None
    kind, ob = found
    attr = _SHORTS.get(attr, attr)
    table = _table(ob, kind == 'S')
    if attr not in table:
        return None
    return ob, attr, table[attr]


def _display_get(ob, attr, default):
    raw = ob.get(DISPLAY_PROP)
    data = raw.to_dict() if raw is not None and hasattr(raw, "to_dict") else dict(raw or {})
    v = data.get(attr, default)
    return bool(v) if isinstance(default, bool) else int(v)


def _display_set(ob, attr, value):
    raw = ob.get(DISPLAY_PROP)
    data = raw.to_dict() if raw is not None and hasattr(raw, "to_dict") else dict(raw or {})
    data[attr] = value
    ob[DISPLAY_PROP] = data


def getAttr(*args, **kwargs):
    """``getAttr``; also the display attributes kept here and ``time1.enableTimewarp``."""
    if args and not kwargs:
        found = _display_plug(args[0])
        if found is not None:
            return _display_get(*found)
        if _nodes.split_plug(str(args[0])) in (("time1", "enableTimewarp"), ("time1", "etw")):
            return bool(_BASE["getAttr"](*args)) and not bpy.context.scene.get(WARP_OFF_PROP, False)
    return _BASE["getAttr"](*args, **kwargs)


def setAttr(*args, **kwargs):
    """``setAttr``; also the display attributes kept here."""
    if len(args) >= 2 and not {k for k in kwargs if k not in ("type", "typ")}:
        found = _display_plug(args[0])
        if found is not None:
            ob, attr, default = found
            vals = list(_flatten(args[1:]))
            if len(vals) != 1:
                raise RuntimeError(f"setAttr: {args[0]} takes one value")
            _display_set(ob, attr, bool(vals[0]) if isinstance(default, bool) else int(vals[0]))
            return None
    return _BASE["setAttr"](*args, **kwargs)


_TOGGLES = (("controlVertex", "cv", "dispCV"), ("editPoint", "ep", "dispEP"), ("hull", "hl", "dispHull"),
            ("origin", "o", "dispOrigin"), ("rotatePivot", "rp", "displayRotatePivot"),
            ("scalePivot", "sp", "displayScalePivot"), ("selectHandle", "sh", "displayHandle"),
            ("latticePoint", "lp", "dispPoints"), ("latticeShape", "ls", "dispLattice"))


def _toggle_targets(ob, attr):
    """The (object, default) pairs whose ``attr`` a toggle on ``ob`` flips (the shapes of the given transforms)."""
    if attr in _TRANSFORM:
        return [(ob, _TRANSFORM[attr])]
    table = _table(ob, True)
    return [(ob, table[attr])] if attr in table else []


def toggle(*args, **kwargs):
    """``toggle``; also ``-controlVertex / -editPoint / -hull / -origin`` (NURBS), ``-rotatePivot / -scalePivot /
    -selectHandle`` (transforms) and ``-latticePoint / -latticeShape``: the display attribute flips (``-state`` sets
    it, ``-q`` gives the first object's)."""
    mine = [(attr, kwargs[k]) for long, short, attr in _TOGGLES for k in (long, short) if k in kwargs and kwargs[k]]
    if not mine:
        return _BASE["toggle"](*args, **kwargs)
    f = _Flags("toggle", kwargs)
    query = f.get("query", "q", False)
    state = f.get("state", "st")
    for long, short, _attr in _TOGGLES:
        f.get(long, short, False)
    f.done()
    obs = _shim._objects(args) if list(_flatten(args)) else _shim._selection()
    attr = mine[0][0]
    pairs = [p for ob in obs for p in _toggle_targets(ob, attr)]
    if query:
        return _display_get(pairs[0][0], attr, pairs[0][1]) if pairs else False
    for ob, default in pairs:
        on = (not _display_get(ob, attr, default)) if state is None else bool(state)
        _display_set(ob, attr, on)
    return None


def _toggle_runtime(cmd, flag):
    def run(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        toggle(**{flag: True})
        return None
    run.__name__ = cmd
    run.__doc__ = f"Display menu toggle {cmd} (toggle -{flag}) on the selection."
    return run


ToggleCVs = _toggle_runtime("ToggleCVs", "controlVertex")
ToggleEditPoints = _toggle_runtime("ToggleEditPoints", "editPoint")
ToggleHulls = _toggle_runtime("ToggleHulls", "hull")
ToggleSurfaceOrigin = _toggle_runtime("ToggleSurfaceOrigin", "origin")
ToggleRotationPivots = _toggle_runtime("ToggleRotationPivots", "rotatePivot")
ToggleScalePivots = _toggle_runtime("ToggleScalePivots", "scalePivot")
ToggleSelectionHandles = _toggle_runtime("ToggleSelectionHandles", "selectHandle")
ToggleLatticePoints = _toggle_runtime("ToggleLatticePoints", "latticePoint")
ToggleLatticeShape = _toggle_runtime("ToggleLatticeShape", "latticeShape")

# Display > NURBS smoothness presets (performDisplaySmoothness*, menu defaults): the shape's display attributes
_SMOOTHNESS = {
    "Hull": {"simplifyMode": 1, "simplifyU": 2, "simplifyV": 2, "divisionsU": 2, "divisionsV": 2, "curvePrecision": 15,
             "curvePrecisionShaded": 4},
    "Rough": {"simplifyMode": 0, "simplifyU": 1, "simplifyV": 1, "divisionsU": 0, "divisionsV": 0, "curvePrecision": 3,
              "curvePrecisionShaded": 1},
    "Medium": {"simplifyMode": 0, "simplifyU": 1, "simplifyV": 1, "divisionsU": 1, "divisionsV": 1, "curvePrecision": 7,
               "curvePrecisionShaded": 2},
    "Fine": {"simplifyMode": 0, "simplifyU": 2, "simplifyV": 2, "divisionsU": 2, "divisionsV": 2, "curvePrecision": 15,
             "curvePrecisionShaded": 4},
}


def _smoothness_runtime(level):
    cmd = "NURBSSmoothness" + level

    def run(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        for ob in _shim._selection():
            if ob.type in ('SURFACE', 'CURVE'):
                for attr, v in _SMOOTHNESS[level].items():
                    _display_set(ob, attr, v)
                # the drawn smoothness: Blender's preview resolution follows Maya's shaded precision
                ob.data.resolution_u = max(1, 3 * _SMOOTHNESS[level]["curvePrecisionShaded"])
                if ob.type == 'SURFACE':
                    ob.data.resolution_v = ob.data.resolution_u
        return None
    run.__name__ = cmd
    run.__doc__ = f"Display > NURBS > {level} on the selected NURBS objects."
    return run


NURBSSmoothnessHull = _smoothness_runtime("Hull")
NURBSSmoothnessRough = _smoothness_runtime("Rough")
NURBSSmoothnessMedium = _smoothness_runtime("Medium")
NURBSSmoothnessFine = _smoothness_runtime("Fine")


def CustomPolygonDisplay(*args, **kwargs):
    """Display > Polygons > Custom Polygon Display with the option-box defaults (polysDisplaySetup 0): face normals
    shown as facet normals off, border width 3, invisible faces shown, on the selected meshes."""
    _runtime("CustomPolygonDisplay", args, kwargs)
    obs = [o for o in _shim._selection() if o.type == 'MESH']
    if obs:
        _shim.polyOptions(*[o.name for o in obs], facet=True, sizeBorder=3.0, displayInvisibleFaces=True)
    return None


# --- Display > Per Camera Visibility ------------------------------------------------------------------------------------

def _pcv():
    raw = bpy.context.scene.get(PCV_PROP)
    return raw.to_dict() if raw is not None and hasattr(raw, "to_dict") else dict(raw or {})


def _mel_args(args):
    """``perCameraVisibility -c cam1 -q -ex`` from MEL: (objects, flags)."""
    flags, objs, items = {}, [], list(args)
    takes = {"c": "camera", "camera": "camera"}
    names = {"q": "query", "ex": "exclusive", "hi": "hide", "rm": "remove", "rc": "removeCamera", "ra": "removeAll",
             "query": "query", "exclusive": "exclusive", "hide": "hide", "remove": "remove",
             "removeCamera": "removeCamera", "removeAll": "removeAll"}
    i = 0
    while i < len(items):
        tok = str(items[i]).strip().rstrip(";")
        if tok.startswith("-"):
            key = tok[1:]
            if key in takes and i + 1 < len(items):
                flags[takes[key]] = str(items[i + 1])
                i += 2
                continue
            if key not in names:
                raise TypeError(f"perCameraVisibility: Invalid flag '{key}'")
            flags[names[key]] = True
        elif tok:
            objs.append(tok)
        i += 1
    return objs, flags


def perCameraVisibility(*args, **kwargs):
    """Display > Per Camera Visibility: ``-camera cam -exclusive`` / ``-hide`` objects (``-remove`` takes them off),
    ``-removeCamera`` clears a camera, ``-removeAll`` every camera; MEL's ``-c cam -q -ex`` / ``-hi`` lists them."""
    raw = [str(a) for a in _flatten(args)]
    if any(a.startswith("-") for a in raw):
        objs, kwargs = _mel_args(raw)
    else:
        objs = raw
    f = _Flags("perCameraVisibility", kwargs)
    query = f.get("query", "q", False)
    cam = f.get("camera", "c")
    exclusive = f.get("exclusive", "ex", False)
    hide = f.get("hide", "hi", False)
    remove = f.get("remove", "rm", False)
    remove_camera = f.get("removeCamera", "rc", False)
    remove_all = f.get("removeAll", "ra", False)
    f.done()
    data = _pcv()
    if remove_all:
        bpy.context.scene[PCV_PROP] = {}
        return None
    if not cam or cam is True:
        raise RuntimeError("perCameraVisibility: No camera specified.")
    cam = _shim._object(str(cam)).name
    key = "ex" if exclusive else "hi"
    entry = data.get(cam, {})
    if query:
        return list(entry.get(key, [])) or None
    if remove_camera:
        data.pop(cam, None)
        bpy.context.scene[PCV_PROP] = data
        return None
    if not (exclusive or hide):
        raise RuntimeError("perCameraVisibility: use -exclusive or -hide")
    names = [o.name for o in (_shim._objects(objs) if objs else _shim._selection()) if o.name != cam]
    cur = list(entry.get(key, []))
    if remove:
        cur = [n for n in cur if n not in names]
    else:
        cur += [n for n in names if n not in cur]
    entry = dict(entry)
    entry[key] = cur
    data[cam] = entry
    bpy.context.scene[PCV_PROP] = data
    return None


# --- Edit > Delete (All) by Type, Select > All by Type ------------------------------------------------------------------

def DeleteAllExpressions(*args, **kwargs):
    """Edit > Delete All by Type > Non-particle Expressions (delete -all -expressions): the channels keep their
    current values."""
    from . import cmds_anim_ops
    _runtime("DeleteAllExpressions", args, kwargs)
    for name in list(cmds_anim_ops._registry()):
        cmds_anim_ops._remove_expression(name)
    return None


def DeleteExpressions(*args, **kwargs):
    """Edit > Delete by Type > Non-particle Expressions: the expressions driving the selected objects."""
    from . import cmds_anim_ops
    _runtime("DeleteExpressions", args, kwargs)
    sel = {o.name for o in _shim._selection()}
    reg = cmds_anim_ops._registry()
    for name in list(reg):
        if any(obname in sel for obname, _key in reg[name].get("drivers", ())):
            cmds_anim_ops._remove_expression(name)
    return None


def _delete_type(*types):
    names = [n for t in types for n in (_shim.ls(type=t) or [])]
    if names:
        _shim.delete(names)


def DeleteAllControllers(*args, **kwargs):
    """Edit > Delete All by Type > Controllers: every controller tag goes (the objects and joints stay)."""
    from .cmds_rig_ops4 import _all_tagged
    from ..operators.joint_pick_walk import CONTROLLER, CONTROLLER_PARENT
    _runtime("DeleteAllControllers", args, kwargs)
    for node in _all_tagged():
        for key in (CONTROLLER, CONTROLLER_PARENT):
            if key in node.keys():
                del node[key]
    return None


def DeleteAllRigidConstraints(*args, **kwargs):
    """Edit > Delete All by Type > Rigid Constraints."""
    _runtime("DeleteAllRigidConstraints", args, kwargs)
    _delete_type("rigidConstraint")
    return None


def SelectAllRigidConstraints(*args, **kwargs):
    """Select > All by Type > Rigid Constraints."""
    _runtime("SelectAllRigidConstraints", args, kwargs)
    names = _shim.ls(type="rigidConstraint") or []
    if names:
        _shim.select(names, replace=True)
    else:
        _shim.select(clear=True)
    return None


def _sculpts():
    """[(object, modifier, sculptor, stretch origin)] of the sculpt deformers (operators/deformers_205a.py)."""
    from .cmds_deform_ops2 import nodes
    from ..operators import wire_deformer
    out = []
    for mtype, pairs in nodes().values():
        if mtype != "sculpt":
            continue
        for ob, md in pairs:
            if md is not None:
                out.append((ob, md, wire_deformer.get(md, "Sculptor"), wire_deformer.get(md, "Stretch Origin")))
    return out


def DeleteAllSculptObjects(*args, **kwargs):
    """Edit > Delete All by Type > Sculpt Objects: the sculpt deformers with their sculptors and stretch origins (the
    meshes go back to their undeformed shape)."""
    _runtime("DeleteAllSculptObjects", args, kwargs)
    doomed = set()
    for ob, md, sculptor, origin in _sculpts():
        ob.modifiers.remove(md)
        doomed |= {e for e in (sculptor, origin) if e is not None}
    for e in doomed:
        bpy.data.objects.remove(e)
    _shim._view_layer()
    return None


def SelectAllSculptObjects(*args, **kwargs):
    """Select > All by Type > Sculpt Objects: the sculptors."""
    _runtime("SelectAllSculptObjects", args, kwargs)
    names = []
    for _ob, _md, sculptor, _origin in _sculpts():
        if sculptor is not None and sculptor.name not in names:
            names.append(sculptor.name)
    if names:
        _shim.select(names, replace=True)
    else:
        _shim.select(clear=True)
    return None


def ls(*args, **kwargs):
    """``ls``; also ``-type partition / expression / controller`` (the kit keeps these as scene / object data)."""
    typ = kwargs.get("type", kwargs.get("typ"))
    if isinstance(typ, str) and typ in ("partition", "expression", "controller") and not list(_flatten(args)) \
            and set(kwargs) <= {"type", "typ"}:
        if typ == "partition":
            from .cmds_dag_ops2 import _partitions
            return sorted(_partitions())
        if typ == "expression":
            from .cmds_anim_ops import _registry
            return list(_registry())
        return _shim.controller(q=True, allControllers=True) or []
    return _BASE["ls"](*args, **kwargs)


# --- Create / Key / Skeleton / Constrain / Deform ----------------------------------------------------------------------

def CreatePartition(*args, **kwargs):
    """Create > Sets > Partition (defaults): an empty partition."""
    _runtime("CreatePartition", args, kwargs)
    return _shim.partition(name="partition1")


def SelectTimeWarp(*args, **kwargs):
    """Key > Scene Time Warp > Select Scene Time Warp."""
    from . import cmds_r9def_b_ops
    _runtime("SelectTimeWarp", args, kwargs)
    name = cmds_r9def_b_ops._warp()
    if name:
        _nodes.select_nodes([name])
    return None


def EnableTimeWarp(*args, **kwargs):
    """Key > Scene Time Warp > Enable Scene Time Warp: time1.enableTimewarp flips."""
    _runtime("EnableTimeWarp", args, kwargs)
    scene = bpy.context.scene
    scene[WARP_OFF_PROP] = not scene.get(WARP_OFF_PROP, False)
    return None


def ikSystem(*args, **kwargs):
    """``ikSystem -q -snap`` / ``-e -snap 0|1``: Skeleton > Enable IK Handle Snap (the kit's window-manager option)."""
    f = _Flags("ikSystem", kwargs)
    query = f.get("query", "q", False)
    f.get("edit", "e", False)
    snap = f.get("snap", "sn")
    f.done()
    wm = bpy.context.window_manager
    if query:
        return bool(wm.allset_ik_handle_snap)
    if snap is not None:
        wm.allset_ik_handle_snap = bool(snap)
    return None


def ToggleIKHandleSnap(*args, **kwargs):
    """Skeleton > Enable IK Handle Snap (ikSystem -e -sn (!`ikSystem -q -sn`))."""
    _runtime("ToggleIKHandleSnap", args, kwargs)
    wm = bpy.context.window_manager
    wm.allset_ik_handle_snap = not wm.allset_ik_handle_snap
    return None


def ModifyConstraintAxis(*args, **kwargs):
    """Constrain > Modify Constrained Axis (defaults: X, Y and Z, no offset) on the selected objects' constraints."""
    from ..operators import constrain_modify
    _runtime("ModifyConstraintAxis", args, kwargs)
    for ob in _shim._selection():
        constrain_modify.modify_axes(bpy.context, ob, [True, True, True], False)
    _shim._view_layer()
    return None


def DisplayIntermediateObjects(*args, **kwargs):
    """Deform > Display Intermediate Objects on the selection (operators/intermediate_objects.py)."""
    from ..operators import intermediate_objects
    _runtime("DisplayIntermediateObjects", args, kwargs)
    intermediate_objects.display_intermediate(bpy.context)
    _shim._view_layer()
    return None


def _selected_wires():
    from ..operators import deform_edit, wire_deformer
    curves = [o for o in _shim._selection() if o.type == 'CURVE']
    out = []
    for _ob, md in deform_edit._wires(curves, ""):
        curve, base = wire_deformer.get(md, "Wire"), wire_deformer.get(md, "Base Wire")
        if curve is not None and base is not None and (curve, base) not in out:
            out.append((curve, base))
    return out


def ShowBaseWire(*args, **kwargs):
    """Deform > Wire > Show Base Wire: the selected wire curves' base wires show and join the selection."""
    from ..operators import deform_edit
    _runtime("ShowBaseWire", args, kwargs)
    deform_edit.wire_show_base(bpy.context)
    return None


def ParentBaseWire(*args, **kwargs):
    """Deform > Wire > Parent Base Wire (defaults: group wire and base wire): each selected wire curve and its base
    wire go under a new group ``<curve>Wires``, selected."""
    _runtime("ParentBaseWire", args, kwargs)
    groups = [_shim.group(curve.name, base.name, name=curve.name + "Wires") for curve, base in _selected_wires()]
    if groups:
        _shim.select(groups, replace=True)
    return None


# --- Lighting/Shading > Assign Favorite Material, selectPref ------------------------------------------------------------

def createAndAssignShader(shader_type, *rest):
    """MEL ``createAndAssignShader blinn ""`` = Lighting/Shading > Assign Favorite Material: a new material of that
    type and its shading group ``<material>SG``, assigned to the selection."""
    typ = str(shader_type).strip().strip('"')
    sel = [o.name for o in _shim._selection()]
    mat = _shim.shadingNode(typ, asShader=True)
    sg = _shim.sets(renderable=True, noSurfaceShader=True, empty=True, name=mat + "SG")
    _shim.connectAttr(mat + ".outColor", sg + ".surfaceShader")
    if sel:
        _shim.sets(sel, e=True, forceElement=sg)
        _shim.select(sel, replace=True)
    return mat


def selectPref(*args, **kwargs):
    """``selectPref -trackSelectionOrder``: the kit always keeps the order things were selected in (-q gives True)."""
    f = _Flags("selectPref", kwargs)
    query = f.get("query", "q", False)
    track = f.get("trackSelectionOrder", "tso")
    f.done()
    if query:
        return True if track is not None else None
    return None
