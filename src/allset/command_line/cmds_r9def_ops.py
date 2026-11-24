# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 9 (batch-11 follow-ups: deformer edits).

- ``wire wire1 -q -wire`` lists the node's wire curve shapes; ``wire wire1 -e -wire curve2`` adds a wire curve to
  the node (Deform > Wire > Add; the kit keeps one extra wire influence per curve, named ``wire1curve2``).
- AddWire / RemoveWire / ResetWire = Deform > Wire > Add / Remove / Reset on the selection (Maya: the curves to add,
  then the wire-deformed object last; the curves to remove / reset). The selection stays as it was, like Maya.
- ``select crv.u[0.5]`` selects a curve parameter point (the curve object selected; the point kept for
  WireDropoffLocator = Deform > Wire > Wire Dropoff Locator, which puts a dropoff locator there on every wire the
  curve drives). The locator is Maya's ``curveShape1->locatorShape1`` (dropoffLocator) in the curve's underworld:
  ``ls -type dropoffLocator`` lists it by that name, ``listRelatives curve -c`` leaves it out.
- AddWrapInfluence / RemoveWrapInfluence = Deform > Wrap > Add / Remove Influence (the wrapped surfaces, then the
  influence mesh last; operators/wrap_influence.py): the influence leaves the selection, its base copy
  ``<influence>Base`` goes with Remove like Maya's.
- ``performMaxInfluences 0`` = Skin > Edit Influences > Set Max Influences with the option box's defaults (5) on the
  selected skinned meshes (skin_basics.set_max_influences); ``1`` would open the option box: run with the saved
  options the same way.
- ``skinCluster sk -e -moveJointsMode 1`` / ``0`` = Skin > Move Skinned Joints on / off (skin_bind.
  move_skinned_joints: the joints move without deforming the mesh, their new place is the bind when it goes off).
- Morph = Deform > Morph (default options) on the selection: the first selected meshes morph to the last selected
  mesh (deformers_205b.create_morph); the objects and the node end selected, like Maya.
- CreatePoseInterpolator = Deform > Pose Space Deformation > Create Pose Interpolator (default options) on the
  selected joint (pose_space_227.create): ``<joint>_poseInterpolator`` with its poseInterpolator shape
  ``<joint>_poseInterpolatorShape``; the joint stays selected.
- CurveWarp = Deform > Curve Warp (default options) on the selection: the meshes, then the curve last (the kit's
  curveWarpN, operators/deformers.py); the meshes stay selected, like Maya.
- A base wire's shape is named Maya's way: the curve's shape name with the parts it shares with the curve's
  transform name (leading and trailing) replaced by the base wire's name (curve1 / curveShape1 ->
  curve1BaseWireShape, c1 / curveShape1 -> c1BaseWireurveShape); a shape that shares no leading part keeps its
  name (wire_crv / curveShape1 -> curveShape1).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

__all__ = ["wire", "AddWire", "RemoveWire", "ResetWire", "WireDropoffLocator", "select", "ls", "listRelatives",
           "AddWrapInfluence", "RemoveWrapInfluence", "performMaxInfluences",
           "skinCluster", "Morph", "CreatePoseInterpolator", "CurveWarp"]
MEL_PROCS = ("performMaxInfluences",)      # MEL procedures (maya.mel.eval "performMaxInfluences 0")

_BASE = {}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in ("wire", "select", "ls", "listRelatives", "skinCluster"):
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _keep_selection():
    return _shim.ls(selection=True) or []


def _restore(sel):
    if sel:
        _shim.select(sel, replace=True)
    else:
        _shim.select(clear=True)


# --- wire ------------------------------------------------------------------------------------------------------------

def base_shape_name(curve_name, shape_name):
    """Maya's base wire shape name for a curve ``curve_name`` with shape ``shape_name`` (module docstring)."""
    base = curve_name + "BaseWire"
    pre = 0
    while pre < min(len(curve_name), len(shape_name)) and curve_name[pre] == shape_name[pre]:
        pre += 1
    if not pre:
        return shape_name
    suf = 0
    while suf < min(len(curve_name), len(shape_name)) - pre and curve_name[-1 - suf] == shape_name[-1 - suf]:
        suf += 1
    return base + shape_name[pre:len(shape_name) - suf]


