# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 5:

- imagePlane = Create > Free Image Plane: an image empty facing the front view, 10 x 10 units (-n / -w / -h /
  -fileName; -q / -e of -width / -height / -fileName); returns [imagePlaneN, imagePlaneShapeN]. The shape's
  attributes (width, height, imageName, alphaGain, displayMode) are in cmds_shape_attrs.py. An image plane attached to
  a camera (-camera) is View > Image Plane in the panel. SelectAllImagePlanes selects them as their shapes.
- blendShape on the base alone (Shape Editor > Create Blend Shape: a blendShape with no targets, ``-n``); everything
  else goes on to the kit's blendShape. Runtime commands CreateBlendShape (the Shape Editor's Create > Blend Shape
  Deformer: blendShape on the selection, targets first, the base last) and AddSelectionAsTargetShape (the blendShape
  picked in the Shape Editor takes the other selected meshes as targets; with none picked Maya only warns).
- transferShadingSets / TransferShadingSets = Mesh > Transfer Shading Sets (operators/mesh_maya.py): the first mesh's
  shading per face onto the others. ``sets -q`` on a shading group lists a mesh shaded per face as its faces
  (``dst.f[0:399]``), like Maya.
- toggle -localAxis and getAttr / setAttr displayLocalAxis on joints: kept per joint; Blender draws a skeleton's bone
  axes all or none, so they show while any of its joints has the display on.
- getAttr / setAttr of a blendShape's weight[i] that no target has yet: kept on the blendShape, like Maya.
- getAttr / setAttr displayLocalAxis of objects (Object > Viewport Display > Axes), renderable of Maya's startup
  cameras when they have no Blender object (kept on the scene; persp on, top / front / side off).

Loaded by cmds_shim.py (``__all__`` are new commands, ``_extend_shim`` keeps the commands it wraps)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_BASE = {}
LOCAL_AXIS = "allset_display_local_axis"     # a joint's (bone's) displayLocalAxis


# --- imagePlane -----------------------------------------------------------------------------------------------------

def _plane(name):
    ob = _shim._object(name)
    if not _shim.is_image_plane(ob):
        raise RuntimeError(f"imagePlane: {name} is not an image plane")
    return ob


