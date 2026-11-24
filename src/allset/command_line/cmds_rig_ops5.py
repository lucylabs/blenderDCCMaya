# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: rig follow-ups of parity batch 10.

- setAttr on a joint's translate / rotate / scale (and X / Y / Z) and jointOrient: the joint's pose (rotate is
  read after its jointOrient, like getAttr), the joints below keep their local matrices like Maya's children.
- makeIdentity -apply -r on joints (Modify > Freeze Transformations): the rotation goes into the jointOrient, the
  joints stay where they are (the pose becomes the bones' rest; Maya leaves a joint's translate and scale).
- keyframe -q on joints (``-name`` gives joint_rotateX ...) and on blendShape target weights (-tc / -vc / -kc /
  -name), and ls -type character / ls -sl with picked character set nodes. These are reached through
  cmds_rig.intercept.
- Commands: aliasAttr (blendShape target aliases, constraint weight aliases), blendShape -flipTarget /
  -mirrorTarget (wraps cmds_deform_ops.blendShape), sculptTarget -regenerate (Rebuild Target), cluster / lattice
  -e -prune (Prune Membership; wrap cmds_deform_ops).
"""

import math

import bpy

from . import cmds_shim as _shim
from .cmds_rig_common import JOINT_ORIENT, find_joint, joint_local, matrix_to_maya, maya_euler

_CHANNEL = {"t": "translate", "r": "rotate", "s": "scale", "jo": "jointOrient"}
for _b in list(_CHANNEL.values()):
    _CHANNEL[_b] = _b
for _short, _b in list(_CHANNEL.items()):
    for _i, _a in enumerate("XYZ"):
        _CHANNEL[_b + _a] = _b
        _CHANNEL[_short + _a.lower()] = _b
del _short, _b, _i, _a


def _axis(name):
    return "XYZ".index(name[-1].upper()) if name not in _CHANNEL.values() and name not in ("t", "r", "s", "jo") \
        else None


def _below(bone):
    """``bone``'s descendants, parents first."""
    return sorted(bone.children_recursive, key=lambda b: len(b.parent_recursive))


def set_joint_channel(arm, bone, name, values):
    """setAttr of a joint's transform channel; False when ``name`` isn't one."""
    from . import cmds_components as comp
    base = _CHANNEL.get(name)
    if base is None or not values:
        return False
    axis = _axis(name)
    if axis is None and len(values) != 3:
        raise RuntimeError(f"setAttr: '{bone.name}.{name}' needs three values")
    _shim._view_layer()
    cur = list(_shim.getAttr(f"{bone.name}.{base}")[0])
    if axis is None:
        cur = [float(v) for v in values]
    else:
        cur[axis] = float(values[0])
    kids = [(b.name, joint_local(arm, b)) for b in _below(bone)]
    if base == "rotate":
        comp.rotate_joints([(arm, bone)], cur, False)
    elif base == "scale":
        comp.scale_joints([(arm, bone)], cur, False)
    elif base == "translate":
        bone = comp._free_connected(arm, bone)
        local = joint_local(arm, bone)
        local.translation = _shim.from_maya([_shim._to_bu(x) for x in cur])
        comp._set_joint_local(arm, bone, local)
    else:                                       # jointOrient: the rotate channels stay, the joint turns
        rot = list(_shim.getAttr(f"{bone.name}.rotate")[0])
        bone[JOINT_ORIENT] = tuple(math.radians(x) for x in cur)
        comp.rotate_joints([(arm, bone)], rot, False)
    for n, m in kids:                           # Maya: the children keep their translate / rotate / scale
        comp._set_joint_local(arm, arm.data.bones[n], m)
    _shim._view_layer()
    return True


