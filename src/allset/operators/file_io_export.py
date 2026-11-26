# SPDX-License-Identifier: GPL-3.0-or-later
"""Writing a file with the Maya preset (``write``): Blender's writer runs with Maya's pre / post steps -- OBJ ``g``
lines, Alembic scaled around the writer (``_AbcMayaScale``), USD rewritten to Y up and Maya units
(``usd_maya_axes``), FBX rigs with joint orients and only the deforming joints (``rig_fbx_maya``), blend shapes kept
past other deformers. Used by the file dialog in file_io and by game_exporter.
"""

import math
import os

import bpy
from mathutils import Matrix, Vector

from .. import compat


MAYA_MPU = 0.01        # Maya's internal unit is cm: kit USD files carry Maya-unit numbers with metersPerUnit 0.01


def _write_obj_groups(path):
    """Maya's OBJ reader names objects after ``g`` lines and ignores ``o``: add ``g <name>`` after every
    ``o <name>`` Blender writes (otherwise a cube comes in as "Mesh")."""
    with open(path, encoding="utf-8", errors="surrogateescape") as fh:
        lines = fh.readlines()
    if any(line.startswith("g ") for line in lines):
        return
    out = []
    for line in lines:
        out.append(line)
        if line.startswith("o "):
            out.append("g " + line[2:])
    with open(path, "w", encoding="utf-8", errors="surrogateescape") as fh:
        fh.writelines(out)


def _obj_face_order(context, path, args):
    """Blender's OBJ writer groups each object's faces by material (sorted by material index, then face index) with
    one ``usemtl`` per group; Maya writes the faces in their own order and switches ``usemtl`` where the material
    changes, and its reader numbers the faces in file order. Put each object's faces back in mesh order (``usemtl`` /
    ``s`` lines re-emitted where they change). An object whose face count or material counts don't match its
    evaluated mesh (triangulated, curves ...) is left as written."""
    obs = context.selected_objects if args.get("export_selected_objects") else list(context.view_layer.objects)
    dg = context.evaluated_depsgraph_get()
    mats = {}
    for ob in obs:
        if ob is None or ob.type != 'MESH':
            continue
        me = ob.evaluated_get(dg).data
        idx = [0] * len(me.polygons)
        me.polygons.foreach_get("material_index", idx)
        if len(set(idx)) > 1:
            mats[ob.name] = idx
    if not mats:
        return False
    with open(path, encoding="utf-8", errors="surrogateescape") as fh:
        lines = fh.readlines()
    out, i, changed = [], 0, False
    while i < len(lines):
        line = lines[i]
        if not line.startswith("o "):
            out.append(line)
            i += 1
            continue
        j = i + 1
        while j < len(lines) and not lines[j].startswith("o "):
            j += 1
        block = lines[i:j]
        new = _reorder_obj_block(block, mats.get(line[2:].strip()))
        changed |= new is not None
        out.extend(new if new is not None else block)
        i = j
    if changed:
        with open(path, "w", encoding="utf-8", errors="surrogateescape") as fh:
            fh.writelines(out)
    return changed


def _reorder_obj_block(block, mat_idx):
    """The ``o`` block's lines with its faces in mesh order, or None (nothing to do / can't match)."""
    if mat_idx is None:
        return None
    first = next((k for k, ln in enumerate(block) if ln.startswith(("f ", "usemtl ", "s "))), None)
    if first is None:
        return None
    last = max(k for k, ln in enumerate(block) if ln.startswith("f "))
    groups, order, state = {}, [], {"usemtl": None, "s": None}
    for ln in block[first:last + 1]:
        if ln.startswith("usemtl "):
            state["usemtl"] = ln
            if ln not in groups:
                groups[ln] = []
                order.append(ln)
        elif ln.startswith("s "):
            state["s"] = ln
        elif ln.startswith("f "):
            groups.setdefault(state["usemtl"], [])
            if state["usemtl"] not in order:
                order.append(state["usemtl"])
            groups[state["usemtl"]].append((state["s"], ln))
        elif ln.strip() and not ln.startswith("#"):
            return None                     # something else between the faces: leave it
    # the writer's groups follow the material index (one group per used index, ascending)
    used = sorted(set(mat_idx))
    if len(used) != len(order) or sum(len(g) for g in groups.values()) != len(mat_idx):
        return None
    queues = {}
    for slot, key in zip(used, order):
        if len(groups[key]) != mat_idx.count(slot):
            return None
        queues[slot] = (key, iter(groups[key]))
    faces, cur_m, cur_s = [], None, None
    for slot in mat_idx:
        key, it = queues[slot]
        s, ln = next(it)
        if key is not None and key != cur_m:
            faces.append(key)
            cur_m = key
        if s is not None and s != cur_s:
            faces.append(s)
            cur_s = s
        faces.append(ln)
    return block[:first] + faces + block[last + 1:]