def imagePlane(*args, **kwargs):
    """``imagePlane`` = Create > Free Image Plane; ``-q`` / ``-e`` with -width / -height / -fileName."""
    from . import cmds_shape_attrs as attrs
    f = _Flags("imagePlane", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    name = f.get("name", "n")
    width = f.get("width", "w")
    height = f.get("height", "h")
    path = f.get("fileName", "fn")
    camera = f.get("camera", "c")
    f.get("maintainRatio", "mr")
    f.get("showInAllViews", "sia")
    f.get("lookThrough", "lt")
    f.done()
    names = [str(n) for n in _flatten(args)]
    if query or edit:
        if not names:
            raise RuntimeError("imagePlane: name the image plane")
        ob = _plane(names[0])
        if query:
            if width is not None:
                return attrs.get(ob, "width")
            if height is not None:
                return attrs.get(ob, "height")
            if path is not None:
                return attrs.get(ob, "imageName")
            if camera is not None:
                return ob.parent.name if ob.parent is not None and ob.parent.type == 'CAMERA' else None
            raise RuntimeError("imagePlane -q: give -width, -height, -fileName or -camera")
        if path is not None:
            attrs.set_image(ob, path)
        if width is not None:
            attrs.set_(ob, "width", [width])
        if height is not None:
            attrs.set_(ob, "height", [height])
        return None
    if camera:
        raise RuntimeError("imagePlane: -camera is not supported by the kit's commands (use the panel's Image Plane "
                           "button or View > Image Plane)")
    from ..operators import create, global_keys4
    context = bpy.context
    ob = create.create(context, 'IMAGE_PLANE', create._maya_naming(context))
    create.mark_rest(ob, 'IMAGE_PLANE')      # facing the front view is Maya's rotate 0
    if name:
        _shim.set_name(ob, str(name))
    if path:
        attrs.set_image(ob, path)
    if width is not None:
        attrs.set_(ob, "width", [width])
    if height is not None:
        attrs.set_(ob, "height", [height])
    if not global_keys4.image_planes_drawn(context.scene, exclude=ob):     # Show > Image Planes is off
        for flag in global_keys4.IMAGE_FLAGS:
            setattr(ob, flag, False)
    _shim._select_only([ob])
    return [ob.name, _shim.shape_of(ob)]


def SelectAllImagePlanes(*args, **kwargs):
    """Select > All by Type > Image Planes: every image plane, selected as its shape (Maya lists imagePlaneShape1)."""
    from . import cmds_select_ops
    _Flags("SelectAllImagePlanes", kwargs).done()
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    planes = [o for o in bpy.context.view_layer.objects if _shim.is_image_plane(o) and o.visible_get()]
    _shim._select_only(planes)
    cmds_select_ops._remember(planes, shape_only=planes)
    return None


# --- blendShape -----------------------------------------------------------------------------------------------------

def _empty_blend_shape(ob, kwargs):
    """A blendShape with no targets on ``ob`` (Maya ``blendShape base``): its Basis key; returns [node]."""
    from ..operators import naming
    from ..ui import shape_editor
    f = _Flags("blendShape", kwargs)
    name = f.get("name", "n")
    for long, short in (("origin", "o"), ("frontOfChain", "foc"), ("before", "bf"), ("after", "af"),
                        ("split", "sp"), ("parallel", "par"), ("topologyCheck", "tc"), ("automatic", "at"),
                        ("deformerTools", "dt")):
        f.get(long, short)
    f.done()
    if ob.type != 'MESH':
        raise RuntimeError("blendShape: polygon meshes only in Maya Workflow Kit")
    if ob.data.shape_keys is not None:
        raise RuntimeError(f"blendShape: {ob.name} already has a blendShape ({ob.data.shape_keys.name}): Blender "
                           "keeps one per mesh")
    if name and str(name) in bpy.data.shape_keys:
        raise RuntimeError(f"blendShape: {name} already exists")
    with shape_editor._object_mode(ob):
        ob.shape_key_add(name="Basis", from_mix=False)
    key = ob.data.shape_keys
    taken = {k.name for k in bpy.data.shape_keys if k != key}
    key.name = str(name) if name else f"blendShape{naming.next_number('blendShape', taken)}"
    return [key.name]


def blendShape(*args, **kwargs):
    """``blendShape base`` (one mesh, nothing to query or edit): a blendShape with no targets yet; the rest is the
    kit's blendShape (targets first, the base last)."""
    if not any(k in kwargs for k in ("query", "q", "edit", "e")):
        names = list(_flatten(args))
        obs = [_shim._object(n) for n in names] if names else _shim._selection()
        if len(obs) == 1:
            return _empty_blend_shape(obs[0], kwargs)
    return _BASE["blendShape"](*args, **kwargs)


def CreateBlendShape(*args, **kwargs):
    """Shape Editor > Create > Blend Shape Deformer (and Deform > Blend Shape) on the selection: the targets, then the
    base last; the base alone gets a blendShape with no targets."""
    _Flags("CreateBlendShape", kwargs).done()
    if not _shim._selection():
        raise RuntimeError("CreateBlendShape: select the target shapes, then the base mesh last")
    return blendShape()


def AddSelectionAsTargetShape(*args, **kwargs):
    """Shape Editor > Create > Add Selection as Target: the blendShape picked in the Shape Editor takes the other
    selected meshes as targets (weight 0). Nothing picked there: Maya's warning, nothing done."""
    from ..ui import shape_editor
    _Flags("AddSelectionAsTargetShape", kwargs).done()
    key, _index = shape_editor.current(bpy.context)
    if key is None or shape_editor.owner(key) is None:
        print("# Warning: AddSelectionAsTargetShape: select a blendShape node in the Shape Editor")
        return None
    r = bpy.ops.allset.shape_add_selection('EXEC_DEFAULT')
    if 'FINISHED' not in r:
        raise RuntimeError("AddSelectionAsTargetShape: select the target meshes")
    _shim._view_layer()
    return None


# --- transferShadingSets --------------------------------------------------------------------------------------------

def transferShadingSets(*args, **kwargs):
    """``transferShadingSets source target...`` (or the selection) = Mesh > Transfer Shading Sets; -sampleSpace 0
    world (default) / 1 local, -searchMethod is the closest point."""
    from ..operators import mesh_maya
    f = _Flags("transferShadingSets", kwargs)
    space = int(f.get("sampleSpace", "spa", 0))
    f.get("searchMethod", "sm")
    f.done()
    names = list(_flatten(args))
    obs = [_shim._object(n) for n in names] if names else _shim._selection()
    meshes = [o for o in obs if o.type == 'MESH']
    if len(meshes) < 2:
        raise RuntimeError("transferShadingSets: select the source mesh, then the meshes to shade")
    if space not in (0, 1):
        raise RuntimeError(f"transferShadingSets: -sampleSpace {space} is not supported (0 world, 1 local)")
    mesh_maya.transfer_shading_sets(bpy.context, meshes[0], meshes[1:], world=space == 0)
    _shim._view_layer()
    return None


def TransferShadingSets(*args, **kwargs):
    """Mesh > Transfer Shading Sets (default options) on the selection: the first mesh's shading onto the others."""
    _Flags("TransferShadingSets", kwargs).done()
    return transferShadingSets()


def _group_material(name):
    from .cmds_nodes import _node
    from .cmds_uv_ops import _groups, _material_of_group
    found = _node(name)
    if name in _groups() or (found is not None and found.kind == 'SG'):
        return _material_of_group(name)
    return None


def sets(*args, **kwargs):
    """``sets -q`` on a shading group: a mesh shaded per face (Transfer Shading Sets, several materials) is listed as
    its faces with that material, like Maya; everything else is the kit's sets."""
    result = _BASE["sets"](*args, **kwargs)
    names = list(_flatten(args))
    if not (kwargs.get("query") or kwargs.get("q")) or len(names) != 1 or not result:
        return result
    mat = _group_material(str(names[0]))
    if mat is None:
        return result
    from ..operators import mesh_maya
    from .cmds_poly import compact_components
    out = []
    for n in result:
        try:
            ob = _shim._object(n)
        except (ValueError, RuntimeError):
            ob = None
        used = {s.material for s in ob.material_slots} if ob is not None and ob.type == 'MESH' else set()
        if ob is None or ob.type != 'MESH' or not (ob.get(mesh_maya.SG_FACES) or len(used) > 1):
            out.append(n)
            continue
        slots = [s.material for s in ob.material_slots]
        ids = [p.index for p in ob.data.polygons if p.material_index < len(slots) and slots[p.material_index] is mat]
        out += compact_components(ob.name, "f", ids)
    return out


# --- displayLocalAxis on joints ---------------------------------------------------------------------------------

def _set_local_axis(arm, bone, on):
    bone[LOCAL_AXIS] = bool(on)
    arm.data.show_axes = any(b.get(LOCAL_AXIS) for b in arm.data.bones)


def toggle(*args, **kwargs):
    """``toggle -localAxis`` with joints among the names: each joint's displayLocalAxis (the skeleton shows its
    joints' axes while any is on); the other names go on to the kit's toggle."""
    from .cmds_rig import _is_joint
    from .cmds_rig_common import find_joint
    names = [str(n) for n in _flatten(args)]
    joints = [n for n in names if _is_joint(n)]
    if not joints or not (kwargs.get("localAxis") or kwargs.get("la")):
        return _BASE["toggle"](*args, **kwargs)
    others = [n for n in names if n not in joints]
    state = kwargs.get("state", kwargs.get("st"))
    if kwargs.get("query") or kwargs.get("q"):
        if names[0] in joints:
            return bool(find_joint(names[0])[1].get(LOCAL_AXIS, False))
        return _BASE["toggle"](names[0], **kwargs)
    if others:
        _BASE["toggle"](*others, **kwargs)
    for n in joints:
        arm, bone = find_joint(n)
        _set_local_axis(arm, bone, (not bone.get(LOCAL_AXIS, False)) if state is None else bool(state))
    return None


def _local_axis_attr(args):
    """(skeleton, bone) or (object, None) of a ``node.displayLocalAxis`` plug, else None."""
    from .cmds_rig import _is_joint
    from .cmds_rig_common import find_joint
    attr = str(args[0]) if args else ""
    node, _dot, name = attr.partition(".")
    if name not in ("displayLocalAxis", "dla"):
        return None
    if _is_joint(node):
        return find_joint(node)
    try:
        return _shim._object(node), None
    except (ValueError, RuntimeError):
        return None


def _local_axis(hit):
    ob, bone = hit
    return bool(bone.get(LOCAL_AXIS, False)) if bone is not None else bool(ob.show_axis)


# --- renderable on Maya's startup cameras ---------------------------------------------------------------------------
# persp / top / front / side without a Blender object (the kit draws them as Outliner rows): their renderable flag
# (Render Settings' Renderable Camera; Maya: persp on, the orthographic ones off) is kept on the scene.
STARTUP_RENDERABLE = "allset_startup_renderable"


def _startup_camera(args):
    node, _dot, name = (str(args[0]) if args else "").partition(".")
    node = node.rsplit("|", 1)[-1]
    cam = node[:-len("Shape")] if node.endswith("Shape") else node
    if name not in ("renderable", "rnd") or cam not in _shim.DEFAULT_CAMERAS or bpy.data.objects.get(cam):
        return None
    return cam


def _startup_renderable(cam):
    flags = bpy.context.scene.get(STARTUP_RENDERABLE) or {}
    return bool(flags.get(cam, cam == "persp"))


# --- a blendShape's weight[i] without a target -------------------------------------------------------------------
# Maya keeps a weight set on an index no target has yet (``setAttr bs1.weight[0] 0.5`` on a blendShape made on the
# base alone); the kit keeps it on the blendShape (Key).
SPARE_WEIGHT = "allset_spare_weight_"


def _spare_weight(args):
    """(Key, index) when ``args[0]`` is ``bs.weight[i]`` / ``bs.w[i]`` past the blendShape's targets, else None."""
    import re
    from .cmds_deform_ops import _bs_block
    node, _dot, name = (str(args[0]) if args else "").partition(".")
    m = re.match(r"^(?:weight|w)\[(\d+)\]$", name)
    if m is None:
        return None
    key, kb = _bs_block(node, name)
    return (key, int(m.group(1))) if key is not None and kb is None else None


def _get(fn, args, kwargs):
    from . import cmds_rig
    spare = _spare_weight(args)
    if spare is not None:
        return float(spare[0].get(f"{SPARE_WEIGHT}{spare[1]}", 0.0))
    cam = _startup_camera(args)
    if cam is not None:
        return _startup_renderable(cam)
    hit = _local_axis_attr(args)
    if hit is None:
        return cmds_rig.PASS
    if kwargs.get("type") or kwargs.get("typ"):
        return "bool"
    return _local_axis(hit)


def _set(fn, args, kwargs):
    from . import cmds_rig
    spare = _spare_weight(args)
    if spare is not None:
        values = list(_flatten(args[1:]))
        if len(values) != 1:
            raise ValueError(f"setAttr {args[0]}: expected 1 value, got {len(values)}")
        spare[0][f"{SPARE_WEIGHT}{spare[1]}"] = float(values[0])
        return None
    cam = _startup_camera(args)
    hit = _local_axis_attr(args) if cam is None else None
    if cam is None and hit is None:
        return cmds_rig.PASS
    values = list(_flatten(args[1:]))
    if len(values) != 1:
        raise ValueError(f"setAttr {args[0]}: expected 1 value, got {len(values)}")
    if cam is not None:
        scene = bpy.context.scene
        flags = dict(scene.get(STARTUP_RENDERABLE) or {})
        flags[cam] = bool(values[0])
        scene[STARTUP_RENDERABLE] = flags
    elif hit[1] is None:
        hit[0].show_axis = bool(values[0])
    else:
        _set_local_axis(hit[0], hit[1], bool(values[0]))
    return None


def _chain_intercept():
    """Run before the joint / constraint handling of getAttr / setAttr (cmds_rig.intercept)."""
    from . import cmds_rig
    for command, mine in (("getAttr", _get), ("setAttr", _set)):
        old = cmds_rig._INTERCEPT.get(command)
        if getattr(old, "_r5_ops", False):
            continue

        def handler(fn, args, kwargs, _mine=mine, _old=old):
            r = _mine(fn, args, kwargs)
            if r is not cmds_rig.PASS or _old is None:
                return r
            return _old(fn, args, kwargs)
        handler._r5_ops = True
        cmds_rig._INTERCEPT[command] = handler


def _extend_shim():
    """Keep the commands this module wraps (as registered before it) and hook getAttr / setAttr."""
    for name in ("blendShape", "sets", "toggle"):
        _BASE.setdefault(name, getattr(_shim, name))
    _chain_intercept()


__all__ = ["imagePlane", "SelectAllImagePlanes", "blendShape", "CreateBlendShape", "AddSelectionAsTargetShape", "transferShadingSets",
           "TransferShadingSets", "sets", "toggle"]
