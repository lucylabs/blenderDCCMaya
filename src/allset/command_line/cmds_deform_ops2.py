# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: more deformers (deltaMush, tension, softMod, proximityWrap, wire, sculpt) on the kit's
Deform menu builders, and every kit deformer node in ``getAttr`` / ``setAttr``, ``ls -type``, ``nodeType`` /
``objectType``. Registered into cmds_shim by ``_extend_shim``.

Kit mapping (Maya node -> Blender), operators/deformers*.py: deltaMushN / wrapN / shrinkWrapN = Geometry Nodes
(maya_deform_nodes), tensionN / sculptN = the kit's Geometry Nodes deformers (deformers_205a), softModN = Geometry
Nodes + softModNHandle (cluster_soft_mod, maya_deform_nodes), proximityWrapN = Surface Deform, wireN = the kit wire
(wire_deformer); the node name is the modifier name. A deformer node is listed by the Maya name the Attribute Editor
gives its modifier (``ae_nodes.modifier_node``); a blendShape node is the base's shape keys.

Node attributes: the kit's Channel Box rows (``deformers.attrs``: envelope, smoothingIterations, falloffRadius ...)
read / write the modifier; Maya attributes the kit has no form for (deltaMush inwardConstraint, softMod
falloffMode ...) are kept on the deformed object (``ATTR_PROP``) with Maya's defaults, so scripts read back what
they set. Maya selects the new node after deltaMush / tension (the kit's non-DAG selection, cmds_nodes).
"""

import re

import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

ATTR_PROP = "allset_deformer_attrs"     # object: {node: {Maya attribute: value}} the kit has no modifier form for
PW_PENDING = "allset_pw_pending"        # object: proximityWrap node names made without a driver yet

# Maya deformer node types (all geometryFilter; weightGeometryFilter = the ones with per-point weights)
DEFORMER_TYPES = ("cluster", "softMod", "deltaMush", "tension", "wrap", "proximityWrap", "shrinkWrap", "ffd",
                  "nonLinear", "wire", "sculpt", "jiggle", "blendShape", "skinCluster", "solidify",
                  "textureDeformer", "curveWarp", "morph")
_UNWEIGHTED = ("skinCluster",)
FILTERS = ("geometryFilter", "weightGeometryFilter")

# Maya defaults of attributes the kit keeps beside the modifier
DEFAULTS = {
    "deltaMush": {"envelope": 1.0, "smoothingIterations": 10, "smoothingStep": 0.5, "inwardConstraint": 0.0,
                  "outwardConstraint": 0.0, "pinBorderVertices": True, "displacement": 1.0, "distanceWeight": 0.0},
    "tension": {"envelope": 1.0, "smoothingIterations": 10, "smoothingStep": 1.0, "inwardConstraint": 0.0,
                "outwardConstraint": 0.0, "squashConstraint": 1.0, "stretchConstraint": 1.0,
                "pinBorderVertices": True, "shearStrength": 0.0, "bendStrength": 0.0, "relative": 0.0},
    "softMod": {"envelope": 1.0, "falloffRadius": 5.0, "falloffMode": 0, "falloffAroundSelection": False,
                "falloffMasking": True, "relative": False},
    "cluster": {"envelope": 1.0, "relative": False},
    "shrinkWrap": {"envelope": 1.0, "projection": 0, "closestIfNoIntersection": False, "reverse": False,
                   "bidirectional": False, "boundingBoxCenter": True, "axisReference": 0, "alongX": False,
                   "alongY": False, "alongZ": False, "offset": 0.0, "targetInflation": 0.0},
    "wrap": {"envelope": 1.0, "weightThreshold": 0.0, "maxDistance": 1.0, "autoWeightThreshold": True,
             "exclusiveBind": True, "falloffMode": 0},
    "proximityWrap": {"envelope": 1.0, "wrapMode": 1, "maxDrivers": 5, "falloffScale": 1.0},
    "jiggle": {"envelope": 1.0, "stiffness": 0.5, "damping": 0.5, "jiggleWeight": 1.0, "motionMultiplier": 1.0,
               "forceAlongNormal": 1.0, "forceOnTangent": 1.0, "ignoreTransform": False, "enable": 1},
    "wire": {"envelope": 1.0, "crossingEffect": 0.0, "tension": 1.0, "localInfluence": 0.0, "rotation": 1.0},
    "sculpt": {"envelope": 1.0, "mode": 2, "insideMode": 1, "maximumDisplacement": 0.1, "dropoffType": 1,
               "dropoffDistance": 1.0},
    "ffd": {"envelope": 1.0},
    "nonLinear": {"envelope": 1.0},
}


# --- the scene's deformer nodes --------------------------------------------------------------------------------------

def _ae():
    from ..ui import ae_nodes
    return ae_nodes


def nodes():
    """{Maya node name: (Maya type, [(object, modifier)])} of the kit deformers in the scene, in creation order as far
    as the modifier stacks tell; a blendShape node maps to [(base, None)]."""
    from ..operators import deformers
    from ..ui import cb_inputs
    out = {}
    for ob in bpy.context.scene.objects:
        for md in getattr(ob, "modifiers", ()):
            if deformers.is_base(md):
                continue
            try:
                name, mtype = _ae().modifier_node(ob, md)
            except ValueError:
                continue
            if mtype not in DEFORMER_TYPES:
                continue
            out.setdefault(name, (mtype, []))[1].append((ob, md))
        key = cb_inputs.blend_shape_key(ob)
        if key is not None:
            out.setdefault(key.name, ("blendShape", []))[1].append((ob, None))
        for pend in ob.get(PW_PENDING, ()) or ():
            out.setdefault(str(pend), ("proximityWrap", []))
    return out


def node_of(name):
    """(Maya type, [(object, modifier)]) of deformer node ``name``, else None."""
    return nodes().get(str(name).rsplit("|", 1)[-1])


def _is_type(mtype, want):
    if want == "geometryFilter":
        return True
    if want == "weightGeometryFilter":
        return mtype not in _UNWEIGHTED
    return mtype == want


# --- attributes ------------------------------------------------------------------------------------------------------

def _store(ob, node):
    d = ob.get(ATTR_PROP)
    d = d.to_dict() if d is not None and hasattr(d, "to_dict") else {}
    return d, d.setdefault(node, {})


def _kit_attr(md, attr):
    from ..operators import deformers
    if md is None:
        return None
    for a in deformers.attrs(md) or ():
        if a.key == attr:
            return a
    return None


def _from_kit(a, v):
    if a.kind == "LENGTH":
        return _shim._from_bu(float(v))
    if a.kind == "ROTATION":
        return _shim._from_rad(float(v))
    if a.kind == "INT":
        return int(v)
    if a.kind == "BOOL":
        return bool(v)
    return float(v)


def _to_kit(a, v):
    if a.kind == "LENGTH":
        return _shim._to_bu(float(v))
    if a.kind == "ROTATION":
        return _shim._to_rad(float(v))
    return v


def get_attr(node, attr):
    """The Maya value of ``node.attr``; KeyError when the node has no such attribute here."""
    hit = node_of(node)
    if hit is None:
        raise KeyError(node)
    mtype, pairs = hit
    for ob, md in pairs:
        a = _kit_attr(md, attr)
        if a is not None:
            return _from_kit(a, a.get(md))
    for ob, _md in pairs:
        stored = (ob.get(ATTR_PROP) or {}).get(node)
        if stored is not None and attr in stored:
            v = stored[attr]
            d = DEFAULTS.get(mtype, {}).get(attr)
            return type(d)(v) if d is not None else v
    if attr in DEFAULTS.get(mtype, {}):
        return DEFAULTS[mtype][attr]
    raise KeyError(attr)


def set_attr(node, attr, value):
    hit = node_of(node)
    if hit is None:
        raise KeyError(node)
    mtype, pairs = hit
    done = False
    for ob, md in pairs:
        a = _kit_attr(md, attr)
        if a is not None:
            a.set(md, _to_kit(a, value))
            done = True
    if not done:
        if attr not in DEFAULTS.get(mtype, {}) or not pairs:
            raise KeyError(attr)
        for ob, _md in pairs:
            d, own = _store(ob, node)
            own[attr] = value
            ob[ATTR_PROP] = d
    for ob, _md in pairs:
        ob.update_tag()
    _shim._view_layer()


def _keep(ob, node, values):
    """Record Maya attribute values the kit has no form for (a command's flags / Maya's command defaults)."""
    d, own = _store(ob, node)
    own.update(values)
    ob[ATTR_PROP] = d


# --- creation helpers ------------------------------------------------------------------------------------------------

def _ctx():
    return bpy.context


def _targets(cmd, args):
    from .cmds_deform_ops import _points
    if list(_flatten(args)):
        return _points(cmd, args)
    return {o: None for o in _shim._selection()}


def _new_mod(obs, before):
    for ob in obs:
        for md in ob.modifiers:
            if (ob.name, md.name) not in before:
                return ob, md
    return None, None


def _rename(pairs, name):
    """Rename the node (its modifier on every object, its weights vertex group) to ``name`` (Maya -n)."""
    from .cmds_deform_ops import _unique_modifier_name
    if not pairs:
        return None
    from ..operators import deformers
    old = pairs[0][1].name
    if str(name) == old:            # -n wire1 on the node that is already wire1 (not wire2)
        return old
    new = _unique_modifier_name(str(name))
    for ob, md in pairs:
        base = deformers.base_of(md)
        md.name = new
        if base is not None and deformers.base_of(md) is None:
            deformers.note_name(ob, new, base)   # wr stays a wire node
        vg = ob.vertex_groups.get(old) if hasattr(ob, "vertex_groups") else None
        if vg is not None:
            vg.name = new
        if getattr(md, "vertex_group", None) == old:
            md.vertex_group = new
        from ..operators import wire_deformer
        if md.type == 'NODES':
            try:
                from .. import compat
                compat.gn_input_attribute(md, wire_deformer.ident(md, "Weight"), new)
            except (AttributeError, KeyError, TypeError, ValueError):
                pass
    return new


def _pairs(obs, before):
    out = []
    for ob in obs:
        for md in ob.modifiers:
            if (ob.name, md.name) not in before:
                out.append((ob, md))
    return out


def _select_node(name):
    from . import cmds_nodes
    cmds_nodes.select_nodes([name])


_IGNORED = (("before", "bf"), ("after", "af"), ("frontOfChain", "foc"), ("split", "sp"), ("parallel", "par"),
            ("exclusive", "ex"), ("partition", "pt"), ("ignoreSelected", "is"), ("deformerTools", "dt"),
            ("afterReference", "ar"), ("geometry", "g"))


def _ignore(f):
    for long, short in _IGNORED:
        f.get(long, short)


def _make(cmd, args, create, flags, name):
    """Run the kit builder ``create(context)`` on the command's objects / points; returns (node, pairs)."""
    from .cmds_deform_ops import _select_points, _object_mode
    context = _ctx()
    targets = _targets(cmd, args)
    targets = {o: i for o, i in targets.items() if o.type == 'MESH'}
    if not targets:
        raise RuntimeError(f"{cmd}: no mesh to deform")
    obs = list(targets)
    before = {(ob.name, md.name) for ob in obs for md in ob.modifiers}
    _select_points(context, targets)
    try:
        create(context)
    finally:
        _object_mode(context)
    pairs = _pairs(obs, before)
    if not pairs:
        raise RuntimeError(f"{cmd}: the kit's deformer did not run")
    node = pairs[0][1].name
    if name:
        node = _rename(pairs, name)
    for attr, v in flags.items():
        set_attr(node, attr, v)
    return node, pairs


def _query_or_edit(cmd, args, kwargs):
    """``<cmd> -q -<attr>`` / ``<cmd> -e -<attr> v`` on an existing node: the flags are its attributes."""
    names = [str(n) for n in _flatten(args)]
    q = kwargs.pop("query", kwargs.pop("q", False))
    e = kwargs.pop("edit", kwargs.pop("e", False))
    if not (q or e):
        return None
    if not names or node_of(names[0]) is None:
        raise RuntimeError(f"{cmd}: name the {cmd} node")
    node = names[0]
    if q:
        keys = list(kwargs)
        if len(keys) != 1:
            raise RuntimeError(f"{cmd}: query one flag")
        return (get_attr(node, _LONG.get(keys[0], keys[0])),)[0]
    for k, v in kwargs.items():
        set_attr(node, _LONG.get(k, k), v)
    return [node]


_LONG = {"si": "smoothingIterations", "ss": "smoothingStep", "pbv": "pinBorderVertices", "ic": "inwardConstraint",
         "oc": "outwardConstraint", "en": "envelope", "dis": "displacement", "dw": "distanceWeight",
         "sq": "squashConstraint", "st": "stretchConstraint", "shs": "shearStrength", "bs": "bendStrength",
         "fr": "falloffRadius", "fm": "falloffMode", "fas": "falloffAroundSelection"}


def _flag_values(f, specs):
    out = {}
    for long, short in specs:
        v = f.get(long, short)
        if v is not None:
            out[long] = v
    return out


# --- deltaMush / tension -----------------------------------------------------------------------------------------------

_DM_FLAGS = (("smoothingIterations", "si"), ("smoothingStep", "ss"), ("pinBorderVertices", "pbv"),
             ("inwardConstraint", "ic"), ("outwardConstraint", "oc"), ("envelope", "en"), ("displacement", "dis"),
             ("distanceWeight", "dw"))


def deltaMush(*args, **kwargs):
    """``deltaMush pPlane1`` = Deform > Delta Mush (the kit's Geometry Nodes delta mush, rest = the shape before
    deformers): returns
    [deltaMushN] and selects it; flags = the node's attributes (-si -ss -pbv -ic -oc -en)."""
    r = _query_or_edit("deltaMush", args, kwargs)
    if r is not None:
        return r
    f = _Flags("deltaMush", kwargs)
    name = f.get("name", "n")
    _ignore(f)
    flags = _flag_values(f, _DM_FLAGS)
    f.done()
    from ..operators import deformers
    node, _pairs_ = _make("deltaMush", args, lambda c: deformers.create(c, 'DELTA_MUSH'), flags, name)
    _select_node(node)
    return [node]


_TENSION_FLAGS = (("smoothingIterations", "si"), ("smoothingStep", "ss"), ("pinBorderVertices", "pbv"),
                  ("inwardConstraint", "ic"), ("outwardConstraint", "oc"), ("squashConstraint", "sq"),
                  ("stretchConstraint", "st"), ("shearStrength", "shs"), ("bendStrength", "bs"),
                  ("envelope", "en"))


def tension(*args, **kwargs):
    """``tension pCylinder1`` = Deform > Tension (the kit's Geometry Nodes tension, rest = the shape at creation):
    returns [tensionN] and selects it; flags = the node's attributes."""
    r = _query_or_edit("tension", args, kwargs)
    if r is not None:
        return r
    f = _Flags("tension", kwargs)
    name = f.get("name", "n")
    _ignore(f)
    flags = _flag_values(f, _TENSION_FLAGS)
    f.done()
    from ..operators import deformers_205a
    node, _p = _make("tension", args, lambda c: deformers_205a.create(c, 'TENSION'), {}, name)
    for attr, v in flags.items():
        set_attr(node, attr, v)
    _select_node(node)
    return [node]


# --- softMod --------------------------------------------------------------------------------------------------------

def softMod(*args, **kwargs):
    """``softMod pPlane1 -fr 2 -fc 0 0 0`` = Deform > Soft Modification: the kit softMod ``softModN`` with Maya's smooth
    falloff around the falloff centre (default the object's pivot) and its handle ``softModNHandle`` there (translate 0,
    the pivot at the centre like Maya's); returns [softModN, softModNHandle] and selects the handle."""
    r = _query_or_edit("softMod", args, kwargs)
    if r is not None:
        return r
    from ..operators import cluster_soft_mod
    from .cmds_deform_ops import _activate, _rename_deformer
    f = _Flags("softMod", kwargs)
    radius = float(f.get("falloffRadius", "fr", cluster_soft_mod.SOFT_MOD_RADIUS))
    centre = f.get("falloffCenter", "fc")
    mode = f.get("falloffMode", "fm", 0)
    around = f.get("falloffAroundSelection", "fas", False)
    masking = f.get("falloffMasking", "fma", True)
    env = f.get("envelope", "en")
    name = f.get("name", "n")
    rel = f.get("relative", "rel", False)
    f.get("curveInterpolation", "ci")
    f.get("curvePoint", "cp")
    f.get("curveValue", "cv")
    f.get("resetGeometry", "rg")
    f.get("weightedNode", "wn")
    f.get("bindState", "bs")
    _ignore(f)
    f.done()
    if rel:
        raise RuntimeError("softMod: -relative is not supported in Maya Workflow Kit")
    context = _ctx()
    targets = _targets("softMod", args)
    obs = [o for o in targets if o.type == 'MESH']
    if len(obs) != 1:
        raise RuntimeError("softMod: one mesh per soft modification in Maya Workflow Kit")
    ob = obs[0]
    before = {md.name for md in ob.modifiers}
    _activate(context, [ob], ob)
    if bpy.ops.allset.soft_mod(radius=radius) != {'FINISHED'}:
        raise RuntimeError("softMod: the kit's Soft Modification did not run")
    from ..operators import maya_deform_nodes
    md = next(m for m in ob.modifiers if m.name not in before)
    handle = maya_deform_nodes.handle_of(md)
    c = (Vector(_shim.from_maya([_shim._to_bu(float(x)) for x in centre])) if centre is not None
         else ob.matrix_world.translation.copy())
    # Maya: the handle's translate is 0 and its pivot at the falloff centre (the kit's pivot offset = delta_location)
    handle.location = (0.0, 0.0, 0.0)
    handle.delta_location = c
    _shim.new_rotation_mode(handle)
    _shim.note_pivot(handle)
    context.view_layer.update()
    maya_deform_nodes.bind_soft_mod(md, c)
    if env is not None:
        maya_deform_nodes.set_(md, "Envelope", float(env))
    node = md.name
    if name:
        node = _rename_deformer(ob, md, str(name), handle)
    _keep(ob, node, {"falloffMode": int(mode), "falloffAroundSelection": bool(around),
                     "falloffMasking": bool(masking)})
    _shim._select_only([handle])
    _shim._view_layer()
    return [node, handle.name]


# --- proximityWrap ----------------------------------------------------------------------------------------------------

def proximityWrap(*args, **kwargs):
    """``proximityWrap pPlane1`` makes the node ``proximityWrapN`` for the driven mesh (no driver yet: no effect, like
    Maya); ``proximityWrap -e -addDrivers <shape> node`` = Deform > Proximity Wrap with that driver (Surface Deform
    bound now). ``-q -drivers`` lists them."""
    from ..operators import deformers
    from .cmds_deform_ops import _activate
    f = _Flags("proximityWrap", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    add = f.get("addDrivers", "ad")
    drivers = f.get("drivers", "drv", False)
    name = f.get("name", "n")
    for long, short in (("removeDrivers", "rd"), ("applyUserDefaults", "aud"), ("canBind", "cb"),
                        ("createAsDefault", "cad")):
        f.get(long, short)
    _ignore(f)
    f.done()
    names = [str(n) for n in _flatten(args)]
    context = _ctx()
    if query or edit:
        if not names or node_of(names[0]) is None:
            raise RuntimeError("proximityWrap: name the proximityWrap node")
        node = names[0]
        mtype, pairs = node_of(node)
        if query:
            if drivers:
                return [_shim.shape_of(md.target) for _o, md in pairs if getattr(md, "target", None) is not None]
            return None
        if add is not None:
            driven = [o for o in bpy.data.objects if node in (o.get(PW_PENDING, ()) or ())]
            driven += [o for o, _md in pairs if o not in driven]
            drv = [_shim._object(d) for d in _flatten([add])]
            if not driven or not drv:
                raise RuntimeError("proximityWrap: nothing to wrap")
            before = {(o.name, m.name) for o in driven for m in o.modifiers}
            sel = _shim.ls(selection=True) or []
            _activate(context, driven + drv[:1], drv[0])
            deformers.create(context, 'PROXIMITY_WRAP')
            new = _pairs(driven, before)
            for o, m in new:
                if m.type == 'SURFACE_DEFORM' and m.name != node:
                    old = m.name
                    m.name = node
                    for h in o.modifiers:        # its transform hook follows the name (proximityWrapNBase)
                        if h.name == old + "Base":
                            h.name = node + "Base"
                    vg = o.vertex_groups.get(old)
                    if vg is not None:
                        vg.name = node
                        m.vertex_group = node
            for o in driven:
                pend = [p for p in (o.get(PW_PENDING, ()) or ()) if p != node]
                if pend:
                    o[PW_PENDING] = pend
                elif PW_PENDING in o.keys():
                    del o[PW_PENDING]
            _shim.select(sel) if sel else _shim.select(clear=True)
            _shim._view_layer()
        return None
    obs = [_shim._object(n) for n in names] if names else _shim._selection()
    obs = [o for o in obs if o.type == 'MESH']
    if not obs:
        raise RuntimeError("proximityWrap: name the mesh to deform")
    node = str(name) if name else deformers.new_name("proximityWrap")
    taken = {p for o in bpy.data.objects for p in (o.get(PW_PENDING, ()) or ())}
    while node in taken:
        node = deformers.new_name("proximityWrap") if not name else node + "1"
    for o in obs:
        o[PW_PENDING] = list(o.get(PW_PENDING, ()) or ()) + [node]
    return [node]


# --- wire / sculpt ----------------------------------------------------------------------------------------------------

def wire(*args, **kwargs):
    """``wire pPlane1 -w curve1 -dds 0 2`` = Deform > Wire (the kit wire, base wire = a hidden copy of the curve):
    returns [wireN] and selects the curve like Maya."""
    from ..operators import deformers
    f = _Flags("wire", kwargs)
    wires = f.get("wire", "w")
    dds = f.get("dropoffDistance", "dds")
    env = f.get("envelope", "en")
    name = f.get("name", "n")
    for long, short in (("groupWithBase", "gw"), ("crossingEffect", "ce"), ("localInfluence", "li"),
                        ("holder", "h"), ("wireCount", "wc")):
        v = f.get(long, short)
        if long in ("crossingEffect", "localInfluence") and v not in (None, 0, 0.0):
            raise RuntimeError(f"wire: -{long} is not supported in Maya Workflow Kit")
    _ignore(f)
    f.done()
    if not wires:
        raise RuntimeError("wire: -wire <curve> is needed in Maya Workflow Kit")
    crv = _shim._object(list(_flatten([wires]))[0])
    targets = {o: i for o, i in _targets("wire", args).items() if o.type == 'MESH'}
    if not targets:
        raise RuntimeError("wire: no mesh to deform")
    values = {}
    if dds is not None:
        d = list(_flatten([dds]))
        values["dropoff"] = float(d[-1])
    if env is not None:
        values["envelope"] = float(env)
    from .cmds_deform_ops import _select_points, _object_mode, _activate
    context = _ctx()
    obs = list(targets)
    before = {(ob.name, md.name) for ob in obs for md in ob.modifiers}
    if all(i is None for i in targets.values()):
        _activate(context, obs + [crv], crv)
    else:
        _select_points(context, targets)
        crv.select_set(True)
    try:
        deformers.create(context, 'WIRE', values)
    finally:
        _object_mode(context)
    pairs = _pairs(obs, before)
    if not pairs:
        raise RuntimeError("wire: the kit's wire did not run")
    node = pairs[0][1].name
    if name:
        node = _rename(pairs, name)
    from ..operators import wire_deformer
    base = bpy.data.objects.get(crv.name + wire_deformer.BASE_SUFFIX)
    if base is not None:
        # Maya's base wire: a hidden duplicate of the curve, its shape named like a new curve (curveShape1)
        taken = {_shim.shape_of(o) for o in bpy.data.objects if o.data is not None} | {o.name for o in bpy.data.objects}
        n = 1
        while f"curveShape{n}" in taken:
            n += 1
        stale = bpy.data.curves.get(f"curveShape{n}")
        if stale is not None and stale.users == 0:
            stale.name = f"curveShape{n}_unused"
        base.data.name = f"curveShape{n}"
        _shim.new_rotation_mode(base)
        base.hide_viewport = True
    _shim._select_only([crv])
    _shim._view_layer()
    return [node]


def sculpt(*args, **kwargs):
    """``sculpt pSphere1`` = Deform > Sculpt: returns [sculptN, sculptorN, sculptNStretchOrigin] and selects the
    sculptor (at the deformed points' centre)."""
    from ..operators import deformers_205a
    f = _Flags("sculpt", kwargs)
    mode = f.get("mode", "m")
    inside = f.get("insideMode", "im")
    md_ = f.get("maxDisplacement", "mxd")
    dd = f.get("dropoffDistance", "dds")
    dt = f.get("dropoffType", "dt")
    name = f.get("name", "n")
    f.get("objectCentered", "oc")
    f.get("sculptTool", "st")
    _ignore(f)
    f.done()
    values = {}
    if mode is not None:
        values["mode"] = {"flip": "Flip", "project": "Project", "stretch": "Stretch"}.get(str(mode).lower(), "Stretch")
    if inside is not None:
        values["inside_mode"] = {"ring": "Ring", "even": "Even"}.get(str(inside).lower(), "Even")
    # the command's default is 1 (Maya 2027, probes/p54); the menu's option window keeps its own 0.1
    values["max_displacement"] = float(md_) if md_ is not None else 1.0
    if dd is not None:
        values["dropoff_distance"] = float(dd)
    if dt is not None:
        values["dropoff_type"] = {"none": "None", "linear": "Linear"}.get(str(dt).lower(), "Linear")
    holder = {}

    def run(context):
        holder["sculptor"] = deformers_205a.create(context, 'SCULPT', values)
    node, pairs = _make("sculpt", args, run, {}, name)
    sculptor = holder["sculptor"]
    origin = bpy.data.objects.get(f"{pairs[0][1].name}StretchOrigin") or \
        next((o for o in bpy.data.objects if o.name.endswith("StretchOrigin") and o.name.startswith("sculpt")), None)
    for o in (sculptor, origin):
        if o is not None:
            _shim.new_rotation_mode(o)
    _shim._select_only([sculptor])
    return [node, sculptor.name, origin.name if origin is not None else node + "StretchOrigin"]


# --- shim wrappers: ls -type, nodeType / objectType, getAttr / setAttr --------------------------------------------------

def _flag(kwargs, long, short):
    for k in (long, short):
        if k in kwargs:
            return kwargs[k]
    return None


def _wrap_ls(old):
    def ls(*args, **kwargs):
        typ = _flag(kwargs, "type", "typ")
        types = [typ] if isinstance(typ, str) else list(typ or [])
        mine = [t for t in types if t in DEFORMER_TYPES or t in FILTERS]
        other_flags = set(kwargs) - {"type", "typ", "long", "l"}
        if not mine or other_flags:
            return old(*args, **kwargs)
        rest = [t for t in types if t not in mine]
        found = nodes()
        names = [str(n).rsplit("|", 1)[-1] for n in _flatten(args)]
        pool = names if names else list(found)
        out = [n for n in pool if n in found and any(_is_type(found[n][0], t) for t in mine)]
        if rest:
            kw = dict(kwargs)
            kw.pop("typ", None)
            kw["type"] = rest
            out += [n for n in (old(*args, **kw) or []) if n not in out]
        return out
    return ls


def _wrap_type(old, objtype=False):
    def fn(*args, **kwargs):
        names = list(_flatten(args))
        if len(names) == 1 and "[" not in str(names[0]):
            node = str(names[0]).rsplit("|", 1)[-1].split(".", 1)[0]
            hit = node_of(node)
            if hit is not None and bpy.data.objects.get(node) is None:
                t = hit[0]
                chain = ["geometryFilter"] + (["weightGeometryFilter"] if t not in _UNWEIGHTED else []) + [t]
                if objtype:
                    if "isType" in kwargs or "i" in kwargs:
                        return t == _flag(kwargs, "isType", "i")
                    if "isAType" in kwargs or "isa" in kwargs:
                        return _flag(kwargs, "isAType", "isa") in chain
                    return t
                if _flag(kwargs, "inherited", "i"):
                    return chain
                return t
        return old(*args, **kwargs)
    return fn


def _get(fn, args, kwargs):
    from .cmds_rig import PASS
    text = str(args[0]) if args else ""
    if "." not in text or "[" in text.split(".", 1)[0]:
        return PASS
    node, attr = text.rsplit("|", 1)[-1].split(".", 1)
    if bpy.data.objects.get(node) is not None or node_of(node) is None:
        return PASS
    if node_of(node)[0] == "blendShape":
        return PASS                                  # cmds_deform_ops: target aliases
    if any(k in kwargs for k in ("time", "t", "type", "typ", "lock", "l", "keyable", "k")):
        return PASS
    try:
        return get_attr(node, _LONG.get(attr, attr))
    except KeyError:
        return PASS


def _set(fn, args, kwargs):
    from .cmds_rig import PASS
    text = str(args[0]) if args else ""
    if "." not in text:
        return PASS
    node, attr = text.rsplit("|", 1)[-1].split(".", 1)
    values = list(_flatten(args[1:]))
    if not values or bpy.data.objects.get(node) is not None or node_of(node) is None:
        return PASS
    if node_of(node)[0] == "blendShape":
        return PASS
    try:
        set_attr(node, _LONG.get(attr, attr), values[0])
    except KeyError:
        return PASS
    return None


_CV = re.compile(r"^(.+)\.cv\[(\d+|\*)(?::(\d+))?\]$")


def _curve_cvs(text):
    """(curve object, [(spline point, is_bezier)]) of ``curve1.cv[a:b]`` on a NURBS / poly curve, else None."""
    m = _CV.match(str(text))
    if m is None:
        return None
    ob = bpy.data.objects.get(m.group(1).rsplit("|", 1)[-1])
    if ob is None:
        ob = next((o for o in bpy.data.objects if o.type == 'CURVE' and _shim.shape_of(o) == m.group(1)), None)
    if ob is None or ob.type != 'CURVE':
        return None
    from .cmds_select_ops import _is_bezier
    pts = []
    if _is_bezier(ob):
        # a Maya bezierCurve: cv[3k] = anchor k, cv[3k - 1] / cv[3k + 1] its in / out tangent (none past the ends)
        bps = ob.data.splines[0].bezier_points
        for k, bp in enumerate(bps):
            if k > 0:
                pts.append((bp, "L"))
            pts.append((bp, True))
            if k < len(bps) - 1:
                pts.append((bp, "R"))
    else:
        for sp in ob.data.splines:
            pts += [(bp, True) for bp in sp.bezier_points] if sp.type == 'BEZIER' else [(p, False) for p in sp.points]
    if m.group(2) == "*":
        ids = range(len(pts))
    else:
        a = int(m.group(2))
        ids = range(a, int(m.group(3) or a) + 1)
    if any(i >= len(pts) for i in ids):
        raise RuntimeError(f"{text} does not exist")
    return ob, [pts[i] for i in ids]


def _move_tangent(bp, side, mw, inv, v, rel):
    """Move a bezierCurve tangent CV (``side`` "L" in, "R" out of anchor ``bp``). Like Maya, a smooth anchor (the
    other tangent pointing the opposite way) keeps it smooth: the other tangent turns with this one, mirrored
    (Even, the default) or keeping its length (Uneven, ``bezierAnchorState -even 0``; parity 1646, 1647)."""
    from ..operators.curves_maya import is_uneven
    attr, other = ("handle_left", "handle_right") if side == "L" else ("handle_right", "handle_left")
    co = Vector(bp.co)
    mine, theirs = Vector(getattr(bp, attr)) - co, Vector(getattr(bp, other)) - co
    smooth = mine.length > 1e-9 and theirs.length > 1e-9 and \
        mine.normalized().dot(theirs.normalized()) < -1.0 + 1e-6
    new = inv @ ((mw @ (co + mine) + v) if rel else v)
    lt, rt = bp.handle_left_type, bp.handle_right_type
    bp.handle_left_type = bp.handle_right_type = 'FREE'
    setattr(bp, attr, new)
    d = new - co
    if smooth and d.length > 1e-9:
        length = theirs.length if is_uneven(bp) else d.length
        setattr(bp, other, co - d.normalized() * length)
    bp.handle_left_type, bp.handle_right_type = lt, rt


def _move(fn, args, kwargs):
    """``move -r 0 1 0 curve1.cv[1:2]``: curve CVs in world space (Maya's units and axes)."""
    from .cmds_rig import PASS
    from .cmds_shim import _split_values
    try:
        values, names = _split_values(args)
    except ValueError:
        return PASS
    names = [n for n in names if n is not None]
    hits = [_curve_cvs(n) for n in names]
    if not names or any(h is None for h in hits) or len(values) != 3:
        return PASS
    rel = bool(kwargs.get("relative", kwargs.get("r", False)))
    v = Vector(_shim.from_maya([_shim._to_bu(float(x)) for x in values]))
    bpy.context.view_layer.update()
    for ob, pts in hits:
        mw = ob.matrix_world
        inv = mw.inverted_safe()
        for p, bez in pts:
            if bez in ("L", "R"):
                _move_tangent(p, bez, mw, inv, v, rel)
                continue
            co = Vector(p.co[:3])
            world = (mw @ co + v) if rel else v
            new = inv @ world
            if bez:
                d = new - co
                p.co = new
                p.handle_left = Vector(p.handle_left) + d
                p.handle_right = Vector(p.handle_right) + d
            else:
                p.co = (*new, p.co[3])
        ob.data.update_tag()
        ob.update_tag()
    _shim._view_layer()
    return None


def _chain_intercept():
    from . import cmds_rig
    for command, mine in (("getAttr", _get), ("setAttr", _set), ("move", _move)):
        old = cmds_rig._INTERCEPT.get(command)
        if getattr(old, "_deform_ops2", False):
            continue

        def handler(fn, args, kwargs, _mine=mine, _old=old, _first=command == "move"):
            # move: curve CVs before the shim's component move (meshes only); attributes: joints, constraints,
            # blendShape / skin / lattice nodes first
            if _first:
                r = _mine(fn, args, kwargs)
                if r is not cmds_rig.PASS or _old is None:
                    return r
                return _old(fn, args, kwargs)
            r = _old(fn, args, kwargs) if _old is not None else cmds_rig.PASS
            if r is not cmds_rig.PASS:
                return r
            return _mine(fn, args, kwargs)
        handler._deform_ops2 = True
        cmds_rig._INTERCEPT[command] = handler


def _extend_shim():
    """Wrap shim commands (ls -type / nodeType / objectType on deformer nodes, getAttr / setAttr through cmds_rig's
    intercept) once cmds_shim has loaded."""
    for name, wrap in (("ls", _wrap_ls), ("nodeType", _wrap_type),
                       ("objectType", lambda old: _wrap_type(old, objtype=True))):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)
    _chain_intercept()


__all__ = ["deltaMush", "tension", "softMod", "proximityWrap", "wire", "sculpt"]