def _scale_group(s):
    """Geometry Nodes group that scales the geometry by ``s`` (temporary, Alembic export)."""
    ng = bpy.data.node_groups.new(".allset_export_scale", 'GeometryNodeTree')
    ng.interface.new_socket("Geometry", in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket("Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    gi, go = ng.nodes.new('NodeGroupInput'), ng.nodes.new('NodeGroupOutput')
    tr = ng.nodes.new('GeometryNodeTransform')
    tr.inputs["Scale"].default_value = (s, s, s)
    ng.links.new(gi.outputs[0], tr.inputs["Geometry"])
    ng.links.new(tr.outputs["Geometry"], go.inputs[0])
    return ng


def _abc_scalable(obs):
    for ob in obs:
        if ob.type not in ('MESH', 'EMPTY', 'CAMERA', 'LIGHT') or ob.constraints or ob.parent_type != 'OBJECT':
            return False
        if ob.library is not None:            # linked objects can't take the temporary changes
            return False
        ad = ob.animation_data
        if ad is not None and any(fc.data_path == "delta_scale" for fc in
                                  list(compat.id_fcurves(ob)) + list(ad.drivers)):
            return False                       # animated delta scale would undo the temporary one
        if any(m.type == 'ARMATURE' for m in ob.modifiers):
            return False
    return True


class _AbcMayaScale:
    """Blender's Alembic writer puts ``global_scale`` s on the root transforms (S M, Scale 100 in Maya). For
    the export only, every object gets delta scale 1/s and a last Geometry Nodes modifier scaling its mesh by
    s, and every parent inverse S PI: the world geometry is unchanged, the evaluated worlds are W S^-1, so the
    writer's roots become S W S^-1 and children (S PI) M S^-1 — Maya's numbers with Scale 1. Scenes it can't
    do exactly (armatures, constraints, curves ...) keep Blender's root scale."""

    def __init__(self, context, s):
        self.s = s
        self.obs = list(context.view_layer.objects)
        self.on = abs(s - 1.0) > 1e-9 and _abc_scalable(self.obs)
        self.saved, self.mods, self.group = [], [], None

    def __enter__(self):
        if not self.on:
            return self
        s = self.s
        self.group = _scale_group(s)
        smat = Matrix.Scale(s, 4)
        for ob in self.obs:
            self.saved.append((ob, ob.delta_scale.copy(), ob.matrix_parent_inverse.copy()))
            ob.delta_scale = ob.delta_scale / s
            if ob.parent is not None:
                ob.matrix_parent_inverse = smat @ ob.matrix_parent_inverse
            if ob.type == 'MESH':
                mod = ob.modifiers.new(".allset_export_scale", 'NODES')
                mod.node_group = self.group
                mod.show_in_editmode = False
                self.mods.append((ob, mod))
        return self

    def __exit__(self, *exc):
        for ob, mod in self.mods:
            ob.modifiers.remove(mod)
        for ob, ds, pi in self.saved:
            ob.delta_scale = ds
            ob.matrix_parent_inverse = pi
        if self.group is not None:
            bpy.data.node_groups.remove(self.group)
        return False


def usd_maya_axes(path, k):
    """Rewrite a Blender-written USD (Z up, BU) the Maya way: Y up, Maya units (metersPerUnit 0.01), every
    transform conjugated (C M C^-1, cameras / lights C M S^-1 so their view axis stays) and every point / normal
    converted. Returns False (file untouched) when pxr or the stage can't do it (skeletons, usdz)."""
    try:
        import numpy as np
        from pxr import Gf, Usd, UsdGeom, Vt
    except ImportError:
        return False
    if path.lower().endswith(".usdz"):
        return False
    stage = Usd.Stage.Open(path)
    if stage is None or any(p.GetTypeName().startswith("Skel") for p in stage.Traverse()):
        return False
    s = 1.0 / k
    axes = Matrix.Rotation(math.radians(-90.0), 4, 'X')
    conv = Matrix.Scale(s, 4) @ axes
    unscale = Matrix.Scale(s, 4)
    lin = np.array(conv.to_3x3(), dtype=np.float64)
    rot = np.array(axes.to_3x3(), dtype=np.float64)
    oriented = ("Camera", "DistantLight", "SphereLight", "RectLight", "DiskLight", "CylinderLight")

    def mat(gf):
        return Matrix([list(gf.GetRow(i)) for i in range(4)]).transposed()

    def samples(attr):
        times = attr.GetTimeSamples()
        return [(t, attr.Get(t)) for t in times] if times else [(Usd.TimeCode.Default(), attr.Get())]

    def convert_array(attr, m3):
        if not attr or not attr.HasAuthoredValue():
            return
        for t, val in samples(attr):
            if val is None or len(val) == 0:
                continue
            arr = np.array(val, dtype=np.float64) @ m3.T
            attr.Set(type(val).FromNumpy(arr.astype(np.float32)) if hasattr(type(val), "FromNumpy")
                     else Vt.Vec3fArray.FromNumpy(arr.astype(np.float32)), t)

    for prim in stage.Traverse():
        typ = prim.GetTypeName()
        if typ == "Xform" and prim.HasAttribute("faceVertexCounts"):
            # Blender 4.5 writes a merged transform + mesh as an Xform prim holding the mesh attributes (no
            # mesh in Maya or Blender): it is the mesh prim mayaUsd writes (Mesh "pCube1")
            prim.SetTypeName("Mesh")
            typ = "Mesh"
        if prim.IsA(UsdGeom.Xformable):
            xf = UsdGeom.Xformable(prim)
            ops = xf.GetOrderedXformOps()
            times = sorted({t for op in ops for t in op.GetAttr().GetTimeSamples()})
            codes = [Usd.TimeCode(t) for t in times] or [Usd.TimeCode.Default()]
            pre = unscale if prim.GetParent().GetTypeName() in oriented else conv
            post = unscale.inverted() if typ in oriented else conv.inverted()
            mats = [pre @ mat(xf.GetLocalTransformation(c)) @ post for c in codes]
            for op in ops:
                prim.RemoveProperty(op.GetName())
            xf.ClearXformOpOrder()
            t_op, r_op, s_op = xf.AddTranslateOp(), xf.AddRotateXYZOp(), xf.AddScaleOp()
            prev = None
            for c, m in zip(codes, mats):
                loc, quat, scl = m.decompose()
                eul = quat.to_euler('XYZ', prev) if prev is not None else quat.to_euler('XYZ')
                prev = eul
                t_op.Set(Gf.Vec3d(*loc), c)
                r_op.Set(Gf.Vec3f(*(math.degrees(a) for a in eul)), c)
                s_op.Set(Gf.Vec3f(*scl), c)
        if prim.IsA(UsdGeom.PointBased):
            pb = UsdGeom.PointBased(prim)
            convert_array(pb.GetPointsAttr(), lin)
            convert_array(pb.GetNormalsAttr(), rot)
            convert_array(pb.GetVelocitiesAttr(), lin)
            pv = UsdGeom.PrimvarsAPI(prim).GetPrimvar("normals")
            if pv:
                convert_array(pv.GetAttr(), rot)
            ext = pb.GetExtentAttr()
            if ext and ext.HasAuthoredValue():
                for t, pts in samples(pb.GetPointsAttr()):
                    if pts is not None and len(pts):
                        ext.Set(UsdGeom.PointBased.ComputeExtent(pts), t)
    UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)
    UsdGeom.SetStageMetersPerUnit(stage, MAYA_MPU)
    stage.GetRootLayer().Save()
    return True


def write(context, fmt, path, op, args, maya, k, deform_only=True, maya_names=True):
    """Run Blender's writer with the Maya preset's pre / post steps; an older kit material's Base Color is linked
    straight to its colour / texture while it writes (``material.diffuse_bypass``). FBX with the Maya
    preset: ``deform_only`` = only the deforming joints, hung on the deforming chain; ``maya_names`` = Maya-safe
    node names (operators/fbx_skeleton.py)."""
    from . import material
    with material.diffuse_bypass():
        _write(context, fmt, path, op, args, maya, k, (deform_only, maya_names))


class _BlendShapesKept:
    """Issue #144: Blender's FBX writer exports the EVALUATED mesh and drops its shape keys
    when any non-Armature modifier is on ($S/addons_core/io_scene_fbx/export_fbx_bin.py:2645-2690, 2773), so a mesh
    with a blend shape and a cluster / lattice / kit deformer lost every blend shape. Maya's FBX keeps the blendShape
    (and skinCluster) and leaves the other deformers out: while writing, those deformer modifiers of meshes with
    shape keys are switched off (restored afterwards)."""

    def __init__(self, obs):
        self.obs, self.saved = obs, []

    def __enter__(self):
        from .history import is_deformer
        for ob in self.obs:
            key = getattr(ob.data, "shape_keys", None) if ob.type == 'MESH' else None
            if key is None or len(key.key_blocks) < 2:
                continue
            for md in ob.modifiers:
                if md.type != 'ARMATURE' and is_deformer(md) and (md.show_viewport or md.show_render):
                    self.saved.append((md, md.show_viewport, md.show_render))
                    md.show_viewport = md.show_render = False
        return self

    def __exit__(self, *exc):
        for md, vp, rd in self.saved:
            md.show_viewport, md.show_render = vp, rd


def _write(context, fmt, path, op, args, maya, k, rig=(True, True)):
    if fmt == 'FBX' and maya:
        obs = context.selected_objects if args.get("use_selection") else list(context.view_layer.objects)
        with _BlendShapesKept([o for o in obs if o is not None]):
            return _write_one(context, fmt, path, op, args, maya, k, rig)
    return _write_one(context, fmt, path, op, args, maya, k, rig)


def _write_one(context, fmt, path, op, args, maya, k, rig=(True, True)):
    mod, name = op.split(".")
    run = getattr(getattr(bpy.ops, mod), name)
    if maya and fmt == 'ABC':
        with _AbcMayaScale(context, args.get("global_scale", 1.0)):
            with _AbcMayaPivots(context, args) as piv:
                run('EXEC_DEFAULT', filepath=path, **args)
        _abc_rotate_orders(context, path, args, piv.stacks)
        return
    run('EXEC_DEFAULT', filepath=path, **args)
    if not maya:
        return
    if fmt == 'FBX':
        rig_fbx_maya(context, path, run, args, deform_only=rig[0])
        from . import fbx_blend, fbx_rig
        if fbx_rig.modules() is not None:        # Maya's blendShape: in-betweens in their target's channel
            obs = context.selected_objects if args.get("use_selection") else list(context.view_layer.objects)
            fbx_blend.rewrite(path, [o for o in obs if o is not None and o.type == 'MESH'])
            # Y-up display: Maya's channels, pivots, node kinds and the kit's own keys (fbx_xform_export)
            from . import fbx_xform_export
            fbx_xform_export.rewrite(context, path, _exported(context, args))
        if fbx_rig.modules() is not None:
            sc = context.scene
            fps = sc.render.fps / (sc.render.fps_base or 1.0)
            fbx_rig.set_time_span(path, sc.frame_start, sc.frame_end, fps)     # Maya's Time Slider range
            if rig[1]:
                from . import fbx_skeleton
                fbx_skeleton.rewrite_names(path)       # no FBXASC names in Maya
    elif fmt == 'OBJ':
        _write_obj_groups(path)
        _obj_face_order(context, path, args)
    elif fmt == 'USD' and not usd_maya_axes(path, k):
        # no pxr / skeletons / usdz: Blender's own conversion (it lands on the top prims' channels)
        run('EXEC_DEFAULT', filepath=path, **dict(args, convert_orientation=True,
                                                  export_global_forward_selection='NEGATIVE_Z',
                                                  export_global_up_selection='Y', convert_scene_units='CUSTOM',
                                                  meters_per_unit=k))


class _AbcMayaPivots:
    """Separate pivots / shear in the kit's Alembic (maya_pivots): while Blender writes, every static pivot-model
    object whose stack Maya's AbcExport would write with pivots or shear gets Maya's own world matrix (the shear in
    the parent inverse) and its mesh Maya's object-space points (a temporary copy through G^-1); its other children keep
    their world matrices. ``stacks`` then holds the Maya channels ``file_io_abc.maya_xform_ops`` writes as Maya's
    stack (parity 3307). Everything is put back afterwards."""

    def __init__(self, context, args):
        self.context, self.args = context, args
        self.stacks, self.saved, self.temp = {}, [], []

    def _picked(self):
        from .. import axis_display, maya_pivots as mp
        if not axis_display.on() or abs(self.args.get("global_scale", 1.0) - 1.0) > 1e-6:
            return []
        obs = self.context.selected_objects if self.args.get("selected") else list(self.context.view_layer.objects)
        out = []
        for ob in obs:
            if ob is None or not mp.has_model(ob) or ob.type not in ('MESH', 'EMPTY'):
                continue
            ad = ob.animation_data
            if (ad is not None and ad.action is not None) or (ob.type == 'MESH' and ob.data.users != 1):
                continue
            if any(abs(v) > 1e-9 for v in mp.get(ob, "rotateAxis")):
                continue
            vals = [mp.get(ob, a) for a in ("rotatePivot", "scalePivot", "rotatePivotTranslate",
                                             "scalePivotTranslate", "shear")]
            if all(abs(v) < 1e-9 for vec in vals for v in vec):
                continue
            out.append(ob)
        return out

    def __enter__(self):
        from .. import maya_pivots as mp
        from . import fbx_xform_export
        picked = self._picked()
        if not picked:
            return self
        self.context.view_layer.update()
        rank = {}

        def depth(o):
            if o not in rank:
                rank[o] = 0 if o.parent is None else depth(o.parent) + 1
            return rank[o]
        picked.sort(key=depth)
        world = {ob: mp.maya_world(ob) for ob in picked}
        old_world = {}
        for ob in picked:
            ch = fbx_xform_export.channels(ob, 1.0)
            if ch is None:
                continue
            self.stacks[ob.name] = {"t": ch["t"], "r": ch["r"], "s": ch["s"], "ro": ch["ro"],
                                    "rp": mp.get(ob, "rotatePivot"), "sp": mp.get(ob, "scalePivot"),
                                    "rpt": mp.get(ob, "rotatePivotTranslate"),
                                    "spt": mp.get(ob, "scalePivotTranslate"), "sh": mp.get(ob, "shear")}
        done = [ob for ob in picked if ob.name in self.stacks]
        kids = {c for ob in done for c in ob.children if c not in done}
        for o in list(done) + list(kids):
            old_world[o] = o.matrix_world.copy()
        for ob in done:
            ad = ob.animation_data
            drivers = [(fc, fc.mute) for fc in ad.drivers] if ad is not None else []
            cons = [(c, c.enabled) for c in ob.constraints]
            self.saved.append((ob, ob.data, ob.matrix_parent_inverse.copy(), ob.matrix_basis.copy(),
                               tuple(ob.delta_location), tuple(ob.delta_rotation_euler), tuple(ob.delta_scale),
                               drivers, cons))
            for fc, _m in drivers:
                fc.mute = True
            for c, _e in cons:
                c.enabled = False
            if ob.type == 'MESH':
                orig = ob.data
                name = orig.name
                me = orig.copy()
                me.transform(mp._g(ob).inverted_safe())
                orig.name = name + ".allset_abc"       # the copy carries the shape's name into the file
                me.name = name
                self.temp.append((me, orig, name))
                ob.data = me
            ob.delta_location = (0.0, 0.0, 0.0)
            ob.delta_rotation_euler = (0.0, 0.0, 0.0)
            ob.delta_scale = (1.0, 1.0, 1.0)
            ob.matrix_basis.identity()
            pw = world.get(ob.parent, old_world.get(ob.parent)) if ob.parent is not None else None
            if pw is None and ob.parent is not None:
                pw = ob.parent.matrix_world.copy()
            ob.matrix_parent_inverse = (pw.inverted_safe() @ world[ob]) if pw is not None else world[ob]
        for c in kids:      # other children stay where they are under the parent's new matrix
            self.saved.append((c, None, c.matrix_parent_inverse.copy(), None, None, None, None, [], []))
            c.matrix_parent_inverse = (world[c.parent].inverted_safe() @ old_world[c]
                                       @ c.matrix_basis.inverted_safe())
        self.context.view_layer.update()
        return self

    def __exit__(self, *exc):
        for ob, data, pinv, basis, dl, dr, ds, drivers, cons in reversed(self.saved):
            if data is not None and ob.data is not data:
                ob.data = data
            ob.matrix_parent_inverse = pinv
            if basis is not None:
                ob.matrix_basis = basis
                ob.delta_location, ob.delta_rotation_euler, ob.delta_scale = dl, dr, ds
            for fc, m in drivers:
                fc.mute = m
            for c, e in cons:
                c.enabled = e
        for me, orig, name in self.temp:
            me.name = name + ".allset_tmp"
            orig.name = name
            if me.users == 0:
                bpy.data.meshes.remove(me)
        self.context.view_layer.update()


def _abc_rotate_orders(context, path, args, stacks=None):
    """Maya's rotate order in the Alembic file: the writer stores matrices only (``file_io_abc.maya_xform_ops``).
    Y-up display only (the kit's Maya rotate orders); cameras / lights (axis correction in the matrix) stay.
    Groups (empties, not locators) with a pivot get Maya's rotate / scale pivot ops back (the writer folds the pivot
    into the matrix): the kit's pivot record (object-space pivot, its offset) in the file's axes and units."""
    from .. import axis_display
    if not axis_display.on():
        return 0
    from ..command_line.cmds_shim import PIVOT_PROP
    from . import create
    from .file_io_xform import C3_INV
    obs = context.selected_objects if args.get("selected") else list(context.view_layer.objects)
    s = args.get("global_scale", 1.0)
    scaled = abs(s - 1.0) < 1e-9 or _abc_scalable(list(context.view_layer.objects))   # _AbcMayaScale: Maya's numbers
    orders, pivots = {}, {}
    for ob in obs:
        if ob is None or ob.type in ('CAMERA', 'LIGHT') or axis_display.rest_offset(ob):
            continue
        ro = axis_display.maya_order(ob.rotation_mode)
        if ro and ro != "xyz":
            orders[ob.name] = ro
        rec = ob.get(PIVOT_PROP)
        if scaled and ob.type == 'EMPTY' and not ob.get(create.LOCATOR_PROP) and rec is not None and len(rec) == 6:
            pv, dl = Vector(rec[:3]), Vector(ob.delta_location)
            if pv.length > 1e-9 or dl.length > 1e-9:
                pivots[ob.name] = (list(C3_INV @ pv * s), list(C3_INV @ dl * s))
    stacks = stacks or {}
    for name in stacks:
        orders.pop(name, None)
        pivots.pop(name, None)
    if not orders and not pivots and not stacks:
        return 0
    from . import file_io_abc
    return file_io_abc.maya_xform_ops(path, orders, pivots, stacks)


def _exported(context, args):
    """The objects the writer just wrote (Export Selection: the selection, already widened to its hierarchy)."""
    obs = context.selected_objects if args.get("use_selection") else list(context.view_layer.objects)
    return [o for o in obs if o is not None]


def _exported_armatures(context, args):
    obs = context.selected_objects if args.get("use_selection") else context.view_layer.objects
    return [ob for ob in obs if ob is not None and ob.type == 'ARMATURE']


def rig_fbx_maya(context, path, run, args, deform_only=True):
    """Joint orient as PreRotation, no armature Null (operators/fbx_rig.py). Needs a second export of the
    same objects at the rest pose (the writer's own conventions). ``deform_only``: only the
    deforming joints, on the deforming chain (``fbx_skeleton.deform_parents``). Returns (joints, nulls) or None."""
    from . import fbx_rig
    rigs = _exported_armatures(context, args)
    if not rigs or fbx_rig.modules() is None:
        return None
    saved = [(arm, arm.pose_position) for arm in {ob.data for ob in rigs}]
    # written beside the user's file and deleted at once (the kit writes nowhere the user didn't choose)
    rest = os.path.splitext(path)[0] + ".rest_pose.tmp.fbx"
    try:
        for arm, _pos in saved:
            arm.pose_position = 'REST'
        context.view_layer.update()
        run('EXEC_DEFAULT', filepath=rest, **dict(args, bake_anim=False))
    finally:
        for arm, pos in saved:
            arm.pose_position = pos
        context.view_layer.update()
    from .joints import maya_frames
    ends = {}
    for ob in rigs:
        ends.update(maya_frames(ob))
    parents = None
    if deform_only:
        from . import fbx_skeleton
        parents = {}
        for arm in {ob.data for ob in rigs}:          # armatures already on a deforming chain stay untouched
            own = fbx_skeleton.deform_parents(arm)
            if fbx_skeleton.changes_anything(own, arm):
                parents.update(own)
    try:
        return fbx_rig.rewrite(path, rest, ends, parents)
    finally:
        try:
            os.remove(rest)
        except OSError:
            pass