def _name_base(md):
    from ..operators import wire_deformer
    curve, base = wire_deformer.get(md, "Wire"), wire_deformer.get(md, "Base Wire")
    if curve is not None and base is not None:
        base["allset_shape_name"] = base_shape_name(curve.name, _shim.shape_of(curve) or curve.data.name)


def _node_wires(node):
    """[(object, modifier)] of the kit wire node ``node``: its own modifier and the influences Wire > Add gave it
    (``<node><curve>``), in the order they were added."""
    from ..operators import wire_deformer
    out = []
    for ob in bpy.data.objects:
        for md in getattr(ob, "modifiers", ()):
            if not wire_deformer.is_wire(md):
                continue
            curve = wire_deformer.get(md, "Wire")
            if md.name == node or (curve is not None and md.name == node + curve.name):
                out.append((ob, md))
    return out


def _add_curves(node, curves):
    """Deform > Wire > Add: every object wire ``node`` deforms gets one more influence per curve."""
    from ..operators import wire_deformer
    own = [(o, m) for o, m in _node_wires(node) if m.name == node]
    if not own:
        raise RuntimeError(f"wire: {node} is not a wire node")
    made = 0
    for ob, md in own:
        for curve in curves:
            name = f"{md.name}{curve.name}"
            if ob.modifiers.get(name) is not None or wire_deformer.get(md, "Wire") == curve:
                continue
            extra = wire_deformer.add_wire(bpy.context, ob, curve, name, md.name if md.name in ob.vertex_groups else "",
                                           wire_deformer.get(md, "Dropoff Distance") or 1.0,
                                           wire_deformer.get(md, "Envelope") or 1.0,
                                           wire_deformer.get(md, "Rotation") or 1.0)
            extra.show_expanded = False
            _name_base(extra)
            base = wire_deformer.get(extra, "Base Wire")
            if base is not None:
                _shim.new_rotation_mode(base)
                base.hide_viewport = True
            made += 1
    return made


def wire(*args, **kwargs):
    """``wire wire1 -q -wire`` (the wire curve shapes), ``wire wire1 -e -wire curve2`` (Wire > Add of that curve);
    everything else goes on to the wire registered before, whose base wire shape then gets Maya's name."""
    query = kwargs.get("query", kwargs.get("q"))
    edit = kwargs.get("edit", kwargs.get("e"))
    if not (query or edit):
        result = _BASE["wire"](*args, **kwargs)
        for _o, md in _node_wires(result[0]) if result else ():
            _name_base(md)
        return result
    f = _Flags("wire", kwargs)
    f.get("query", "q")
    f.get("edit", "e")
    wires = f.get("wire", "w")
    f.done()
    names = [str(n) for n in _flatten(args)]
    if len(names) != 1:
        raise RuntimeError("wire: name the wire node")
    node = names[0]
    pairs = _node_wires(node)
    if not pairs:
        raise RuntimeError(f"wire: No wire deformer named {node}")
    from ..operators import wire_deformer
    if query:
        if not wires:
            return None
        out = []
        for _o, md in pairs:
            curve = wire_deformer.get(md, "Wire")
            shape = _shim.shape_of(curve) if curve is not None else None
            if shape and shape not in out:
                out.append(shape)
        return out
    if wires:
        sel = _keep_selection()
        _add_curves(node, [_shim._object(c) for c in _flatten([wires])])
        _restore(sel)
        _shim._view_layer()
    return None


def _selected_wire_curves(cmd):
    from ..operators import wire_deformer
    curves = [o for o in _shim._selection() if o.type == 'CURVE' and wire_deformer.wires_of_curve(o)]
    if not curves:
        raise RuntimeError(f"{cmd}: select wire curves")
    return curves


def AddWire(*args, **kwargs):
    """Deform > Wire > Add: the selected curves join the wire of the object selected last (or of the wire curve
    selected last)."""
    from ..operators import wire_deformer
    _runtime("AddWire", args, kwargs)
    sel_obs = _shim._selection()
    if len(sel_obs) < 2:
        raise RuntimeError("AddWire: Found no curves to add.")
    last = sel_obs[-1]
    if last.type == 'CURVE' and wire_deformer.wires_of_curve(last):
        nodes = [md.name for _o, md in wire_deformer.wires_of_curve(last)]
    else:
        nodes = [md.name for md in getattr(last, "modifiers", ()) if wire_deformer.is_wire(md)
                 and _node_wires(md.name) and any(m.name == md.name for _o, m in _node_wires(md.name))]
    curves = [o for o in sel_obs[:-1] if o.type == 'CURVE']
    if not nodes or not curves:
        raise RuntimeError("AddWire: Found no curves to add.")
    sel = _keep_selection()
    _add_curves(nodes[0], curves)
    _restore(sel)
    _shim._view_layer()
    return None