def freeze_joints(names, rotate):
    """makeIdentity -apply on joints ``names`` and the joints below them: with ``rotate`` the rotation goes into the
    jointOrient (rotate 0 0 0, world matrices unchanged): the pose becomes the bones' rest and each joint's local
    rotation its jointOrient (the shim's joint model, cmds_rig_common.joint_world). Returns the names that weren't
    joints."""
    from ..operators.joint_common import _InEditMode
    rest, hits = [], []
    for n in names:
        hit = find_joint(n) if bpy.data.objects.get(str(n).rsplit("|", 1)[-1]) is None else None
        if hit is None:
            rest.append(n)
        else:
            hits.append(hit)
    if not rotate or not hits:
        return rest
    _shim._view_layer()
    vl = bpy.context.view_layer
    done = set()
    for arm, bone in hits:
        chain = [b.name for b in [bone, *_below(bone)] if (arm.name, b.name) not in done]
        done |= {(arm.name, n) for n in chain}
        bones = arm.data.bones
        orients = {n: tuple(maya_euler(matrix_to_maya(joint_local(arm, bones[n])).to_3x3().normalized()))
                   for n in chain}
        poses = {n: arm.pose.bones[n].matrix.copy() for n in chain}
        prev = vl.objects.active
        if prev is not None and prev is not arm and prev.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        vl.objects.active = arm
        try:
            with _InEditMode(arm) as ebs:
                for n in chain:                     # parents first: a connected head follows its parent's tail
                    eb = ebs[n]
                    length = eb.length
                    t, q, _s = poses[n].decompose()
                    m = q.to_matrix().to_4x4()
                    m.translation = t
                    eb.matrix = m
                    eb.length = length
        finally:
            vl.objects.active = prev if prev is not None else arm
        for n in chain:
            pb = arm.pose.bones[n]
            pb.location = (0.0, 0.0, 0.0)
            pb.rotation_quaternion = (1.0, 0.0, 0.0, 0.0)
            pb.rotation_euler = (0.0, 0.0, 0.0)
            pb.rotation_axis_angle = (0.0, 0.0, 1.0, 0.0)
            bones[n][JOINT_ORIENT] = orients[n]
    _shim._view_layer()
    return rest


# --- keyframe -q on joints -------------------------------------------------------------------------------------------

_BONE_CHANNEL = {"location": "translate", "rotation_euler": "rotate", "rotation_quaternion": "rotate",
                 "rotation_axis_angle": "rotate", "scale": "scale"}


def _joint_curves(arm, bone):
    """{Maya channel base: [key times]} of a joint's keyed pose channels."""
    from .. import compat
    out = {}
    head = f'pose.bones["{bone.name}"].'
    for fc in compat.id_fcurves(arm):
        dp = fc.data_path
        if not dp.startswith(head):
            continue
        base = _BONE_CHANNEL.get(dp[len(head):])
        if base is not None:
            out.setdefault(base, set()).update(kp.co.x for kp in fc.keyframe_points)
    return out


def joint_keyframe(fn, args, kwargs):
    """``keyframe -q -name`` / ``keyframe -q [-tc]`` on joints (their pose bone F-curves: Maya's joint_rotateX ...
    curves); anything else goes on to the shim's keyframe."""
    from .cmds_rig import PASS, _is_joint, _flag
    names = [n for n in _flatten_names(args)]
    if not names or not all(_is_joint(n) for n in names) or not _flag(kwargs, "query", "q", False):
        return PASS
    if any(k in kwargs for k in ("attribute", "at", "valueChange", "vc", "keyframeCount", "kc", "eval", "ev",
                                 "time", "t", "index", "in", "selected", "sl")):
        return PASS
    want_name = _flag(kwargs, "name", "n", False)
    out = []
    for n in names:
        arm, bone = find_joint(n)
        curves = _joint_curves(arm, bone)
        for base in ("translate", "rotate", "scale"):
            if base not in curves:
                continue
            if want_name:
                out += [f"{bone.name}_{base}{a}" for a in "XYZ"]
            else:
                out += sorted(curves[base]) * 3
    if want_name:
        return out or None
    return out or None


