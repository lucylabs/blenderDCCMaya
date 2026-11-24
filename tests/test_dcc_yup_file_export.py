"""DCC Workflows fork, Y-up display: kit File > Export the way Maya writes it — OBJ faces in mesh order (usemtl
switches, not grouped by material), Alembic rotate order as Maya's xform ops, FBX joint curves with the joint's own
keys (no key per frame). Files in tmp/file_export_yup/."""
import math
from importlib import import_module
from pathlib import Path

import bpy

import kit

UP_AXIS = 'Y'

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
abc = import_module(kit.MODULE + ".operators.file_io_abc")
fbx_rig = import_module(kit.MODULE + ".operators.fbx_rig")

IO = Path(__file__).resolve().parent.parent / "tmp" / "file_export_yup"


def _new():
    cmds.file(new=True, force=True)


def _export(fmt, name):
    IO.mkdir(parents=True, exist_ok=True)
    path = IO / name
    if path.exists():
        path.unlink()
    res = bpy.ops.allset.file_dialog('EXEC_DEFAULT', mode='EXPORT_ALL', export_type=fmt, filepath=str(path))
    assert res == {'FINISHED'} and path.exists(), (fmt, res)
    return path


def test_obj_faces_in_mesh_order():
    _new()
    cube = cmds.polyCube()[0]
    for name, rgb in (("redMat", (1, 0, 0)), ("blueMat", (0, 0, 1))):
        mat = cmds.shadingNode("lambert", asShader=True, name=name)
        cmds.setAttr(mat + ".color", *rgb, type="double3")
        sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=name + "SG")
        cmds.connectAttr(mat + ".outColor", sg + ".surfaceShader")
    cmds.sets(cube, e=True, forceElement="redMatSG")
    cmds.sets(cube + ".f[0:1]", e=True, forceElement="blueMatSG")
    me = bpy.data.objects[cube].data
    want = [tuple(p.vertices) for p in me.polygons]
    mats = [me.materials[p.material_index].name for p in me.polygons]
    text = _export('OBJ', "faces.obj").read_text()
    faces, used, cur = [], [], None
    for line in text.splitlines():
        if line.startswith("usemtl "):
            cur = line.split()[1]
        elif line.startswith("f "):
            faces.append(tuple(int(c.split("/")[0]) - 1 for c in line.split()[1:]))
            used.append(cur)
    assert faces == want, (faces, want)
    assert used == mats, (used, mats)
    assert sum(1 for line in text.splitlines() if line.startswith("usemtl ")) == 2, text


def test_alembic_keeps_rotate_order():
    _new()
    want = {}
    for i, ro in enumerate(("xyz", "yzx", "zxy", "xzy", "yxz", "zyx")):     # Maya's rotateOrder enum
        c = cmds.polyCube(name="ro_" + ro)[0]
        cmds.setAttr(c + ".rotateOrder", i)
        cmds.move(2 * i, 0, 0, c)
        cmds.rotate(30, 45, 60, c)
        want[c] = ro
    path = _export('ABC', "orders.abc")
    got = abc.xforms(str(path), 24.0)
    assert got, "file not readable"
    by_name = {v["name"]: v for v in got.values()}
    for name, ro in want.items():
        if ro == "xyz":
            continue                        # left as the writer's matrix (Maya reads xyz from it)
        _f, ch = by_name[name]["samples"][0]
        assert ch["ro"] == ro, (name, ch["ro"])
        assert all(abs(a - b) < 1e-3 for a, b in zip(ch["r"], (30, 45, 60))), (name, ch["r"])
        assert all(abs(a - b) < 1e-3 for a, b in zip(ch["t"], (2 * list(want).index(name), 0, 0))), (name, ch["t"])
    # Blender's own reader (the Alembic library) gives the same world matrices back
    worlds = {n: bpy.data.objects[n].matrix_world.copy() for n in want}
    bpy.ops.wm.read_homefile(use_empty=True)
    bpy.ops.wm.alembic_import(filepath=str(path))
    for name in want:
        ob = bpy.data.objects[name]
        assert ob.matrix_world.to_3x3().to_quaternion().rotation_difference(
            worlds[name].to_3x3().to_quaternion()).angle < 1e-4, name


def test_fbx_joint_keys_not_baked():
    _new()
    cmds.select(clear=True)
    j1 = cmds.joint(p=(0, 0, 0))
    j2 = cmds.joint(p=(0, 2, 0))
    cmds.joint(p=(0, 4, 0))
    arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    pb = next(p for p in arm.pose.bones if p.name == j2)
    pb.rotation_mode = 'XYZ'
    for frame, angle in ((1, 0.0), (20, math.radians(45))):
        pb.rotation_euler = (0.0, 0.0, angle)
        pb.keyframe_insert("rotation_euler", index=2, frame=frame)
    bpy.context.scene.frame_set(1)
    bpy.context.scene.frame_start, bpy.context.scene.frame_end = 1, 60
    path = _export('FBX', "joints.fbx")
    tree, _v = fbx_rig.load(str(path))
    index = fbx_rig.Index(tree)
    fps = bpy.context.scene.render.fps / bpy.context.scene.render.fps_base
    keyed = []
    for uid, m in index.limbs().items():
        for attr in (b"Lcl Translation", b"Lcl Rotation", b"Lcl Scaling"):
            _node, cs = index.channel(uid, attr)
            for axis, c in zip("XYZ", cs):
                if c is None:
                    continue
                times = list(c.first(b"KeyTime").props[0])
                vals = list(c.first(b"KeyValueFloat").props[0])
                assert len(times) <= 2, (fbx_rig.name_of(m), attr, axis, len(times))
                if len(times) == 2:
                    frames = [round(t / 46186158000 * fps) for t in times]
                    keyed.append((fbx_rig.name_of(m), attr, axis, frames, [round(v, 3) for v in vals]))
    # one Maya rotate channel keyed at the bone's two keys, 0 -> +-45 (the axis is the joint frame's)
    assert len(keyed) == 1 and keyed[0][:2] == (j2, b"Lcl Rotation") and keyed[0][3] == [1, 20], keyed
    assert keyed[0][4][0] == 0.0 and abs(abs(keyed[0][4][1]) - 45.0) < 1e-3, keyed
    assert j1