def RemoveWire(*args, **kwargs):
    """Deform > Wire > Remove: the selected curves stop deforming (their influences and base wires go)."""
    from ..operators import wire_deformer
    _runtime("RemoveWire", args, kwargs)
    sel = _keep_selection()
    for curve in _selected_wire_curves("RemoveWire"):
        for _o, md in wire_deformer.wires_of_curve(curve):
            wire_deformer.remove(md)
    _restore(sel)
    _shim._view_layer()
    return None


def ResetWire(*args, **kwargs):
    """Deform > Wire > Reset: the selected wire curves back to their base wires (no deformation left)."""
    from ..operators import wire_deformer
    _runtime("ResetWire", args, kwargs)
    sel = _keep_selection()
    for curve in _selected_wire_curves("ResetWire"):
        for _o, md in wire_deformer.wires_of_curve(curve)[:1]:
            wire_deformer.reset(md)
    _restore(sel)
    _shim._view_layer()
    return None


# --- curve parameter points / Wire Dropoff Locator ------------------------------------------------------------------

_PARAM_SEL = []          # [(curve object name, Maya parameter)] of the last ``select crv.u[p]``


def _curve_params(items):
    """[(curve object, parameter)] when every item is ``crv.u[p]`` on a NURBS / Bezier curve, else None."""
    import re
    out = []
    for it in items:
        m = re.fullmatch(r"(.+)\.u\[([-+0-9.eE]+)\]", str(it))
        ob = bpy.data.objects.get(m.group(1).rsplit("|", 1)[-1]) if m else None
        if ob is None or ob.type != 'CURVE':
            return None
        out.append((ob, float(m.group(2))))
    return out or None


def select(*args, **kwargs):
    """``select crv.u[0.5]`` (curve parameter points): the curves selected, the points kept for Wire Dropoff
    Locator. Everything else goes on to the select registered before."""
    items = list(_flatten(args))
    params = _curve_params(items) if items and set(kwargs) <= {"replace", "r"} else None
    _PARAM_SEL.clear()
    if params is None:
        return _BASE["select"](*args, **kwargs)
    _BASE["select"]([ob.name for ob, _u in params], replace=True)
    _PARAM_SEL.extend((ob.name, u) for ob, u in params)
    return None


def _fraction(curve, u):
    from ..operators import curves_maya, curves_math
    mc = curves_maya.read_spline(curve.data.splines[0], curve.matrix_world)
    full = curves_math.full(mc.knots)
    lo, hi = full[mc.degree], full[len(mc.cvs)]
    return min(1.0, max(0.0, (u - lo) / (hi - lo))) if hi > lo else 0.0


def WireDropoffLocator(*args, **kwargs):
    """Deform > Wire > Wire Dropoff Locator (default options: envelope 1, percent 1) at the selected curve
    parameter points; selects the new locators."""
    from ..operators import wire_deformer
    _runtime("WireDropoffLocator", args, kwargs)
    points = [(bpy.data.objects.get(n), u) for n, u in _PARAM_SEL]
    points = [(c, u) for c, u in points if c is not None and wire_deformer.wires_of_curve(c)]
    if not points:
        raise RuntimeError("WireDropoffLocator: Select a param point on a wire curve")
    made = []
    for curve, u in points:
        for _o, md in wire_deformer.wires_of_curve(curve):
            made.append(wire_deformer.add_locator(bpy.context, md, _fraction(curve, u)))
    for loc in made:
        _shim.new_rotation_mode(loc)
    _shim._select_only(made)
    _shim._view_layer()
    return [wire_deformer.underworld_name(m) for m in made]


def _dropoff_locators():
    from ..operators import wire_deformer
    return [o for o in bpy.data.objects if o.get(wire_deformer.LOC_PROP)]


def ls(*args, **kwargs):
    """``ls -type dropoffLocator``: the wires' dropoff locators by Maya's underworld name; the rest goes on."""
    typ = kwargs.get("type", kwargs.get("typ"))
    if typ != "dropoffLocator" or args or set(kwargs) - {"type", "typ"}:
        return _BASE["ls"](*args, **kwargs)
    from ..operators import wire_deformer
    return [wire_deformer.underworld_name(o) for o in _dropoff_locators()]


