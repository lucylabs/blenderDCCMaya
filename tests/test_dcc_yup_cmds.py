"""DCC Workflows fork, Y-up display: the maya.cmds look-alike (move / rotate / scale / xform / getAttr / setAttr /
keys / matrices / bounding boxes), created nodes' rotate order, constraint axes, joints, connections, extrude, the
Status Line input field, Duplicate Special and the Parent Constraint window. Opts in to Y-up; the last test checks
Up Axis 'Z' gives upstream values."""
import math
from importlib import import_module

import bpy
from mathutils import Matrix, Vector, Euler

import kit

UP_AXIS = 'Y'

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")
axd = import_module(kit.MODULE + ".axis_display")
TOL = 1e-4


def close(a, b, what):
    a, b = list(a) if hasattr(a, "__len__") else [a], list(b) if hasattr(b, "__len__") else [b]
    assert len(a) == len(b) and all(abs(x - y) < TOL for x, y in zip(a, b)), f"{what}: got {a} want {b}"


def _new():
    runner.reset() if hasattr(runner, "reset") else None
    cmds.file(new=True, force=True)


def test_000_opt_in_is_y():
    assert bpy.context.preferences.addons[kit.MODULE].preferences.display_up_axis == 'Y'
    assert axd.on()


def test_move_xform():
    _new()
    k = cmds.linear_factor()
    cube = cmds.polyCube()[0]
    ob = bpy.data.objects[cube]
    assert ob.rotation_mode == 'XZY', ob.rotation_mode
    cmds.move(1, 2, 3, cube)
    close(ob.location, (1 * k, -3 * k, 2 * k), "move location")
    close(cmds.xform(cube, q=True, t=True, ws=True), (1, 2, 3), "xform t ws")
    close(cmds.xform(cube, q=True, t=True), (1, 2, 3), "xform t os")
    close(cmds.getAttr(cube + ".translate")[0], (1, 2, 3), "getAttr translate")
    close([cmds.getAttr(cube + ".translateY")], [2], "translateY")
    close([cmds.getAttr(cube + ".translateZ")], [3], "translateZ")
    cmds.setAttr(cube + ".translateZ", 5)
    close(ob.location, (1 * k, -5 * k, 2 * k), "setAttr tz")
    bpy.context.view_layer.update()   # move reads matrix_world as is (pre-existing, both axes)
    cmds.move(0, 1, 0, cube, r=True)
    close(cmds.xform(cube, q=True, t=True, ws=True), (1, 3, 5), "move -r")
    cmds.xform(cube, t=(4, 5, 6), ws=True)
    close(ob.location, (4 * k, -6 * k, 5 * k), "xform -t -ws")
    cmds.xform(cube, t=(0, 0, 1), r=True)
    close(cmds.getAttr(cube + ".t")[0], (4, 5, 7), "xform -t -r")


def test_rotate_scale_order():
    _new()
    cube = cmds.polyCube()[0]
    ob = bpy.data.objects[cube]
    cmds.rotate(10, 20, 30, cube)
    close([math.degrees(a) for a in ob.rotation_euler], (10, -30, 20), "rotate euler")
    close(cmds.getAttr(cube + ".rotate")[0], (10, 20, 30), "getAttr rotate")
    close(cmds.xform(cube, q=True, ro=True), (10, 20, 30), "xform ro os")
    close(cmds.xform(cube, q=True, ro=True, ws=True), (10, 20, 30), "xform ro ws")
    cmds.setAttr(cube + ".rotateZ", 45)
    close([math.degrees(ob.rotation_euler[1])], [-45], "setAttr rz")
    cmds.rotate(0, 5, 0, cube, r=True)
    close(cmds.getAttr(cube + ".r")[0], (10, 25, 45), "rotate -r")
    cmds.scale(1, 2, 3, cube)
    close(ob.scale, (1, 3, 2), "scale")
    close(cmds.getAttr(cube + ".scale")[0], (1, 2, 3), "getAttr scale")
    close([cmds.getAttr(cube + ".scaleY")], [2], "scaleY")
    close(cmds.xform(cube, q=True, s=True, ws=True), (1, 2, 3), "xform s ws")
    cmds.scale(1, 2, 1, cube, r=True)
    close(cmds.getAttr(cube + ".s")[0], (1, 4, 3), "scale -r")
    assert cmds.getAttr(cube + ".rotateOrder") == 0
    cmds.setAttr(cube + ".rotateOrder", 2)        # zxy
    assert ob.rotation_mode == 'YXZ', ob.rotation_mode
    assert cmds.getAttr(cube + ".rotateOrder") == 2
    close(cmds.getAttr(cube + ".rotate")[0], (10, 25, 45), "ro keeps values")
    # Maya zxy: world matrix = Rz Rx Ry... rotation exactness check against Maya convention: R = Ry Rx Rz for zxy?
    # check via the conjugated world matrix: euler of Maya matrix in Maya order 'ZXY' -> same numbers
    m = cmds.xform(cube, q=True, m=True, ws=True)
    M = Matrix([[m[j * 4 + i] for j in range(4)] for i in range(4)])
    e = M.to_3x3().normalized().to_euler('ZXY')
    close([math.degrees(a) for a in e], (10, 25, 45), "maya matrix euler zxy")


