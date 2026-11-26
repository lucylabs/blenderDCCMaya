# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: deformer and rigging commands run through the kit's menu operators / builders, so a script
gives what the menu item gives: ``skinCluster`` (Skin > Bind Skin, ``skin_bind.bind_skin``), ``skinPercent``,
``copySkinWeights`` (Skin > Copy Skin Weights), ``cluster`` / ``percent`` (Deform > Cluster), ``nonLinear``
(Deform > Nonlinear, ``deformers.create``), ``lattice`` (Deform > Lattice), ``blendShape`` (Deform > Blend Shape,
in-betweens: ``blend_shapes_227``), ``ikHandle`` (Skeleton > Create IK Handle), ``poleVectorConstraint``
(Constrain > Pole Vector) and ``aimConstraint -worldUpType object``.

Kit mapping (Maya node -> Blender): skinClusterN = the mesh's Armature modifier, influences = its joint vertex groups
(weights by vertex group); clusterN = a Hook modifier + clusterNHandle empty, weights = vertex group clusterN; bendN /
twistN = the kit's nonlinear modifier + bendNHandle; ffdN = a Lattice modifier + ffdNLattice; a blendShape node = the
base's shape keys (Key datablock named like the node, one key block per target, alias = key block name); ikHandleN =
an IK constraint aimed at the ikHandleN empty (the kit has no effector node: its name is returned like Maya's).
Node attributes the shim reads / writes here (``getAttr`` / ``setAttr`` / ``setKeyframe``): blendShape target aliases
and ``.envelope``, ikHandle ``.poleVector``, a lattice's ``s/t/uDivisions``."""

import re

import bmesh
import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_COMP = re.compile(r"^(.+)\.(vtx|cv|pt)\[(\*|\d+)(?::(\d+))?\]$")


def _ctx():
    return bpy.context


def _object_mode(context):
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


def _activate(context, obs, active=None):
    _object_mode(context)
    vl = context.view_layer
    for o in vl.objects:
        if o.select_get() and o not in obs:
            o.select_set(False)
    for o in obs:
        o.select_set(True)
    vl.objects.active = active or obs[-1]


def _points(cmd, args):
    """{object: [vertex ids] or None (= every point)} of the names (``pPlane1.vtx[0:2]``, a bare object = all)."""
    out = {}
    for n in _flatten(args):
        m = _COMP.match(str(n))
        if m is None:
            out[_shim._object(n)] = None
            continue
        ob = _shim._object(m.group(1))
        if m.group(3) == "*" or out.get(ob, []) is None:
            out[ob] = None
            continue
        a = int(m.group(3))
        b = int(m.group(4)) if m.group(4) is not None else a
        out.setdefault(ob, []).extend(range(a, b + 1))
    return out


def _select_points(context, targets):
    """Edit mode on the meshes with exactly these vertices selected (None = whole objects, object mode)."""
    obs = list(targets)
    _activate(context, obs, obs[0])
    if all(ids is None for ids in targets.values()):
        return False
    bpy.ops.object.mode_set(mode='EDIT')
    context.tool_settings.mesh_select_mode = (True, False, False)
    for ob, ids in targets.items():
        bm = bmesh.from_edit_mesh(ob.data)
        bm.verts.ensure_lookup_table()
        for el in (*bm.verts, *bm.edges, *bm.faces):
            el.select = False
        for i in (range(len(bm.verts)) if ids is None else sorted(set(ids))):
            if not 0 <= i < len(bm.verts):
                raise RuntimeError(f"{ob.name}.vtx[{i}] does not exist")
            bm.verts[i].select = True
        bm.select_flush_mode()
        bmesh.update_edit_mesh(ob.data)
    return True


def _modifier(name, types=None):
    """(object, modifier) of the deformer node ``name`` (a kit modifier of that name), else (None, None)."""
    name = str(name)
    for ob in bpy.context.scene.objects:
        md = getattr(ob, "modifiers", {}).get(name) if hasattr(ob, "modifiers") else None
        if md is not None and (types is None or md.type in types):
            return ob, md
    return None, None


# --- skinCluster / skinPercent / copySkinWeights ---------------------------------------------------------------

_BIND_METHOD = {0: 'CLOSEST_DISTANCE', 1: 'CLOSEST_HIERARCHY', 2: 'HEAT_MAP'}
_SKIN_METHOD = {0: 'CLASSIC_LINEAR', 1: 'DUAL_QUATERNION', 2: 'WEIGHT_BLENDED'}
_NORMALIZE = {0: "NONE", 1: "INTERACTIVE", 2: "POST"}
INFLUENCES_PROP = "allset_sc_influences"     # mesh: the skinCluster's influences in Maya's order
BIND_METHOD_PROP = "allset_sc_bind_method"   # mesh: the bind's method (skin_bind.BIND_METHODS key)


def _skin(name):
    """(mesh, Armature modifier) of skinCluster ``name``, or of the skin on mesh ``name``."""
    from ..operators.skin_cluster import armature_modifier
    ob, md = _modifier(name, {'ARMATURE'})
    if ob is not None:
        return ob, md
    try:
        ob = _shim._object(str(name).split(".")[0])
    except (ValueError, RuntimeError):
        ob = None
    md = armature_modifier(ob) if ob is not None and ob.type == 'MESH' else None
    if md is None:
        raise RuntimeError(f"{name} is not a skinCluster")
    return ob, md


def influences(mesh):
    """The skinCluster's influence (joint) names in Maya's order: the bind's joints, then any added later."""
    from ..operators.skin_cluster import influences as kit_influences
    have = [vg.name for vg in kit_influences(mesh)]
    order = [n for n in mesh.get(INFLUENCES_PROP, ()) if n in have]
    return order + [n for n in have if n not in order]


def skinCluster(*args, **kwargs):
    """``skinCluster joint1 joint2 pCylinder1 -tsb`` = Skin > Bind Skin; returns [skinClusterN]. ``-q`` with
    ``-mi`` / ``-omi`` / ``-dr`` / ``-inf`` / ``-wi`` / ``-nw`` / ``-sm`` / ``-bm``; ``-e -mi`` / ``-omi``."""
    from ..operators import rig_maya, skin_basics, skin_bind, skin_influences
    from .cmds_rig_common import find_joint
    f = _Flags("skinCluster", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    mi = f.get("maximumInfluences", "mi")
    omi = f.get("obeyMaxInfluences", "omi")
    dr = f.get("dropoffRate", "dr")
    bm = f.get("bindMethod", "bm")
    sm = f.get("skinMethod", "sm")
    nw = f.get("normalizeWeights", "nw")
    tsb = f.get("toSelectedBones", "tsb", False)
    inf = f.get("influence", "inf")
    wi = f.get("weightedInfluence", "wi")
    geo = f.get("geometry", "g")
    name = f.get("name", "n")
    rui = f.get("removeUnusedInfluence", "rui", False)
    fnw = f.get("forceNormalizeWeights", "fnw", False)
    ai = f.get("addInfluence", "ai")
    ri = f.get("removeInfluence", "ri")
    wt = f.get("weight", "wt")
    lw = f.get("lockWeights", "lw", False)
    for long, short in (("constructionHistory", "ch"), ("toSkeletonAndTransforms", "tst"), ("frontOfChain", "foc"),
                        ("heatmapFalloff", "hmf"), ("weightDistribution", "wd"), ("polySmoothness", "ps"),
                        ("smoothWeights", "sw"), ("smoothWeightsMaxIterations", "swi"), ("bindPose", "bp"),
                        ("includeHiddenSelections", "ihs"), ("dropoffRateFlag", "drf")):
        f.get(long, short)
    f.done()
    context = _ctx()
    names = list(_flatten(args))
    if query or edit:
        if not names:
            raise RuntimeError("skinCluster: name a skinCluster or a skinned mesh")
        mesh, md = _skin(names[0])
        if edit:
            if mi is not None:
                mesh[rig_maya.MAX_INFLUENCES_PROP] = int(mi)
            if omi is not None:
                mesh[skin_basics.MAINTAIN_MAX] = bool(omi)
            if nw is not None:
                from ..operators.skin_cluster import NORMALIZE_PROP
                mesh[NORMALIZE_PROP] = _NORMALIZE.get(int(nw), "INTERACTIVE")
            if fnw:
                normalize_all(mesh)
            if ai is not None:
                add_influences(mesh, ai, wt, bool(lw), float(dr) if dr is not None else skin_bind.DROPOFF)
                _shim.select([h[1].name for h in _joint_names("skinCluster", ai)], replace=True)   # Maya 978
            if ri is not None:
                remove_influences(mesh, ri)
            if rui and ai is None and ri is None:
                for n in skin_influences.unused_influences(mesh):
                    mesh.vertex_groups.remove(mesh.vertex_groups[n])
                    mesh[INFLUENCES_PROP] = [x for x in mesh.get(INFLUENCES_PROP, ()) if x != n]
            mesh.data.update()
            _shim._view_layer()
            return None
        if mi:
            return int(mesh.get(rig_maya.MAX_INFLUENCES_PROP, 5))
        if omi:
            return bool(mesh.get(skin_basics.MAINTAIN_MAX, False))
        if dr:
            return float(skin_bind.DROPOFF)
        if inf or wi:
            out = influences(mesh)
            if wi:
                out = [n for n in out if any(g.group == mesh.vertex_groups[n].index and g.weight > 0
                                            for v in mesh.data.vertices for g in v.groups)]
            return out
        if geo:
            return [_shim.shape_of(mesh) or mesh.name]
        if nw:
            return {"NONE": 0, "INTERACTIVE": 1, "POST": 2}[mesh.get("allset_normalize", "INTERACTIVE")]
        if sm:
            from ..operators import skin_method
            return {v: k for k, v in _SKIN_METHOD.items()}.get(skin_method.method_of(mesh), 0) \
                if hasattr(skin_method, "method_of") else 0
        return md.name
    arm, joints, meshes = None, [], []
    for n in names:
        hit = find_joint(n)
        if hit is not None:
            if arm is not None and hit[0] != arm:
                raise RuntimeError("skinCluster: the joints must be in one skeleton in Maya Workflow Kit")
            arm = hit[0]
            joints.append(hit[1].name)
            continue
        ob = _shim._object(n)
        if ob.type == 'ARMATURE':
            arm = ob
        elif ob.type == 'MESH':
            meshes.append(ob)
        else:
            raise RuntimeError(f"skinCluster: {ob.name} can't be bound in Maya Workflow Kit")
    if arm is None or not meshes:
        raise RuntimeError("skinCluster: name the joints and the geometry to bind")
    from ..operators.skin_cluster import armature_modifier
    for m in meshes:
        if armature_modifier(m) is not None:
            raise RuntimeError(f"skinCluster: {m.name} is already connected to a skinCluster")
    # Maya: -tsb binds to the named joints only; without it every joint below the named ones (their hierarchy)
    only = None
    if tsb and joints:
        only = set(joints)
    elif joints:
        roots = [arm.data.bones[j] for j in joints]
        only = {b.name for r in roots for b in (r, *r.children_recursive)}
    # the command's default -bindMethod is 1, closest in hierarchy (the Bind Skin menu's default is closest distance)
    bind = _BIND_METHOD.get(int(bm), 'CLOSEST_HIERARCHY') if bm is not None else 'CLOSEST_HIERARCHY'
    skinning = _SKIN_METHOD.get(int(sm), 'CLASSIC_LINEAR') if sm is not None else 'CLASSIC_LINEAR'
    order = joints if tsb and joints else [b.name for b in arm.data.bones if only is None or b.name in only]
    _object_mode(context)
    context.view_layer.update()          # a mesh moved just before the bind: weigh its current world points
    # the command's default maxInfluences is 2 (Maya goldens 115 / 255 / 417: two weights per vertex without -mi);
    # the Bind Skin option box passes its own value (5)
    skin_bind.bind_skin(context, arm, meshes, int(mi) if mi is not None else 2, only,
                        _NORMALIZE.get(int(nw), "INTERACTIVE") if nw is not None else "INTERACTIVE",
                        bool(rui), False, bind, float(dr) if dr is not None else skin_bind.DROPOFF, skinning,
                        bool(omi) if omi is not None else False)
    out = []
    for m in meshes:
        for j in order:           # Maya keeps every influence, weighted or not
            if m.vertex_groups.get(j) is None:
                m.vertex_groups.new(name=j)
        m[INFLUENCES_PROP] = list(order)
        m[BIND_METHOD_PROP] = bind            # skinPercent -resetToDefault weighs again this way
        md = armature_modifier(m)
        if name and md.name != str(name):       # already the asked name (skinCluster1): keep it
            md.name = _unique_modifier_name(str(name))
        out.append(md.name)
    # Maya leaves the first joint selected
    if joints:
        _shim.select(joints[0])
    return out


def _joint_names(cmd, value):
    from .cmds_rig_common import find_joint
    out = []
    for n in ([value] if isinstance(value, str) else list(_flatten([value]))):
        hit = find_joint(str(n))
        if hit is None:
            raise RuntimeError(f"skinCluster: {n} is not a joint")
        out.append(hit)
    return out


def add_influences(mesh, value, weight=None, lock=False, dropoff=4.0):
    """``skinCluster -e -addInfluence joint [-weight w] [-lockWeights]`` (Skin > Edit Influences > Add Influence):
    with -weight the new influence weighs ``w`` on every vertex (the others scaled by 1 - w), else the weights are
    worked out again by distance with it (the kit's Add Influence). Joints of the skin's skeleton only."""
    from ..operators import skin_influences
    from ..operators.skin_cluster import armature_modifier
    arm = armature_modifier(mesh).object
    names = []
    for ob, bone in _joint_names("skinCluster", value):
        if ob is not arm:
            raise RuntimeError(f"skinCluster: {bone.name} is not in the skin's skeleton in Maya Workflow Kit")
        if bone.name in influences(mesh):
            raise RuntimeError(f"skinCluster: {bone.name} is already an influence of {mesh.name}")
        names.append(bone.name)
    if weight is None and not lock:
        skin_influences.add_influence(mesh, names, False, 0.0, dropoff)
    else:
        skin_influences.add_influence(mesh, names, True, float(weight or 0.0), dropoff)
        if not lock:
            for n in names:
                mesh.vertex_groups[n].lock_weight = False
    for n in names:
        if mesh.vertex_groups.get(n) is None:
            mesh.vertex_groups.new(name=n)
    mesh[INFLUENCES_PROP] = list(mesh.get(INFLUENCES_PROP, ())) + [n for n in names
                                                                   if n not in mesh.get(INFLUENCES_PROP, ())]


def remove_influences(mesh, value):
    """``skinCluster -e -removeInfluence joint`` (Skin > Edit Influences > Remove Influence): the joint's weights
    go to the other influences (each vertex normalised again)."""
    from ..operators import skin_influences
    names = []
    for _ob, bone in _joint_names("skinCluster", value):
        if bone.name not in influences(mesh):
            raise RuntimeError(f"skinCluster: {bone.name} is not an influence of {mesh.name}")
        names.append(bone.name)
    skin_influences.remove_influence(mesh, names)
    mesh[INFLUENCES_PROP] = [n for n in mesh.get(INFLUENCES_PROP, ()) if n not in names]


def reset_default(mesh, ids):
    """``skinPercent -resetToDefault`` (Skin > Reset Default Weights) on vertices ``ids``: their bind weights again
    (the bind's method, max influences and dropoff, the skin's influences, the points where the skin binds them)."""
    import numpy as np
    from ..operators import rig_maya, skin_bind
    from ..operators.skin_cluster import armature_modifier
    arm = armature_modifier(mesh).object
    infl = [n for n in influences(mesh) if arm.data.bones.get(n) is not None]
    me = mesh.data
    co = np.array([tuple(me.vertices[i].co) for i in ids], dtype=np.float64).reshape(-1, 3)
    mw = np.array(mesh.matrix_world)
    pts = co @ mw[:3, :3].T + mw[:3, 3]
    segs = skin_bind.joint_segments(arm, set(infl), bound_children=True)
    method = mesh.get(BIND_METHOD_PROP, "CLOSEST_HIERARCHY")
    drop = mesh.get(rig_maya.DROPOFF_PROP)
    dropoff = float(next(iter(drop.values()))) if drop else skin_bind.DROPOFF
    names, w = skin_bind.closest_distance_weights(
        pts, segs, dropoff, int(mesh.get(rig_maya.MAX_INFLUENCES_PROP, 5)),
        skin_bind.joint_hierarchy(arm, list(segs)) if method == "CLOSEST_HIERARCHY" else None)
    for row, vi in enumerate(ids):
        new = {n: 0.0 for n in infl}
        new.update({n: float(w[row, j]) for j, n in enumerate(names)})
        _set_weights(mesh, vi, new)
    mesh.data.update()
    _shim._view_layer()


def normalize_all(mesh, ids=None):
    """Skin > Normalize Weights (``skinCluster -e -forceNormalizeWeights``): each vertex's influence weights scaled to
    sum to 1."""
    infl = influences(mesh)
    for vi in (range(len(mesh.data.vertices)) if ids is None else ids):
        cur = dict(zip(infl, _weights(mesh, vi, infl)))
        total = sum(cur.values())
        if total > 1e-12 and abs(total - 1.0) > 1e-12:
            _set_weights(mesh, vi, {n: w / total for n, w in cur.items()})
    mesh.data.update()
    _shim._view_layer()


def prune(mesh, ids, below, normalize=True):
    """Skin > Prune Small Weights (``skinPercent -pruneWeights``): weights under ``below`` set to 0, the rest
    normalised (Maya, with the skin's normalization on)."""
    infl = influences(mesh)
    for vi in ids:
        cur = dict(zip(infl, _weights(mesh, vi, infl)))
        new = {n: (w if w >= below else 0.0) for n, w in cur.items()}
        total = sum(new.values())
        if normalize and total > 1e-12:
            new = {n: w / total for n, w in new.items()}
        if new != cur:
            _set_weights(mesh, vi, new)
    mesh.data.update()
    _shim._view_layer()


def _reselect(names):
    """The selection a command found (``ls -sl`` names: objects, joints) back after the kit operator."""
    if names:
        _shim.select(names, replace=True)
    else:
        _shim.select(clear=True)


def _unique_modifier_name(name):
    taken = {md.name for ob in bpy.data.objects for md in getattr(ob, "modifiers", ())}
    if name not in taken:
        return name
    m = re.match(r"^(.*?)(\d*)$", name)
    base, i = m.group(1), int(m.group(2) or 0) + 1
    while f"{base}{i}" in taken:
        i += 1
    return f"{base}{i}"


def _weights(mesh, vi, names):
    v = mesh.data.vertices[vi]
    by_index = {g.group: g.weight for g in v.groups}
    return [float(by_index.get(mesh.vertex_groups[n].index, 0.0)) for n in names]


def _set_weights(mesh, vi, values):
    for n, w in values.items():
        vg = mesh.vertex_groups[n]
        if w > 0.0:
            vg.add([vi], float(w), 'REPLACE')
        else:
            vg.remove([vi])


def skinPercent(*args, **kwargs):
    """``skinPercent skinCluster1 pPlane1.vtx[0] -tv joint2 1`` sets weights (the other influences scaled to fill the
    rest, like Maya with normalization); ``-q -v`` = the weights in influence order (``-t joint`` = that one's),
    ``-q -t`` = the influences; ``-pruneWeights v`` = Prune Small Weights; ``-resetToDefault`` = Reset Default
    Weights."""
    f = _Flags("skinPercent", kwargs)
    query = f.get("query", "q", False)
    value = f.get("value", "v", False)
    transform = f.get("transform", "t")
    tv = f.get("transformValue", "tv")
    zero = f.get("ignoreBelow", "ib")
    normalize = f.get("normalize", "nrm", True)
    rel = f.get("relative", "r", False)
    f.get("zeroRemainingInfluences", "zri")
    prw = f.get("pruneWeights", "prw")
    rtd = f.get("resetToDefault", "rtd", False)
    f.done()
    names = list(_flatten(args))
    if len(names) < 1:
        raise RuntimeError("skinPercent: name the skinCluster and the vertices")
    mesh, _md = _skin(names[0])
    if mesh.mode == 'EDIT':          # a weight tool run in edit mode (Copy / Paste Vertex Weights, Hammer): its weights
        mesh.update_from_editmode()
    infl = influences(mesh)
    pts = _points("skinPercent", names[1:]) if len(names) > 1 else {mesh: None}
    ids = []
    for ob, idx in pts.items():
        if ob != mesh:
            raise RuntimeError(f"skinPercent: {ob.name} is not deformed by {names[0]}")
        ids.extend(range(len(mesh.data.vertices)) if idx is None else idx)
    if query:
        if transform is not None and not isinstance(transform, bool):
            if transform not in infl:
                raise RuntimeError(f"skinPercent: {transform} is not an influence of {names[0]}")
            vals = [_weights(mesh, vi, [transform])[0] for vi in ids]
            return vals[0] if len(vals) == 1 else vals
        if transform:
            want = None if zero is None else float(zero)
            if want is None:
                return list(infl)
            return [n for n in infl if any(w > want for w in (_weights(mesh, vi, [n])[0] for vi in ids))]
        if value:
            if zero is not None:
                out = []
                for vi in ids:
                    out.extend(w for w in _weights(mesh, vi, infl) if w > float(zero))
                return out
            if len(ids) == 1:
                return _weights(mesh, ids[0], infl)
            # Maya: several vertices -> the average per influence
            sums = [0.0] * len(infl)
            for vi in ids:
                for i, w in enumerate(_weights(mesh, vi, infl)):
                    sums[i] += w
            return [s / len(ids) for s in sums]
        return None
    if rtd:
        reset_default(mesh, sorted(set(ids)))
        if tv is None and prw is None:
            return None
    if prw is not None:
        from ..operators.skin_cluster import NORMALIZE_PROP
        prune(mesh, ids, float(prw), mesh.get(NORMALIZE_PROP, "INTERACTIVE") != "NONE")
        if tv is None:
            return None
    if tv is None:
        return None
    pairs = [tv] if tv and not isinstance(tv[0], (list, tuple)) else list(tv)
    want = {}
    for j, w in pairs:
        j = str(j)
        if j not in infl:
            raise RuntimeError(f"skinPercent: {j} is not an influence of {names[0]}")
        want[j] = float(w)
    for vi in ids:
        cur = dict(zip(infl, _weights(mesh, vi, infl)))
        new = dict(cur)
        for j, w in want.items():
            new[j] = max(0.0, cur[j] + w if rel else w)
        if normalize:
            fixed = sum(new[j] for j in want)
            rest = [n for n in infl if n not in want]
            others = sum(cur[n] for n in rest)
            left = max(0.0, 1.0 - fixed)
            for n in rest:
                new[n] = cur[n] * left / others if others > 1e-12 else 0.0
            if others <= 1e-12 and fixed > 1e-12 and fixed != 1.0:
                for j in want:
                    new[j] = new[j] / fixed
        top = max(new.values(), default=0.0)
        if top > 1.0:
            # -normalize off with a weight over 1 (post normalization): a vertex group holds 0..1, so the vertex's
            # weights are scaled down together; their ratios (what post normalization deforms by) are kept
            new = {n: w / top for n, w in new.items()}
        _set_weights(mesh, vi, new)
    mesh.data.update()
    _shim._view_layer()
    return None


_SURFACE = {"closestPoint": "CLOSEST_POINT", "rayCast": "RAY_CAST", "closestComponent": "CLOSEST_COMPONENT",
            "uvSpace": "UV_SPACE"}
_INFLUENCE = {"closestJoint": "CLOSEST_JOINT", "closestBone": "CLOSEST_BONE", "oneToOne": "ONE_TO_ONE",
              "label": "LABEL", "name": "NAME"}


def copySkinWeights(*args, **kwargs):
    """``copySkinWeights -ss skinCluster1 -ds skinCluster2 -noMirror -sa closestPoint -ia oneToOne`` = Skin > Copy
    Skin Weights from the source skin's mesh to the destination's (or ``source destination`` meshes)."""
    from ..operators import skin_copy_mirror as scm
    f = _Flags("copySkinWeights", kwargs)
    ss = f.get("sourceSkin", "ss")
    ds = f.get("destinationSkin", "ds")
    no_mirror = f.get("noMirror", "nm", False)
    sa = f.get("surfaceAssociation", "sa", "closestPoint")
    ia = f.get("influenceAssociation", "ia")
    norm = f.get("normalize", "nr", False)
    mm = f.get("mirrorMode", "mm")
    mi = f.get("mirrorInverse", "mi", False)
    for long, short in (("uvSpace", "uv"), ("sampleSpace", "spa"), ("noBlendWeight", "nbw"), ("smooth", "sm")):
        v = f.get(long, short)
        if v not in (None, False) and long not in ("sampleSpace", "noBlendWeight", "smooth"):
            raise RuntimeError(f"copySkinWeights: -{long} is not supported in Maya Workflow Kit")
    f.done()
    names = list(_flatten(args))
    if not no_mirror:
        return _mirror_skin(ss, ds, names, mm or "XY", bool(mi), sa, ia, bool(norm))
    names = list(_flatten(args))
    if ss is not None and ds is not None:
        src, _m = _skin(ss)
        dst, _m = _skin(ds)
    elif len(names) >= 2:
        src, dst = _shim._object(names[0]), _shim._object(names[1])
    else:
        raise RuntimeError("copySkinWeights: name the source and destination skins")
    if sa not in _SURFACE:
        raise RuntimeError(f"copySkinWeights: -surfaceAssociation {sa} is not supported")
    modes = [ia] if isinstance(ia, str) else list(ia or ["closestJoint"])
    props = {"surface": _SURFACE[sa], "normalize": bool(norm)}
    keys = [k for k, _l, _d in scm.INFLUENCE_ASSOCIATION]
    for i, m in enumerate(modes[:3]):
        k = _INFLUENCE.get(m)
        if k is None or k not in keys:
            raise RuntimeError(f"copySkinWeights: -influenceAssociation {m} is not supported")
        props[f"influence{i + 1}"] = k
    surf = [k for k, _l, _d in scm.SURFACE_ASSOCIATION]
    if props["surface"] not in surf:
        raise RuntimeError(f"copySkinWeights: -surfaceAssociation {sa} is not supported")
    context = _ctx()
    sel = _shim.ls(selection=True) or []
    _activate(context, [src, dst], dst)
    r = bpy.ops.allset.copy_skin_weights(**props)
    if r != {'FINISHED'}:
        raise RuntimeError("copySkinWeights: the kit's Copy Skin Weights did not run")
    order = [n for n in src.get(INFLUENCES_PROP, ()) if n in dst.vertex_groups]
    if order and not dst.get(INFLUENCES_PROP):
        dst[INFLUENCES_PROP] = order
    _reselect(sel)
    return None


def _mirror_skin(ss, ds, names, mm, inverse, sa, ia, norm):
    """``copySkinWeights -ss skinCluster1 -ds skinCluster1 -mirrorMode YZ [-mirrorInverse]`` = Skin > Mirror Skin
    Weights on one skin (Maya: + side onto - side, -mirrorInverse the other way; selected vertices only, when some
    are selected)."""
    from ..operators import skin_copy_mirror as scm
    if mm not in scm.PLANE_AXIS:
        raise RuntimeError(f"copySkinWeights: -mirrorMode {mm} is not valid (XY, YZ, XZ)")
    if sa != "closestPoint":
        raise RuntimeError(f"copySkinWeights: mirroring with -surfaceAssociation {sa} is not supported")
    if ss is not None:
        src, _m = _skin(ss)
        dst = _skin(ds)[0] if ds is not None else src
    elif names:
        src = _shim._object(names[0])
        dst = _shim._object(names[-1])
    else:
        sel = [o for o in _shim._selection() if o.type == 'MESH']
        if not sel:
            raise RuntimeError("copySkinWeights: name the skin to mirror")
        src = dst = sel[0]
    if src is not dst:
        raise RuntimeError("copySkinWeights: mirroring between two skins is not supported in Maya Workflow Kit")
    modes = []
    for m in ([ia] if isinstance(ia, str) else list(ia or ["closestJoint"])):
        k = {"closestJoint": "CLOSEST_JOINT", "label": "LABEL"}.get(m)
        if k is None:
            raise RuntimeError(f"copySkinWeights: mirroring with -influenceAssociation {m} is not supported")
        modes.append(k)
    axis, p2n = scm.plane_axis(mm, not inverse)
    from ..operators import skin_basics
    with skin_basics._ObjectData(src):
        scm.mirror_weights(src, axis, p2n, tuple(modes), [], None, norm)
    _shim._view_layer()
    return None


# --- cluster / percent ---------------------------------------------------------------------------------------------

def cluster(*args, **kwargs):
    """``cluster pPlane1.vtx[0:2]`` = Deform > Cluster: a Hook ``clusterN`` and its handle ``clusterNHandle`` at the
    points' centre; returns [clusterN, clusterNHandle] and selects the handle. ``-en`` = envelope, ``-n`` names it."""
    f = _Flags("cluster", kwargs)
    env = f.get("envelope", "en", 1.0)
    name = f.get("name", "n")
    rel = f.get("relative", "rel", False)
    for long, short in (("bindState", "bs"), ("weightedNode", "wn"), ("frontOfChain", "foc"),
                        ("before", "bf"), ("after", "af"), ("split", "sp"), ("parallel", "par")):
        f.get(long, short)
    f.done()
    if rel:
        raise RuntimeError("cluster: -relative is not supported in Maya Workflow Kit")
    context = _ctx()
    targets = _points("cluster", args) if list(_flatten(args)) else {o: None for o in _shim._selection()}
    if len(targets) != 1:
        raise RuntimeError("cluster: one object's points per cluster in Maya Workflow Kit")
    ob = next(iter(targets))
    before = {md.name for md in ob.modifiers}
    _select_points(context, targets)
    r = bpy.ops.allset.cluster(envelope=float(env))
    _object_mode(context)
    if r != {'FINISHED'}:
        raise RuntimeError("cluster: the kit's Cluster did not run")
    md = next(m for m in ob.modifiers if m.name not in before)
    handle = md.object
    # Maya: the handle's translate is 0, its pivot at the points' centre (the kit's pivot offset = delta_location)
    handle.delta_location = handle.location.copy()
    handle.location = (0.0, 0.0, 0.0)
    _shim.new_rotation_mode(handle)
    if name:
        name = str(name)
        # Maya 2027: a name that begins the word "cluster" (clu, clus...) leaves the node <name>HandleCluster (its
        # ls -type cluster / history name) while the command still returns <name>; other names name the node as given
        node = name + "HandleCluster" if "cluster".startswith(name) else name
        _rename_deformer(ob, md, node, handle)
        if node != name:
            handle.name = name + "Handle"
        _shim._select_only([handle])
        return [name, handle.name]
    _shim._select_only([handle])
    return [md.name, handle.name]


def _rename_deformer(ob, md, name, handle=None, suffix="Handle"):
    from ..operators import deformers
    old = md.name
    base = deformers.base_of(md)
    new = _unique_modifier_name(name)
    md.name = new
    if base is not None and deformers.base_of(md) is None:
        deformers.note_name(ob, new, base)       # bnd stays a nonLinear node
    vg = ob.vertex_groups.get(old) if hasattr(ob, "vertex_groups") else None
    if vg is not None:
        vg.name = new
        if getattr(md, "vertex_group", None) == old:
            md.vertex_group = new
        if md.type == 'NODES':
            from ..operators import maya_deform_nodes
            maya_deform_nodes.rename_group(md, old, new)
    if handle is not None:
        handle.name = new + suffix
    return new


def percent(*args, **kwargs):
    """``percent cluster1 pPlane1.vtx[1] -v 0.5``: the deformer's weight on the points (its vertex group); ``-q -v``
    reads them."""
    f = _Flags("percent", kwargs)
    query = f.get("query", "q", False)
    value = f.get("value", "v")
    f.get("dropoffPosition", "dp")
    f.get("dropoffDistance", "dd")
    f.get("multiplyBy", "m")
    f.done()
    names = list(_flatten(args))
    if not names:
        raise RuntimeError("percent: name the deformer and the points")
    ob0, md = _modifier(names[0])
    if md is None:
        raise RuntimeError(f"percent: {names[0]} is not a deformer")
    group = getattr(md, "vertex_group", "") or md.name
    pts = _points("percent", names[1:]) if len(names) > 1 else {ob0: None}
    out = []
    for ob, idx in pts.items():
        vg = ob.vertex_groups.get(group)
        if vg is None:
            raise RuntimeError(f"percent: {ob.name} is not deformed by {names[0]}")
        ids = range(len(ob.data.vertices)) if idx is None else idx
        for vi in ids:
            if query:
                w = 0.0
                for g in ob.data.vertices[vi].groups:
                    if g.group == vg.index:
                        w = g.weight
                out.append(float(w))
            elif value is not None:
                vg.add([vi], float(value), 'REPLACE')
        ob.data.update()
    _shim._view_layer()
    return out if query else None


# --- nonLinear / lattice -------------------------------------------------------------------------------------------

_NL_KINDS = {"bend": 'BEND', "twist": 'TWIST', "squash": 'SQUASH', "flare": 'FLARE', "sine": 'SINE', "wave": 'WAVE'}
# Maya flag -> option-window value of deformers.create
_NL_FLAGS = (("curvature", "cur", "curvature"), ("lowBound", "lb", "low"), ("highBound", "hb", "high"),
             ("endAngle", "ea", "end_angle"), ("factor", "f", "factor"), ("endFlareX", "efx", "end_flare"),
             ("amplitude", "amp", "amplitude"), ("wavelength", "wav", "wavelength"),
             ("maxRadius", "mxr", "max_radius"), ("startFlareX", "sfx", "start_flare_x"),
             ("startFlareZ", "sfz", "start_flare_z"), ("endFlareZ", "efz", "end_flare_z"), ("curve", "c", "curve"))


def _deformer(context, kind, values, targets):
    from ..operators import deformers
    _select_points(context, targets)
    try:
        return deformers.create(context, kind, values)
    finally:
        _object_mode(context)


def _new_modifier(obs, before):
    for ob in obs:
        for md in getattr(ob, "modifiers", ()):
            if (ob.name, md.name) not in before:
                return ob, md
    return None, None


def nonLinear(*args, **kwargs):
    """``nonLinear pCylinder1 -type bend -curvature 90`` = Deform > Nonlinear: returns [bendN, bendNHandle] and
    selects the handle (at the points' bounding-box centre, scale = half the longest side, like Maya)."""
    f = _Flags("nonLinear", kwargs)
    kind = f.get("type", "typ")
    name = f.get("name", "n")
    values = {}
    for long, short, key in _NL_FLAGS:
        v = f.get(long, short)
        if v is not None:
            values[key] = float(v)
    for long, short in (("before", "bf"), ("after", "af"), ("frontOfChain", "foc"), ("split", "sp"),
                        ("parallel", "par"), ("autoParent", "ap")):
        f.get(long, short)
    f.done()
    kind = _NL_KINDS.get(str(kind)) if kind is not None else None
    if kind is None:
        raise RuntimeError(f"nonLinear: -type must be one of {', '.join(_NL_KINDS)}")
    context = _ctx()
    targets = _points("nonLinear", args) if list(_flatten(args)) else {o: None for o in _shim._selection()}
    if not targets:
        raise RuntimeError("nonLinear: nothing to deform")
    before = {(ob.name, md.name) for ob in targets for md in getattr(ob, "modifiers", ())}
    handle = _deformer(context, kind, values, targets)
    _shim.new_rotation_mode(handle)
    ob, md = _new_modifier(list(targets), before)
    node = md.name if md is not None else handle.name[:-len("Handle")]
    if name and md is not None:
        node = _rename_deformer(ob, md, str(name), handle)
    _shim._select_only([handle])
    return [node, handle.name]


def lattice(*args, **kwargs):
    """``lattice pCube1 -dv 2 3 2 -oc 1`` = Deform > Lattice: returns [ffdN, ffdNLattice, ffdNBase]; ffdNLattice is
    selected. The kit's base is a Hook to the lattice on the deformed mesh (no ffdNBase object)."""
    f = _Flags("lattice", kwargs)
    dv = f.get("divisions", "dv", (2, 5, 2))
    oc = f.get("objectCentered", "oc", True)
    ldv = f.get("ldivisions", "ldv")
    name = f.get("name", "n")
    for long, short in (("before", "bf"), ("after", "af"), ("frontOfChain", "foc"), ("split", "sp"),
                        ("parallel", "par"), ("outsideLattice", "ol"), ("freezeMapping", "fm"),
                        ("commonParent", "cp"), ("position", "pos"), ("scale", "s"), ("rotation", "ro"),
                        ("latticeReset", "lr")):
        v = f.get(long, short)
        if long in ("position", "scale", "rotation", "commonParent") and v not in (None, False):
            raise RuntimeError(f"lattice: -{long} is not supported in Maya Workflow Kit")
    f.done()
    del ldv
    context = _ctx()
    targets = _points("lattice", args) if list(_flatten(args)) else {o: None for o in _shim._selection()}
    if not targets:
        raise RuntimeError("lattice: nothing to deform")
    before = {(ob.name, md.name) for ob in targets for md in getattr(ob, "modifiers", ())}
    lob = _deformer(context, 'LATTICE', {"divisions": tuple(int(x) for x in dv), "center": bool(oc)}, targets)
    _shim.new_rotation_mode(lob)
    node = lob.name[:-len("Lattice")] if lob.name.endswith("Lattice") else lob.name
    base = bpy.data.objects.get(node + "Base")
    if base is not None and base.get("allset_shape_type") == "baseLattice":
        _shim.new_rotation_mode(base)
    if name:
        ob, md = _new_modifier(list(targets), before)
        while md is not None and md.type != 'LATTICE':
            before.add((ob.name, md.name))
            ob, md = _new_modifier(list(targets), before)
        if md is not None:
            node = _unique_modifier_name(str(name))
            from ..operators import maya_deform_nodes
            old = md.name
            from ..operators import deformers
            for o in targets:
                for m in list(o.modifiers):
                    if m.name in (old, old + "Base"):
                        m.name = node + m.name[len(old):]
                        if deformers.base_of(m) is None and not deformers.is_base(m):
                            deformers.note_name(o, m.name, "ffd" if m.name == node else "ffdBase")
                        if m.type == 'LATTICE' and m.vertex_group == old:
                            m.vertex_group = node
                maya_deform_nodes.rename_ffd_parts(o, old, node)
                vg = o.vertex_groups.get(old) if hasattr(o, "vertex_groups") else None
                if vg is not None:
                    vg.name = node
            base = bpy.data.objects.get(old + "Base")
            if base is not None and base.get("allset_shape_type") == "baseLattice":
                base.name = node + "Base"
            lob.name = node + "Lattice"
            if lob.data is not None and lob.data.users == 1:
                lob.data.name = node + "LatticeShape"      # Maya: latLatticeShape
    _shim._select_only([lob])
    return [node, lob.name, node + "Base"]


# --- blendShape ----------------------------------------------------------------------------------------------------

def _shape_key(name):
    """(base object, Key) of blendShape node ``name`` (the Key datablock's name), or of mesh ``name``'s keys."""
    from ..ui import shape_editor
    key = bpy.data.shape_keys.get(str(name))
    if key is not None:
        ob = shape_editor.owner(key)
        if ob is not None:
            return ob, key
    try:
        ob = _shim._object(name)
    except (ValueError, RuntimeError):
        ob = None
    if ob is not None and ob.type == 'MESH' and ob.data.shape_keys is not None:
        return ob, ob.data.shape_keys
    raise RuntimeError(f"No blendShape node named {name}")


def _targets_of(key):
    from ..operators import blend_shapes_227
    return [kb for kb in blend_shapes_227.target_blocks(key)]


def _add_targets(context, base, targets, node_name):
    """Deform > Blend Shape with ``targets`` picked one at a time (Maya's target order), base last."""
    for i, t in enumerate(targets):
        if len(t.data.vertices) != len(base.data.vertices):
            raise RuntimeError(f"blendShape: {t.name} has a different vertex count than {base.name}")
        _activate(context, [t, base], base)
        r = bpy.ops.allset.blend_shape(node_name=node_name if i == 0 else "", check_topology=False)
        if r != {'FINISHED'}:
            raise RuntimeError("blendShape: the kit's Blend Shape did not run")


def blendShape(*args, **kwargs):
    """``blendShape target... base -n name`` = Deform > Blend Shape (shape keys on the base, named like the
    targets); returns [blendShapeN]. ``-q -w`` / ``-q -t``, ``-e -w [(index, value)]``, ``-e -t (base, index, target,
    weight)`` adds a target, with ``-ib`` an in-between at that weight."""
    from ..operators import blend_shapes_227
    f = _Flags("blendShape", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    name = f.get("name", "n")
    weight = f.get("weight", "w")
    target = f.get("target", "t")
    ib = f.get("inBetween", "ib", False)
    env = f.get("envelope", "en")
    origin = f.get("origin", "o", "local")
    for long, short in (("frontOfChain", "foc"), ("before", "bf"), ("after", "af"), ("split", "sp"),
                        ("parallel", "par"), ("topologyCheck", "tc"), ("automatic", "at"),
                        ("inBetweenType", "ibt"), ("tangentSpace", "ts"), ("deformerTools", "dt")):
        f.get(long, short)
    f.done()
    context = _ctx()
    names = list(_flatten(args))
    if query or edit:
        if not names:
            raise RuntimeError("blendShape: name the blendShape node")
        base, key = _shape_key(names[0])
        blocks = _targets_of(key)
        if query:
            if weight:
                return [float(kb.value) for kb in blocks]
            if target:
                return [kb.name for kb in blocks]
            if env:
                return 1.0 if base.show_only_shape_key is False else 0.0
            return None
        if weight is not None:
            pairs = [weight] if not isinstance(weight[0], (list, tuple)) else list(weight)
            for i, w in pairs:
                blocks[int(i)].value = float(w)
        if target is not None:
            items = [target] if not isinstance(target[0], (list, tuple)) else list(target)
            sel = _shim.ls(selection=True) or []   # Maya's -e -t leaves the selection alone (parity 1629)
            for _b, index, tname, w in items:
                t_ob = _shim._object(tname)
                if ib:
                    kb = blocks[int(index)]
                    flat = [0.0] * (len(t_ob.data.vertices) * 3)
                    t_ob.data.vertices.foreach_get("co", flat)
                    blend_shapes_227.add_inbetween(key, kb.name, float(w), flat=flat, name=t_ob.name)
                else:
                    _add_targets(context, base, [t_ob], "")
                    _targets_of(key)[-1].value = 0.0
            _reselect(sel)
        _shim._view_layer()
        return None
    if str(origin).lower() not in ("local", "world"):
        raise RuntimeError(f"blendShape: -origin {origin} is not supported")
    obs = [_shim._object(n) for n in names] if names else _shim._selection()
    if len(obs) < 2:
        raise RuntimeError("blendShape: name the target shape(s), then the base")
    base, targets = obs[-1], obs[:-1]
    if base.type != 'MESH' or any(t.type != 'MESH' for t in targets):
        raise RuntimeError("blendShape: polygon meshes only in Maya Workflow Kit")
    new = base.data.shape_keys is None
    sel = _shim.ls(selection=True) or []
    node = str(name) if name else ""
    if node and node in bpy.data.shape_keys:
        raise RuntimeError(f"blendShape: {node} already exists")
    _add_targets(context, base, targets, node)
    key = base.data.shape_keys
    if str(origin).lower() == "world":
        to_base = base.matrix_world.inverted()
        for t in targets:
            kb = key.key_blocks[t.name]
            m = to_base @ t.matrix_world
            for i, v in enumerate(t.data.vertices):
                kb.data[i].co = m @ v.co
    if not new and node:
        key.name = node
    _reselect(sel)
    return [key.name]


# --- ikHandle / poleVectorConstraint / aimConstraint -worldUpObject ------------------------------------------------

_SOLVERS = {"ikRPsolver": 'RP', "ikSCsolver": 'SC'}


def _effector_name():
    taken = set(bpy.data.objects.keys())
    i = 1
    while f"effector{i}" in taken:
        i += 1
    return f"effector{i}"


def ikHandle(*args, **kwargs):
    """``ikHandle -sj joint1 -ee joint3 -sol ikRPsolver`` = Skeleton > Create IK Handle; returns [ikHandleN,
    effectorN] (the effector: ik_handle.make_effector) and selects the handle."""
    f = _Flags("ikHandle", kwargs)
    sj = f.get("startJoint", "sj")
    ee = f.get("endEffector", "ee")
    solver = f.get("solver", "sol", "ikRPsolver")
    name = f.get("name", "n")
    weight = f.get("weight", "w", 1.0)
    enable = f.get("solverEnable", "se", True)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    dh = f.get("disableHandles", "dh", False)
    eh = f.get("enableHandles", "eh", False)
    jl = f.get("jointList", "jl", False)
    crv = f.get("curve", "c")
    ccv = f.get("createCurve", "ccv", True)
    roc = f.get("rootOnCurve", "roc", True)
    pcv = f.get("parentCurve", "pcv", True)
    scv = f.get("snapCurve", "snc", False)
    ns = f.get("numSpans", "ns", 1)
    f.get("simplifyCurve", "scv")
    f.get("rootTwistMode", "rtm")
    f.get("twistType", "tws")
    f.get("createRootAxis", "cra")
    for long, short in (("priority", "p"), ("sticky", "s"), ("autoPriority", "ap"), ("snapHandleFlagToggle", "shf"),
                        ("snapHandleToEffector", "see"), ("positionWeight", "pw"), ("poWeight", "pow"),
                        ("forceSolver", "fs"), ("connectEffector", "ce"), ("exists", "ex"),
                        ("setupForRPsolver", "srp")):
        f.get(long, short)
    f.done()
    if dh or eh or query or edit:
        given = ("solverEnable" in kwargs or "se" in kwargs)
        return _ik_handle_edit(args, query, dh, eh, sj, ee, jl, crv, enable if given else None)
    names = [str(n) for n in _flatten(args)]
    if sj is None and ee is None and len(names) == 2:
        sj, ee = names
    if sj is None or ee is None:
        raise RuntimeError("ikHandle: -startJoint and -endEffector are needed in Maya Workflow Kit")
    if solver not in _SOLVERS and solver != "ikSplineSolver":
        raise RuntimeError(f"ikHandle: solver {solver} is not supported (ikRPsolver, ikSCsolver, ikSplineSolver)")
    from ..operators import ik_handle
    from .cmds_rig_common import find_joint
    a, b = find_joint(sj), find_joint(ee)
    if a is None or b is None or a[0] != b[0]:
        raise RuntimeError("ikHandle: the start and end joints must be joints of one skeleton")
    context = _ctx()
    _object_mode(context)
    if solver == "ikSplineSolver":
        return _spline_ik(context, a, b, name, crv, bool(ccv), bool(roc), bool(pcv), bool(scv), int(ns))
    handle = ik_handle.create_ik(context, a[0], (a[1].name, 'HEAD'), (b[1].name, 'HEAD'), _SOLVERS[solver],
                                 bool(enable), float(weight))
    if handle is None:
        raise RuntimeError("ikHandle: the end joint must be below the start joint")
    if name:
        old = handle.name
        _shim.set_name(handle, str(name), shape=False)
        for pb in a[0].pose.bones:
            for con in pb.constraints:
                if con.type == 'IK' and con.target == handle and con.name == old:
                    con.name = handle.name
    _shim._select_only([handle])
    eff = handle.get(ik_handle.EFFECTOR)
    return [handle.name, eff.name if isinstance(eff, bpy.types.Object) else _effector_name()]


def _spline_ik(context, a, b, name, crv, create_curve, root_on_curve, parent_curve, snap_curve, spans):
    """``ikHandle -sol ikSplineSolver`` = Skeleton > Create IK Spline Handle (ik_spline_handle.create_spline_ik):
    auto curve ``curveN`` (degree 3, -numSpans spans) through the chain, or -curve; returns [handle, effectorN,
    curveN] (-curve given: [handle, effectorN]) and selects the handle."""
    from ..operators import ik_handle, ik_spline_handle
    arm = a[0]
    curve = None
    if crv is not None:
        curve = _shim._object(crv)
        if curve.type != 'CURVE':
            raise RuntimeError(f"ikHandle: {curve.name} is not a NURBS curve")
    elif not create_curve:
        raise RuntimeError("ikHandle: -createCurve false needs -curve")
    made = ik_spline_handle.create_spline_ik(context, arm, (a[1].name, 'HEAD'), (b[1].name, 'HEAD'), curve,
                                            root_on_curve, snap_curve, parent_curve, max(1, spans))
    if made is None:
        raise RuntimeError("ikHandle: the end joint must be below the start joint")
    con, curve_ob = made
    handle = bpy.data.objects.get(con.name)
    if handle is not None:
        # Maya's spline handle sits on the end joint, turned like it (the curve moves it): a Child Of the end
        # joint's bone from where it is now
        _shim.new_rotation_mode(handle)
        context.view_layer.update()
        follow = handle.constraints.new('CHILD_OF')
        follow.name = SPLINE_HANDLE_FOLLOW
        follow.target = arm
        follow.subtarget = b[1].name
        follow.inverse_matrix = (arm.matrix_world @ arm.pose.bones[b[1].name].matrix).inverted_safe()
    if handle is not None and name:
        _shim.set_name(handle, str(name), shape=False)
        con.name = handle.name
        from ..operators import spline_twist
        rec = handle.get(spline_twist.HANDLE)
        if rec is not None:
            handle[spline_twist.HANDLE] = [rec[0], rec[1], con.name]
    if crv is None:
        _shim.new_rotation_mode(curve_ob)
        from ..operators import naming
        naming.apply_maya_name(curve_ob, "curve")
    if context.active_object is not None and context.active_object.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    eff = None
    if handle is not None:
        ik_bone = next(pb for pb in arm.pose.bones if any(c == con for c in pb.constraints))
        eff = ik_handle.make_effector(context, arm, ik_bone, (b[1].name, 'HEAD'), handle)
        _shim._select_only([handle])
    _shim._view_layer()
    out = [handle.name if handle is not None else con.name, eff.name if eff is not None else _effector_name()]
    return out + ([curve_ob.name] if crv is None else [])


SPLINE_HANDLE_FOLLOW = "Maya IK Spline handle"     # the spline handle's Child Of (part of the kit's handle)


def _handles(args):
    """IK handle objects named in ``args``, else the selected ones."""
    from ..operators import ik_handle
    obs = [_shim._object(n) for n in _flatten(args)] if list(_flatten(args)) else _shim._selection()
    return [o for o in obs if o.get(ik_handle.NODE_TYPE) == "ikHandle" or ik_handle.ik_constraints_on(o)
            or _spline_of(o) is not None]


def _spline_of(ob):
    from ..operators import spline_twist
    return spline_twist.handle_of(ob)


def _handle_constraints(h):
    from ..operators import ik_handle
    out = list(ik_handle.ik_constraints_on(h))
    sp = _spline_of(h)
    if sp is not None:
        arm, bone, con = sp
        out.append((arm, arm.pose.bones[bone], con))
    return out


def _ik_handle_edit(args, query, dh, eh, sj, ee, jl, crv, enable):
    """``ikHandle -e -disableHandles`` / ``-enableHandles`` (Skeleton > Disable / Enable Selected IK Handles: Ik
    Blend 0 / 1, the joints keep their pose while disabled) and ``ikHandle -q -sj / -ee / -sol / -jl / -c``."""
    from ..operators import ik_fk
    hs = _handles(args)
    if not hs:
        raise RuntimeError("ikHandle: No handle selected.")
    if query:
        h = hs[0]
        found = _handle_constraints(h)
        if not found:
            return None
        arm, pb, con = found[0]
        chain = [pb]
        while len(chain) < (con.chain_count or 255) and chain[-1].parent is not None:
            chain.append(chain[-1].parent)
        if sj:
            return chain[-1].name
        if ee:
            eff = h.get("allset_ik_effector")
            return eff.name if isinstance(eff, bpy.types.Object) else None
        if jl:
            return [b.name for b in reversed(chain)]
        if crv:
            return con.target.name if con.type == 'SPLINE_IK' and con.target is not None else None
        if con.type == 'SPLINE_IK':
            return "ikSplineSolver"
        return "ikSCsolver" if con.use_rotation or "allset_ik_sc" in h.keys() else "ikRPsolver"
    for h in hs:
        from ..operators.ik_fk_control import PRESNAP
        if eh and PRESNAP in h:          # moved by this script while disabled: Maya hasn't snapped it yet
            mw = h.matrix_world.copy()
            mw.translation = Vector(h[PRESNAP])
            h.matrix_world = mw
        if PRESNAP in h:
            del h[PRESNAP]
        for arm, pb, con in _handle_constraints(h):
            if dh or eh:
                if con.type == 'IK':
                    ik_fk.set_blend(arm, pb, con, 1.0 if eh else 0.0)
                else:
                    con.influence = 1.0 if eh else 0.0
            if enable is not None and not (dh or eh) and con.type == 'IK':
                con.mute = not bool(enable)
            arm.update_tag()
    _shim._view_layer()
    return None


def poleVectorConstraint(*args, **kwargs):
    """``poleVectorConstraint knee_pv ikHandle1`` = Constrain > Pole Vector; returns
    ['ikHandle1_poleVectorConstraint1']."""
    from ..operators import ik_handle
    f = _Flags("poleVectorConstraint", kwargs)
    f.get("weight", "w")
    name = f.get("name", "n")
    for long, short in (("query", "q"), ("edit", "e"), ("remove", "rm")):
        if f.get(long, short):
            raise RuntimeError(f"poleVectorConstraint: -{long} is not supported in Maya Workflow Kit")
    f.done()
    obs = _shim._objects(args)
    if len(obs) < 2:
        raise RuntimeError("poleVectorConstraint: name the pole object, then the IK handle")
    pole, handle = obs[0], obs[-1]
    found = ik_handle.ik_constraints_on(handle)
    if not found:
        raise RuntimeError(f"poleVectorConstraint: {handle.name} is not an IK handle")
    context = _ctx()
    _object_mode(context)
    for arm, pb, con in found:
        ik_handle.set_pole(context, arm, pb, con, pole)
    from .cmds_rig_common import PV_NODE, pole_node
    node = handle.get(PV_NODE)
    if not isinstance(node, str):
        node = str(name) if name else f"{handle.name}_poleVectorConstraint1"
        i = 1
        while pole_node(node) is not None or bpy.data.objects.get(node) is not None:
            i += 1
            node = f"{name or handle.name + '_poleVectorConstraint'}{i}"
        handle[PV_NODE] = node            # Maya's poleVectorConstraint node (ls / nodeType / delete)
    _shim._view_layer()
    return [node]


def aimConstraint(*args, **kwargs):
    """``aimConstraint`` with ``-worldUpType object -worldUpObject up`` (the up vector turns towards the up object,
    the kit's Object up aim: Damped Track + Locked Track); other world up types run the shim's aimConstraint."""
    from . import cmds_constraints, cmds_rig_common
    kw = dict(kwargs)
    wuo = kw.pop("worldUpObject", kw.pop("wuo", None))
    wut = kw.get("worldUpType", kw.get("wut"))
    if wuo is None and str(wut or "").lower() != "object":
        if wuo is not None or str(wut or "").lower() == "objectrotation":
            raise RuntimeError("aimConstraint: -worldUpType objectrotation is not supported in Maya Workflow Kit")
        return cmds_constraints.aimConstraint(*args, **kwargs)
    if any(kw.get(k) for k in ("query", "q", "edit", "e", "remove", "rm")):
        return cmds_constraints.aimConstraint(*args, **kwargs)
    for k in ("worldUpType", "wut"):
        kw.pop(k, None)
    kw["worldUpType"] = "none"
    out = cmds_constraints.aimConstraint(*args, **kw)
    from ..operators import rig_tools
    node = out[0]
    hit = cmds_rig_common.find_node(node)
    owner, _n, entry = hit
    damped = owner.constraints.get(node)
    up_ob = _shim._object(wuo) if wuo is not None else None
    aim = cmds_constraints._local(owner, entry["aim"])        # Y-up and a camera's / light's rest turn
    up = cmds_constraints._local(owner, kw.get("upVector", kw.get("u", (0, 1, 0))))
    con = rig_tools.aim(owner.constraints, damped, tuple(aim), tuple(up), "Object up", up_object=up_ob)
    con.name = node
    reg = cmds_rig_common._registry(owner)
    reg[node]["wut"] = "object"
    reg[node]["up"] = [float(x) for x in kw.get("upVector", kw.get("u", (0, 1, 0)))]
    if up_ob is not None:
        reg[node]["wuo"] = up_ob.name
    cmds_rig_common._store(owner, reg)
    _shim._view_layer()
    return out


# --- node attributes: blendShape aliases, ikHandle poleVector, lattice divisions ----------------------------------

def _plug(attr):
    text = str(attr)
    if "." not in text:
        return None, None
    node, name = text.split(".", 1)
    return node, name


def _bs_block(node, name):
    key = bpy.data.shape_keys.get(node)
    if key is None:
        return None, None
    from ..ui import shape_editor
    if shape_editor.owner(key) is None:
        return None, None
    m = re.match(r"^(?:weight|w)\[(\d+)\]$", name)
    blocks = _targets_of(key)
    if m:
        i = int(m.group(1))
        return key, (blocks[i] if i < len(blocks) else None)
    return key, next((kb for kb in blocks if kb.name == name), None)


def _lattice_ob(node):
    ob = bpy.data.objects.get(node)
    if ob is None:
        ob = next((o for o in bpy.data.objects if o.type == 'LATTICE' and _shim.shape_of(o) == node), None)
    return ob if ob is not None and ob.type == 'LATTICE' else None


_DIVS = {"sDivisions": "points_u", "sd": "points_u", "tDivisions": "points_w", "td": "points_w",
         "uDivisions": "points_v", "ud": "points_v"}      # Maya S T U = Blender u w v (Maya Y = Blender Z)


_SC_ATTRS = ("normalizeWeights", "nw", "maxInfluences", "mi", "maintainMaxInfluences", "mmi", "envelope", "en",
             "skinningMethod", "sm")


def _skin_node(node, name):
    """(mesh, modifier) when ``node.name`` is an attribute of a skinCluster node, else None."""
    if name not in _SC_ATTRS:
        return None
    ob, md = _modifier(node, {'ARMATURE'})
    return (ob, md) if ob is not None else None


def _skin_get(mesh, md, name):
    from ..operators import rig_maya, skin_basics
    from ..operators.skin_cluster import NORMALIZE_PROP
    if name in ("normalizeWeights", "nw"):
        return {"NONE": 0, "INTERACTIVE": 1, "POST": 2}.get(mesh.get(NORMALIZE_PROP, "INTERACTIVE"), 1)
    if name in ("maxInfluences", "mi"):
        return int(mesh.get(rig_maya.MAX_INFLUENCES_PROP, 5))
    if name in ("maintainMaxInfluences", "mmi"):
        return bool(mesh.get(skin_basics.MAINTAIN_MAX, False))
    if name in ("envelope", "en"):
        return 1.0 if md.show_viewport else 0.0
    return {"CLASSIC_LINEAR": 0, "DUAL_QUATERNION": 1}.get(
        'DUAL_QUATERNION' if md.use_deform_preserve_volume else 'CLASSIC_LINEAR', 0)


def _skin_set(mesh, md, name, v):
    from ..operators import rig_maya, skin_basics
    from ..operators.skin_cluster import NORMALIZE_PROP
    if name in ("normalizeWeights", "nw"):
        mesh[NORMALIZE_PROP] = _NORMALIZE.get(int(v), "INTERACTIVE")
    elif name in ("maxInfluences", "mi"):
        mesh[rig_maya.MAX_INFLUENCES_PROP] = int(v)
    elif name in ("maintainMaxInfluences", "mmi"):
        mesh[skin_basics.MAINTAIN_MAX] = bool(v)
    elif name in ("envelope", "en"):
        if float(v) not in (0.0, 1.0):
            raise RuntimeError("setAttr: a skinCluster envelope between 0 and 1 is not supported in Maya Workflow Kit")
        md.show_viewport = md.show_render = bool(v)
    else:
        md.use_deform_preserve_volume = int(v) == 1
    _shim._view_layer()


def _get(fn, args, kwargs):
    from .cmds_rig import PASS
    node, name = _plug(args[0] if args else "")
    if node is None:
        return PASS
    sk = _skin_node(node, name)
    if sk is not None:
        return _skin_get(sk[0], sk[1], name)
    key, kb = _bs_block(node, name)
    if key is not None:
        if name in ("envelope", "en"):
            return 1.0
        if kb is None:
            return PASS
        t = kwargs.get("time", kwargs.get("t"))
        if t is not None:
            from .. import compat
            path = f'key_blocks["{kb.name}"].value'
            fc = next((c for c in compat.id_fcurves(key) if c.data_path == path), None)
            if fc is not None:
                return float(fc.evaluate(float(t)))
        return float(kb.value)
    lob = _lattice_ob(node)
    if lob is not None and name in _DIVS:
        return int(getattr(lob.data, _DIVS[name]))
    if name in ("poleVector", "pv"):
        try:
            ob = _shim._object(node)
        except (ValueError, RuntimeError):
            return PASS
        from ..operators import ik_rp
        if all(k in ob for k in ik_rp.PV):
            return [tuple(_shim.getAttr(f"{ob.name}.{k}") for k in ik_rp.PV)]
    return PASS


def _set(fn, args, kwargs):
    from .cmds_rig import PASS
    node, name = _plug(args[0] if args else "")
    if node is None:
        return PASS
    values = list(_flatten(args[1:]))
    sk = _skin_node(node, name)
    if sk is not None and values:
        _skin_set(sk[0], sk[1], name, values[0])
        return None
    key, kb = _bs_block(node, name)
    if key is not None and kb is not None and values:
        kb.value = float(values[0])
        _shim._view_layer()
        return None
    lob = _lattice_ob(node)
    if lob is not None and name in _DIVS and values:
        setattr(lob.data, _DIVS[name], max(2, int(values[0])))
        return None
    if name in ("poleVector", "pv") and len(values) == 3:
        try:
            ob = _shim._object(node)
        except (ValueError, RuntimeError):
            return PASS
        from ..operators import ik_rp
        if all(k in ob for k in ik_rp.PV):
            for k, v in zip(ik_rp.PV, values):
                _shim.setAttr(f"{ob.name}.{k}", float(v))
            return None
    return PASS


_IDX = r"(\d+(?::\d+)?|\*)"
_LATTICE_PT = re.compile(r"^(.+)\.pt\[" + _IDX + r"\]\[" + _IDX + r"\]\[" + _IDX + r"\]$")


def _lattice_points(text):
    """(lattice object, [point indices]) of ``ffd1Lattice.pt[s][t][u]`` (``*`` = every one on that axis, ``a:b`` a
    range), else None.
    Maya S T U run along Maya X Y Z = Blender u, w and v reversed (Maya +Z = Blender -Y)."""
    m = _LATTICE_PT.match(str(text))
    if m is None:
        return None
    lob = _lattice_ob(m.group(1))
    if lob is None:
        return None
    lat = lob.data
    nu, nv, nw = lat.points_u, lat.points_v, lat.points_w

    def rng(g, n):
        if g == "*":
            return range(n)
        a, _, b = g.partition(":")
        return range(int(a), int(b or a) + 1)
    out = []
    for s in rng(m.group(2), nu):
        for t in rng(m.group(3), nw):
            for u in rng(m.group(4), nv):
                if s >= nu or t >= nw or u >= nv:
                    raise RuntimeError(f"{text} does not exist")
                out.append(s + (nv - 1 - u) * nu + t * nu * nv)
    return lob, out


def _move(fn, args, kwargs):
    """``move -r 0 1 0 ffd1Lattice.pt[1][2][1]``: lattice points in world space (Maya's units and axes)."""
    from .cmds_rig import PASS
    from .cmds_shim import _split_values
    try:
        values, names = _split_values(args)
    except ValueError:
        return PASS
    names = [n for n in names if n is not None]
    hits = [_lattice_points(n) for n in names]
    if not names or any(h is None for h in hits):
        return PASS
    rel = bool(kwargs.get("relative", kwargs.get("r", False)))
    v = _shim.from_maya([_shim._to_bu(x) for x in values])
    bpy.context.view_layer.update()
    for lob, ids in hits:
        mw = lob.matrix_world
        inv = mw.inverted_safe()
        for i in ids:
            p = lob.data.points[i]
            world = (mw @ p.co_deform + v) if rel else v
            p.co_deform = inv @ world
        lob.data.update_tag()
    _shim._view_layer()
    return None


def _scale(fn, args, kwargs):
    """``scale -r 1.6 1 1.6 ffd1Lattice.pt[0:1][3][0:1]``: lattice points scaled about their centre (Maya's default
    component pivot), in world axes (Maya's axes)."""
    from .cmds_rig import PASS
    from .cmds_shim import _split_values
    try:
        values, names = _split_values(args)
    except ValueError:
        return PASS
    names = [n for n in names if n is not None]
    hits = [_lattice_points(n) for n in names]
    if not names or any(h is None for h in hits) or len(values) != 3:
        return PASS
    if any(kwargs.get(k) for k in ("pivot", "p", "absolute", "a")):
        return PASS
    k = _shim.from_maya([float(x) for x in values], "SCALE")
    bpy.context.view_layer.update()
    pts = [(lob, i, lob.matrix_world @ lob.data.points[i].co_deform) for lob, ids in hits for i in ids]
    if not pts:
        return None
    lo = Vector([min(p[2][a] for p in pts) for a in range(3)])
    hi = Vector([max(p[2][a] for p in pts) for a in range(3)])
    c = (lo + hi) / 2
    for lob, i, w in pts:
        d = w - c
        lob.data.points[i].co_deform = lob.matrix_world.inverted_safe() @ (c + Vector([d[a] * k[a] for a in range(3)]))
    for lob, _ids in hits:
        lob.data.update_tag()
    _shim._view_layer()
    return None


def _chain_intercept():
    """Run before the shim's getAttr / setAttr / move joint and constraint handling (cmds_rig.intercept)."""
    from . import cmds_rig
    for command, mine in (("getAttr", _get), ("setAttr", _set), ("move", _move), ("scale", _scale)):
        old = cmds_rig._INTERCEPT.get(command)
        if getattr(old, "_deform_ops", False):
            continue

        def handler(fn, args, kwargs, _mine=mine, _old=old):
            r = _mine(fn, args, kwargs)
            if r is not cmds_rig.PASS or _old is None:
                return r
            return _old(fn, args, kwargs)
        handler._deform_ops = True
        cmds_rig._INTERCEPT[command] = handler


_chain_intercept()


def _key_constraint_weights(names, kwargs):
    """``setKeyframe <constraint> -at <target>W0 -t 1 -v 1`` (or ``<constraint>.<target>W0``): a key on the node's
    target weight — the kit's weight property (a multi-target group's, or a one-target constraint's own weight,
    operators/constrain_multi.ensure_single_weight). Returns the number of keys set."""
    from ..operators import constrain_multi
    from .cmds_rig_common import find_node, _aliases, _cons, weight_prop
    f = _Flags("setKeyframe", kwargs)
    attrs = f.get("attribute", "at")
    t = f.get("time", "t")
    v = f.get("value", "v")
    f.get("breakdown", "bd")
    f.get("inTangentType", "itt")
    f.get("outTangentType", "ott")
    f.done()
    scene = bpy.context.scene
    frames = t if isinstance(t, (list, tuple)) else [scene.frame_current if t is None else t]
    count = 0
    for n in names:
        node, _dot, plug = n.partition(".")
        owner, _node, entry = find_node(node)
        aliases = _aliases(owner, entry)
        want = [plug] if plug else ([attrs] if isinstance(attrs, str) else list(attrs or aliases))
        for a in want:
            if a not in aliases:
                raise RuntimeError(f"setKeyframe: No attribute '{node}.{a}'")
            prop = weight_prop(owner, entry, a)
            if prop is None:
                cons = _cons(owner, entry)
                prop = constrain_multi.ensure_single_weight(cons[aliases.index(a)], owner) if cons else None
            if prop is None:
                raise RuntimeError(f"setKeyframe: '{node}.{a}' can't be keyed in Maya Workflow Kit")
            if v is not None:
                owner[prop] = max(0.0, float(v))
            for fr in frames:
                owner.keyframe_insert(data_path=f'["{bpy.utils.escape_identifier(prop)}"]', frame=float(fr))
                count += 1
    scene.frame_set(scene.frame_current)
    return count


def _set_keyframe_wrapper(old):
    """``setKeyframe blendShape1 -at smile -t 1 -v 0``: a key on the target's weight (its key block value)."""
    def setKeyframe(*args, **kwargs):
        names = [str(n) for n in _flatten(args)]
        attr = kwargs.get("attribute", kwargs.get("at"))
        plugs = [n.split(".", 1) for n in names if "." in n]
        if names and len(plugs) == len(names) and all(p[0] in bpy.data.shape_keys for p in plugs) \
                and attr is None:
            # ``setKeyframe face_bs.smile -t 1 -v 0``: the target weight alias as a plug
            count = 0
            for node, a in plugs:
                kw = dict(kwargs)
                kw["attribute"] = a
                count += setKeyframe(node, **kw)
            return count
        if names and all(n in bpy.data.shape_keys for n in names) and names:
            f = _Flags("setKeyframe", kwargs)
            attrs = f.get("attribute", "at")
            t = f.get("time", "t")
            v = f.get("value", "v")
            f.get("breakdown", "bd")
            f.get("inTangentType", "itt")
            f.get("outTangentType", "ott")
            f.done()
            scene = bpy.context.scene
            frame = float(scene.frame_current if t is None else (t[0] if isinstance(t, (list, tuple)) else t))
            count = 0
            for n in names:
                key = bpy.data.shape_keys[n]
                blocks = _targets_of(key)
                want = [attrs] if isinstance(attrs, str) else list(attrs or [kb.name for kb in blocks])
                for a in want:
                    _k, kb = _bs_block(n, a)
                    if kb is None:
                        raise RuntimeError(f"setKeyframe: no attribute {n}.{a}")
                    if v is not None:
                        kb.value = float(v)
                    kb.keyframe_insert("value", frame=frame)
                    count += 1
            scene.frame_set(scene.frame_current)
            return count
        from .cmds_rig_common import find_node
        if names and all(find_node(n.split(".", 1)[0]) is not None for n in names):
            return _key_constraint_weights(names, kwargs)
        del attr
        return old(*args, **kwargs)
    setKeyframe.__name__ = "setKeyframe"
    setKeyframe.__doc__ = old.__doc__
    setKeyframe.__wrapped__ = old
    return setKeyframe


__all__ = ["skinCluster", "skinPercent", "copySkinWeights", "cluster", "percent", "nonLinear", "lattice",
           "blendShape", "ikHandle", "poleVectorConstraint", "aimConstraint"]