def _flatten_names(args):
    from .cmds_shim import _flatten
    return [str(a) for a in _flatten(args) if isinstance(a, str)]


# --- ls: character set nodes -----------------------------------------------------------------------------------------

def ls_characters(fn, kwargs, sl, names):
    """``ls -type character`` (the kit's character sets, creation order) and ``ls -sl`` while character set nodes
    are picked and no object is selected (Maya's one selection); PASS otherwise."""
    from .cmds_rig import PASS, _flag
    from ..operators import character_sets as cs
    context = bpy.context
    scene = context.scene
    typ = _flag(kwargs, "type", "typ")
    picked = [ks.bl_label for ks in cs.picked(context)]
    if typ is None:
        return picked if picked else PASS
    out = [ks.bl_label for ks in cs.characters(scene)]
    if names:
        out = [n for n in out if n in names]
    if sl:
        out = [n for n in out if n in picked]
    return out


# --- keyframe -q on blendShape nodes ----------------------------------------------------------------------------------

def blend_shape_keyframe(fn, args, kwargs):
    """``keyframe bs1 -at tgt -q -tc / -vc / -kc / -name``: the target weight's key block F-curve; PASS when the
    node isn't a kit blendShape."""
    from .cmds_rig import PASS, _flag
    from .cmds_deform_ops import _bs_block, _targets_of
    from .. import compat
    names = _flatten_names(args)
    if not names or not _flag(kwargs, "query", "q", False):
        return PASS
    nodes = []
    for n in names:
        node, _dot, a = n.partition(".")
        key, _kb = _bs_block(node, "weight[0]")
        if key is None:
            return PASS
        nodes.append((node, key, a or None))
    at = _flag(kwargs, "attribute", "at")
    out = []
    for node, key, a in nodes:
        want = [a] if a else ([at] if isinstance(at, str) else list(at or [kb.name for kb in _targets_of(key)]))
        for w in want:
            _k, kb = _bs_block(node, w)
            if kb is None:
                continue
            path = f'key_blocks["{kb.name}"].value'
            fc = next((c for c in compat.id_fcurves(key) if c.data_path == path), None)
            if fc is None:
                continue
            pts = sorted(fc.keyframe_points, key=lambda k: k.co.x)
            if _flag(kwargs, "name", "n", False):
                out.append(f"{node}_{kb.name}")
            elif _flag(kwargs, "keyframeCount", "kc", False):
                out.append(len(pts))
            elif _flag(kwargs, "valueChange", "vc", False):
                out += [kp.co.y for kp in pts]
            else:
                out += [kp.co.x for kp in pts]
    if _flag(kwargs, "keyframeCount", "kc", False):
        return sum(out)
    return out or None


# --- aliasAttr --------------------------------------------------------------------------------------------------------

def aliasAttr(*args, **kwargs):
    """``aliasAttr bs1 -q``: a blendShape's target weight aliases, [alias, 'weight[i]', ...] (Maya's list; None
    without targets). ``aliasAttr newName bs1.weight[0]`` / ``aliasAttr -e newName bs1.oldAlias`` renames a target
    (its key block, which is the kit's alias); ``-rm`` isn't supported (a kit target always has a name)."""
    from .cmds_shim import _Flags
    from .cmds_deform_ops import _bs_block, _targets_of
    f = _Flags("aliasAttr", kwargs)
    query = f.get("query", "q", False)
    f.get("edit", "e", False)
    remove = f.get("remove", "rm", False)
    f.done()
    names = _flatten_names(args)
    if query:
        if len(names) != 1:
            raise RuntimeError("aliasAttr: name one node to query")
        node = names[0].split(".", 1)[0]
        key, _kb = _bs_block(node, "weight[0]")
        if key is None:
            from .cmds_rig_common import find_node, _aliases
            hit = find_node(node)
            if hit is None:
                return None
            owner, _n, entry = hit
            al = _aliases(owner, entry)
            return [x for i, a in enumerate(al) for x in (a, f"w{i}")] or None
        out = []
        for i, kb in enumerate(_targets_of(key)):
            out += [kb.name, f"weight[{i}]"]
        return out or None
    if remove:
        raise RuntimeError("aliasAttr: -remove is not supported in Maya Workflow Kit (a target keeps its name)")
    if len(names) != 2:
        raise RuntimeError("aliasAttr: give the new alias, then the attribute")
    new, plug = names
    node, _dot, attr = plug.partition(".")
    _key, kb = _bs_block(node, attr)
    if kb is None:
        raise RuntimeError(f"aliasAttr: '{plug}' is not a blendShape target weight in Maya Workflow Kit")
    kb.name = new
    _shim._view_layer()
    return None