def test_matrix_bbox_pivot():
    _new()
    k = cmds.linear_factor()
    cube = cmds.polyCube(w=2, h=4, d=6)[0]
    ob = bpy.data.objects[cube]
    cmds.move(1, 2, 3, cube)
    m = cmds.getAttr(cube + ".worldMatrix")
    close(m[12:15], (1, 2, 3), "worldMatrix translation")
    close(m[:12], (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0), "worldMatrix rot")
    bb = cmds.xform(cube, q=True, bb=True)
    close(bb, (0, 0, 0, 2, 4, 6), "bbox")
    ebb = cmds.exactWorldBoundingBox(cube)
    close(ebb, (0, 0, 0, 2, 4, 6), "exact bbox")
    cmds.rotate(0, 90, 0, cube)
    m = cmds.xform(cube, q=True, m=True, ws=True)
    # Maya ry 90: x axis -> (0,0,-1), z axis -> (1,0,0)
    close(m[0:3], (0, 0, -1), "ry90 X row")
    close(m[8:11], (1, 0, 0), "ry90 Z row")
    # set a Maya matrix back
    cmds.xform(cube, m=m, ws=True)
    close(cmds.getAttr(cube + ".rotate")[0], (0, 90, 0), "matrix round trip")
    cmds.xform(cube, piv=(0, 1, 0), ws=True)
    close(cmds.xform(cube, q=True, rp=True, ws=True), (0, 1, 0), "pivot ws")


def test_keys():
    _new()
    k = cmds.linear_factor()
    cube = cmds.polyCube()[0]
    ob = bpy.data.objects[cube]
    cmds.setKeyframe(cube, at="translateY", t=1, v=5)
    cmds.setKeyframe(cube, at="translateZ", t=1, v=7)
    fcs = {(f.data_path, f.array_index): f for f in kit.fcurves(ob)}
    assert ("location", 2) in fcs and ("location", 1) in fcs, list(fcs)
    close([fcs[("location", 2)].evaluate(1)], [5 * k], "ty curve")
    close([fcs[("location", 1)].evaluate(1)], [-7 * k], "tz curve")
    close(cmds.keyframe(cube + ".translateZ", q=True, vc=True), [7], "keyframe -q -vc")
    close([cmds.getAttr(cube + ".translateZ", t=1)], [7], "getAttr -t")
    cmds.keyframe(cube + ".translateZ", e=True, vc=2, r=True)
    close(cmds.keyframe(cube + ".translateZ", q=True, vc=True), [9], "keyframe -e -r")
    cmds.keyframe(cube + ".translateZ", e=True, vc=1)
    close(cmds.keyframe(cube + ".translateZ", q=True, vc=True), [1], "keyframe -e abs")
    cmds.setAttr(cube + ".rotateZ", 30)
    cmds.setKeyframe(cube, at="rotateZ", t=2)
    close(cmds.keyframe(cube + ".rotateZ", q=True, vc=True), [30], "rz key current value")


def test_created_nodes():
    _new()
    loc = cmds.spaceLocator(p=(0, 1, 0))[0]
    ob = bpy.data.objects[loc]
    assert ob.rotation_mode == 'XZY', ob.rotation_mode
    k = cmds.linear_factor()
    close(ob.delta_location, (0, 0, k), "locator -p")
    grp = cmds.group(em=True)
    assert bpy.data.objects[grp].rotation_mode == 'XZY'
    cam = cmds.camera()[0]
    co = bpy.data.objects[cam]
    assert co.rotation_mode == 'XZY', co.rotation_mode


def test_constraints():
    _new()
    k = cmds.linear_factor()
    a = cmds.polyCube()[0]
    b = cmds.polyCube()[0]
    cmds.move(1, 2, 3, a)
    cmds.pointConstraint(a, b, skip="z")
    con = bpy.data.objects[b].constraints[0]
    assert (con.use_x, con.use_y, con.use_z) == (True, False, True), (con.use_x, con.use_y, con.use_z)
    close(cmds.getAttr(b + ".translate")[0], (1, 2, 0), "constrained values")
    c = cmds.polyCube()[0]
    cmds.parentConstraint(a, c, st="y")
    # skipTranslate y (Maya Y = Blender Z) leaves Blender Z free: a Copy Transforms-style constraint with that
    # axis off, or a Child Of plus a Limit Location holding it (the Maya-offset form)
    cons = list(bpy.data.objects[c].constraints)
    flags = [(k.use_location_x, k.use_location_y, k.use_location_z) for k in cons if hasattr(k, "use_location_x")]
    limits = [k for k in cons if k.type == 'LIMIT_LOCATION']
    assert (True, True, False) in flags or (limits and limits[0].use_min_z and limits[0].use_max_z), \
        [(k.type, getattr(k, "use_location_z", None)) for k in cons]
    close(cmds.getAttr(c + ".translate")[0], (1, 0, 3), "parent constrained")