def listRelatives(*args, **kwargs):
    """A curve's children leave out its dropoff locators (Maya: they live in the curve shape's underworld)."""
    out = _BASE["listRelatives"](*args, **kwargs)
    if out and isinstance(out, list):
        hidden = {o.name for o in _dropoff_locators()}
        if hidden:
            out = [n for n in out if not (isinstance(n, str) and n.rsplit("|", 1)[-1] in hidden)] or None
    return out


# --- wrap influences ------------------------------------------------------------------------------------------------

def _wrap_influence(cmd, add):
    from ..operators import wrap_influence
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    sel = _shim._selection()
    if len(sel) < 2:
        raise RuntimeError(f"{cmd}: {wrap_influence.MSG_WRAP_SELECT}")
    infl = sel[-1]
    vl = bpy.context.view_layer
    for o in vl.objects:
        o.select_set(o in sel)
    vl.objects.active = infl
    wrap_influence.wrap_influence(bpy.context, add)
    if not add:
        base = bpy.data.objects.get(f"{infl.name}Base")
        users = [m for o in bpy.data.objects for m in getattr(o, "modifiers", ()) if _uses_object(m, base)]
        if base is not None and not users:
            data = base.data
            bpy.data.objects.remove(base, do_unlink=True)
            if data is not None and data.users == 0:
                bpy.data.meshes.remove(data)
    _shim._select_only([o for o in sel[:-1] if o.name in bpy.data.objects])
    _shim._view_layer()
    return None


def _uses_object(md, ob):
    if ob is None:
        return False
    from ..operators import maya_deform_nodes
    if md.type == 'NODES' and maya_deform_nodes.kind_of(md) == "wrap":
        return maya_deform_nodes.get(md, "Base") == ob
    for p in md.bl_rna.properties:
        if p.type == 'POINTER' and getattr(p.fixed_type, "identifier", "") == 'Object' \
                and getattr(md, p.identifier, None) == ob:
            return True
    return False


def AddWrapInfluence(*args, **kwargs):
    """Deform > Wrap > Add Influence: the last selected mesh joins the wraps of the other selected surfaces."""
    _runtime("AddWrapInfluence", args, kwargs)
    return _wrap_influence("AddWrapInfluence", True)


def RemoveWrapInfluence(*args, **kwargs):
    """Deform > Wrap > Remove Influence: the last selected mesh stops driving the other selected surfaces' wraps."""
    _runtime("RemoveWrapInfluence", args, kwargs)
    return _wrap_influence("RemoveWrapInfluence", False)


# --- Set Max Influences ---------------------------------------------------------------------------------------------

def performMaxInfluences(option=0, *args, **kwargs):
    """``performMaxInfluences 0``: Skin > Edit Influences > Set Max Influences (default options) on the selection."""
    from ..operators import skin, skin_basics
    _Flags("performMaxInfluences", kwargs).done()
    if list(_flatten(args)) or str(option).strip() not in ("0", "1", "2"):
        raise TypeError("performMaxInfluences takes one argument: 0 (run), 1 (option box) or 2 (command)")
    meshes = [o for o in _shim._selection() if o.type == 'MESH' and skin.armature_modifier(o) is not None]
    if not meshes:
        raise RuntimeError("performMaxInfluences: select skinned meshes")
    for m in meshes:
        skin_basics.set_max_influences(m, skin_basics.MAX_INFLUENCES)
    _shim._view_layer()
    return None


# --- skinCluster -moveJointsMode ------------------------------------------------------------------------------------

_MJM_PROP = "allset_move_joints_from"     # skeleton: each joint's pose translation when moveJointsMode went on