# --- blendShape -flipTarget / -mirrorTarget ---------------------------------------------------------------------------

_SYM_AXIS = {"x": 0, "y": 2, "z": 1}          # Maya object axes -> Blender's (Y-up display: Maya Y = Blender Z)
_base_blend_shape = None


def _pairs(v):
    if isinstance(v, (list, tuple)) and len(v) == 2 and not isinstance(v[0], (list, tuple)):
        return [tuple(v)]
    return [tuple(p) for p in (v or ())]


def _target_block(key, t, item):
    """Key block index of target ``t``'s input item (6000 = the target at weight 1, 5000 + 1000 w an in-between);
    None when the target has no such item (Maya then leaves it alone)."""
    from ..operators import blend_shapes_227 as bs
    from .cmds_deform_ops import _targets_of
    blocks = _targets_of(key)
    if not 0 <= int(t) < len(blocks):
        return None
    kb = blocks[int(t)]
    item = int(item)
    if item == 6000:
        return key.key_blocks.find(kb.name)
    w = (item - 5000) / 1000.0
    if not any(abs(iw - w) < 1e-6 for iw, _n in bs.inbetweens(key).get(kb.name, ())):
        return None
    i = key.key_blocks.find(bs.ib_name(kb.name, w))
    return i if i >= 0 else None


def blendShape(*args, **kwargs):
    """``blendShape bs -e -flipTarget [(target, item)] / -mirrorTarget [(target, item)] -symmetryAxis x
    -symmetrySpace 1 [-mirrorDirection 0]`` = Shape Editor > Shapes > Flip / Mirror Target (ui/shape_editor.flip /
    mirror; item 6000 is the target, 5000 + 1000 w an in-between, an item the target lacks is left alone like Maya);
    mirrorDirection 0 = +axis -> -axis. Everything else goes on to cmds_deform_ops.blendShape."""
    flip = kwargs.get("flipTarget", kwargs.get("ft"))
    mirror = kwargs.get("mirrorTarget", kwargs.get("mt"))
    if flip is None and mirror is None:
        return _base_blend_shape(*args, **kwargs)
    from .cmds_shim import _Flags
    from .cmds_deform_ops import _shape_key
    from ..ui import shape_editor
    f = _Flags("blendShape", kwargs)
    f.get("edit", "e", False)
    f.get("flipTarget", "ft")
    f.get("mirrorTarget", "mt")
    axis = str(f.get("symmetryAxis", "sa", "x")).lower()
    space = int(f.get("symmetrySpace", "ss", 1))
    direction = int(f.get("mirrorDirection", "md", 0))
    f.done()
    if axis not in _SYM_AXIS:
        raise RuntimeError(f"blendShape: invalid -symmetryAxis '{axis}' (x, y or z)")
    if space != 1:
        raise RuntimeError("blendShape: only -symmetrySpace 1 (object space) is supported in Maya Workflow Kit")
    names = _flatten_names(args)
    if not names:
        raise RuntimeError("blendShape: name the blendShape node")
    _base, key = _shape_key(names[0])
    ax = _SYM_AXIS[axis]
    for t, item in _pairs(flip):
        i = _target_block(key, t, item)
        if i is not None:
            shape_editor.flip(key, i, ax)
    for t, item in _pairs(mirror):
        i = _target_block(key, t, item)
        if i is not None:
            shape_editor.mirror(key, i, ax, 'POSITIVE' if direction == 0 else 'NEGATIVE')
    _shim._view_layer()
    return None