def test_joint():
    _new()
    j = cmds.joint(p=(0, 2, 0))
    close(cmds.joint(j, q=True, p=True), (0, 2, 0), "joint -q -p")
    close(cmds.xform(j, q=True, t=True, ws=True), (0, 2, 0), "joint xform ws")


def test_connection():
    _new()
    a = cmds.polyCube()[0]
    b = cmds.polyCube()[0]
    cmds.connectAttr(a + ".translateZ", b + ".translateY")
    cmds.setAttr(a + ".translateZ", 4)
    bpy.context.view_layer.update()
    close([cmds.getAttr(b + ".translateY")], [4], "connection tz->ty")
    assert cmds.isConnected(a + ".translateZ", b + ".translateY")
    cmds.disconnectAttr(a + ".translateZ", b + ".translateY")


def test_extrude():
    _new()
    k = cmds.linear_factor()
    cube = cmds.polyCube()[0]
    ob = bpy.data.objects[cube]
    zmax0 = max(v.co.z for v in ob.data.vertices)
    cmds.polyExtrudeFacet(cube + ".f[1]", t=(0, 2, 0))
    zmax = max(v.co.z for v in ob.data.vertices)
    close([zmax - zmax0], [2 * k], "extrude translate up")


def test_input_line_and_dup():
    _new()
    k = cmds.linear_factor()
    il = import_module(kit.MODULE + ".ui.input_line")
    cube = cmds.polyCube()[0]
    ob = bpy.data.objects[cube]
    cmds.select(cube)
    ctx = bpy.context
    n = il.transform(ctx, ["", "3", ""], False)
    assert n == 1, n
    close(ob.location, (0, 0, 3 * k), "input line Y")
    il.transform(ctx, ["", "", "2"], True)
    close(ob.location, (0, -2 * k, 3 * k), "input line rel Z")
    ow = import_module(kit.MODULE + ".operators.option_windows")
    win = ow._BY_KEY["duplicate_special_maya"]
    res = ow.run(win, ctx, {"translate": (0, 1, 2), "rotate": (0, 0, 10), "scale": (1, 2, 1)})
    new = ctx.view_layer.objects.active
    assert new is not ob, res
    close(new.location - ob.location, (0, -2 * k, 1 * k), "dup translate")
    close([math.degrees(new.rotation_euler[1] - ob.rotation_euler[1])], [-10], "dup rotate z")
    close(new.scale, (1, 1, 2), "dup scale")


def test_parent_constraint_window():
    _new()
    a = cmds.polyCube()[0]
    c = cmds.polyCube()[0]
    cmds.select(a, c)
    ow = import_module(kit.MODULE + ".operators.option_windows")
    win = ow._BY_KEY["parent_constraint"]
    ow.run(win, bpy.context, {"all_t": False, "ty": True, "all_r": False, "rz": True, "maintain_offset": False})
    con = bpy.data.objects[c].constraints[-1]
    got = (con.use_location_x, con.use_location_y, con.use_location_z, con.use_rotation_x, con.use_rotation_y,
           con.use_rotation_z)
    assert got == (False, False, True, False, True, False), got


def test_root_joint_attr_and_z_mode():
    _new()
    j = cmds.joint(p=(1, 2, 3))
    close(cmds.getAttr(j + ".translate")[0], (1, 2, 3), "root joint translate")
    kit.set_up_axis('Z')
    try:
        _new()
        cube = cmds.polyCube()[0]
        ob = bpy.data.objects[cube]
        assert ob.rotation_mode == 'XYZ'
        cmds.move(1, 2, 3, cube)
        close(ob.location, (1 * cmds.linear_factor(), 2 * cmds.linear_factor(), 3 * cmds.linear_factor()), "z move")
        close([cmds.getAttr(cube + ".translateY")], [2], "z translateY = location[1]")
        cmds.setAttr(cube + ".translateZ", 5)
        close([ob.location[2]], [5 * cmds.linear_factor()], "z setAttr translateZ -> location[2]")
        cmds.setAttr(cube + ".rotateOrder", 2)
        assert ob.rotation_mode == 'ZXY'
    finally:
        kit.set_up_axis('Y')