def _bake_moves(arm):
    """moveJointsMode off: the joints' moves since it went on become their rest (the bind), so the mesh stays."""
    from mathutils import Matrix, Vector
    start = arm.get(_MJM_PROP)
    if start is None:
        return
    start = {k: Vector(v) for k, v in start.to_dict().items()}
    del arm[_MJM_PROP]
    kept = {pb.name: pb.matrix_basis.copy() for pb in arm.pose.bones}
    moved = False
    for pb in arm.pose.bones:
        delta = pb.location - start.get(pb.name, pb.location)
        moved = moved or delta.length > 1e-9
        pb.matrix_basis = Matrix.Translation(delta)
    if moved:
        vl = bpy.context.view_layer
        active, was = vl.objects.active, [o for o in vl.objects if o.select_get()]
        for o in was:
            o.select_set(False)
        arm.select_set(True)
        vl.objects.active = arm
        with bpy.context.temp_override(active_object=arm, object=arm, selected_objects=[arm]):
            bpy.ops.object.mode_set(mode='POSE')
            bpy.ops.pose.armature_apply(selected=False)
            bpy.ops.object.mode_set(mode='OBJECT')
        vl.objects.active = active
    for pb in arm.pose.bones:
        m = kept[pb.name]
        loc, rot, scale = m.decompose()
        pb.matrix_basis = Matrix.LocRotScale(start.get(pb.name, loc), rot, scale)

def skinCluster(*args, **kwargs):
    """``skinCluster sk -e -moveJointsMode 1|0``: Move Skinned Joints on / off; everything else goes on to the
    skinCluster registered before."""
    if not any(k in kwargs for k in ("moveJointsMode", "mjm")):
        return _BASE["skinCluster"](*args, **kwargs)
    from ..operators import skin_bind
    from .cmds_deform_ops import _modifier
    f = _Flags("skinCluster", kwargs)
    edit = f.get("edit", "e", False)
    on = bool(f.get("moveJointsMode", "mjm"))
    f.done()
    names = [str(n) for n in _flatten(args)]
    if not edit or len(names) != 1:
        raise RuntimeError("skinCluster: -moveJointsMode needs -edit and the skinCluster node")
    _ob, md = _modifier(names[0], {'ARMATURE'})
    if md is None or md.object is None:
        raise RuntimeError(f"skinCluster: No skinCluster named {names[0]}")
    arm = md.object
    sel = _keep_selection()
    if on:
        arm[_MJM_PROP] = {pb.name: [v for v in pb.location] for pb in arm.pose.bones}
    skin_bind.move_skinned_joints(bpy.context, arm, on)
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    if not on:
        _bake_moves(arm)
    _restore(sel)
    _shim._view_layer()
    return None


# --- Morph ----------------------------------------------------------------------------------------------------------

def Morph(*args, **kwargs):
    """Deform > Morph (default options) on the selection: the first selected meshes morph to the last selected one
    (deformers_205b.create_morph); the objects and the new node end selected."""
    from ..operators import deformers_205b
    from . import cmds_nodes
    _runtime("Morph", args, kwargs)
    sel = [o for o in _shim._selection() if o.type == 'MESH']
    if len(sel) < 2:
        raise RuntimeError("Morph: select the meshes to deform, then the target mesh")
    vl = bpy.context.view_layer
    vl.objects.active = sel[-1]
    made = deformers_205b.create_morph(bpy.context)
    cmds_nodes.select_nodes([o.name for o in sel] + [made[0].name])
    _shim._view_layer()
    return None


# --- Create Pose Interpolator ---------------------------------------------------------------------------------------

def CreatePoseInterpolator(*args, **kwargs):
    """Deform > Pose Space Deformation > Create Pose Interpolator on the selected joint; returns None."""
    from ..operators import pose_space_227
    _runtime("CreatePoseInterpolator", args, kwargs)
    arm, pb = pose_space_227.selected_joint(bpy.context)
    if pb is None:
        raise RuntimeError("CreatePoseInterpolator: Select a joint to create a pose interpolator.")
    sel = _keep_selection()
    interp = pose_space_227.create(bpy.context, arm, pb)
    interp["allset_shape_type"] = "poseInterpolator"
    interp["allset_shape_name"] = f"{interp.name}Shape"
    _shim.new_rotation_mode(interp)
    _restore(sel)
    _shim._view_layer()
    return None


# --- Curve Warp -----------------------------------------------------------------------------------------------------

def CurveWarp(*args, **kwargs):
    """Deform > Curve Warp: the selected objects bend along the curve selected last."""
    from ..operators import deformers
    _runtime("CurveWarp", args, kwargs)
    sel = _shim._selection()
    if len(sel) < 2 or sel[-1].type != 'CURVE':
        raise RuntimeError("CurveWarp: Select the object(s) to deform, then the curve.")
    vl = bpy.context.view_layer
    vl.objects.active = sel[-1]
    deformers.create(bpy.context, 'CURVE_WARP')
    _shim._view_layer()
    return None