# --- sculptTarget -----------------------------------------------------------------------------------------------------

def sculptTarget(*args, **kwargs):
    """``sculptTarget bs -e -regenerate -target i`` = Shape Editor > Shapes > Rebuild Target (ui/shape_editor.
    rebuild_target: a mesh of the target where the base is); returns [its name] (nothing when its mesh exists)."""
    from .cmds_shim import _Flags
    from .cmds_deform_ops import _shape_key, _targets_of
    from ..ui import shape_editor
    f = _Flags("sculptTarget", kwargs)
    f.get("edit", "e", False)
    regen = f.get("regenerate", "r", False)
    target = f.get("target", "t")
    f.get("inbetweenWeight", "ibw")
    f.done()
    if not regen:
        raise RuntimeError("sculptTarget: only -regenerate is supported in Maya Workflow Kit")
    names = _flatten_names(args)
    if not names or target is None:
        raise RuntimeError("sculptTarget: name the blendShape node and -target")
    _base, key = _shape_key(names[0])
    blocks = _targets_of(key)
    if not 0 <= int(target) < len(blocks):
        raise RuntimeError(f"sculptTarget: {names[0]} has no target {target}")
    new = shape_editor.rebuild_target(bpy.context, key, key.key_blocks.find(blocks[int(target)].name))
    _shim._view_layer()
    return [new.name] if new is not None else []

# --- cluster / lattice -e -pr (Deform > Prune Membership) -------------------------------------------------------------

_base_deformers = {}


def _prune_node(command, node):
    """Points of deformer ``node`` with weight 0 leave its weight group (operators/deform_edit.prune's rule: they
    don't move, so the shape stays). Returns the number pruned."""
    from ..operators import deformers
    n, found = 0, False
    for ob in bpy.context.scene.objects:
        md = ob.modifiers.get(node) if ob.type == 'MESH' else None
        if md is None:
            continue
        found = True
        vg = ob.vertex_groups.get(deformers.weight_group(md) or "")
        if vg is None:
            continue
        drop = [v.index for v in ob.data.vertices for g in v.groups if g.group == vg.index and g.weight <= 1e-6]
        if drop:
            vg.remove(drop)
            n += len(drop)
    if not found:
        raise RuntimeError(f"{command}: No {command} node named {node}")
    return n


def _prune_wrapper(command):
    def wrapped(*args, **kwargs):
        edit = kwargs.get("edit", kwargs.get("e"))
        prune = kwargs.get("prune", kwargs.get("pr"))
        if not (edit and prune):
            return _base_deformers[command](*args, **kwargs)
        from .cmds_shim import _Flags
        f = _Flags(command, kwargs)
        f.get("edit", "e")
        f.get("prune", "pr")
        f.done()
        names = _flatten_names(args)
        if not names:
            raise RuntimeError(f"{command}: name the {command} node")
        for n in names:
            _prune_node(command, n)
        _shim._view_layer()
        return None
    wrapped.__name__ = command
    return wrapped


cluster = _prune_wrapper("cluster")
lattice = _prune_wrapper("lattice")


def _extend_shim():
    """Wrap the commands registered before this module (cmds_deform_ops)."""
    global _base_blend_shape
    if _base_blend_shape is None:
        _base_blend_shape = _shim.blendShape
    for name in ("cluster", "lattice"):
        _base_deformers.setdefault(name, getattr(_shim, name))


__all__ = ["aliasAttr", "blendShape", "sculptTarget", "cluster", "lattice"]
