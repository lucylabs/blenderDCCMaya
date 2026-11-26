"""Separate Maya pivots (maya_pivots.py, command_line/cmds_pivot_ops.py): rotatePivot / scalePivot and their
translates, rotateAxis, shear through xform / move / rotate / scale / getAttr / setAttr / setKeyframe, Freeze / Reset
/ Zero / Center Pivot, keyed pivots, children, mirrored objects, locator localPosition and the D / Insert pivot edit.

Expected numbers were recorded in Maya 2027.3 (mayapy, maya.cmds getAttr / worldMatrix) with the same commands.
Every check also asserts that Blender's evaluated world matrix equals Maya's matrix through G (``blender_error``)."""
from importlib import import_module

import bpy
from mathutils import Matrix, Vector

import kit

UP_AXIS = 'Y'

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
piv = import_module(kit.MODULE + ".maya_pivots")
pivot = import_module(kit.MODULE + ".operators.pivot")
TOL = 2e-3


def close(a, b, what, tol=TOL):
    a = list(a) if hasattr(a, "__len__") else [a]
    b = list(b) if hasattr(b, "__len__") else [b]
    assert len(a) == len(b) and all(abs(x - y) < tol for x, y in zip(a, b)), f"{what}: got {a} want {b}"


def _new():
    cmds.file(new=True, force=True)


def _state(c):
    g = lambda a: list(cmds.getAttr(c + "." + a)[0])  # noqa: E731
    return {a: g(a) for a in ("t", "r", "s", "rp", "sp", "rpt", "spt", "ra", "sh")}


def _check(c, want, wm=None):
    got = _state(c)
    for k, v in want.items():
        close(got[k], v, f"{c}.{k}")
    if wm is not None:
        close(cmds.getAttr(c + ".worldMatrix"), wm, f"{c}.worldMatrix")
    ob = bpy.data.objects[c]
    bpy.context.view_layer.update()
    if piv.has_model(ob):
        assert piv.blender_error(ob) < 1e-4, piv.blender_error(ob)


def _base(c):
    cmds.rotate(0, 0, 30, c)
    cmds.scale(2, 1, 1, c)
    cmds.move(1, 0, 0, c)


def test_scale_pivot_keeps_its_translate():
    _new()
    c = cmds.polyCube()[0]
    cmds.rotate(0, 0, 30, c)
    cmds.scale(2, 1, 1, c)
    cmds.scale(2, 2, 2, c, r=True, p=(1, 0, 0))
    _check(c, {"s": [4, 2, 2], "rp": [0, 0, 0], "rpt": [0, 0, 0], "spt": [-0.866025, 0.5, 0]},
           [3.4641, 2, 0, 0, -1, 1.73205, 0, 0, 0, 0, 2, 0, -1, 0, 0, 1])
    assert bpy.data.objects[c].constraints.get(piv.CON_NAME) is not None


def test_rotate_pivot_translate():
    _new()
    c = cmds.polyCube()[0]
    cmds.scale(2, 1, 1, c)
    cmds.rotate(0, 45, 0, c, p=(1, 0, 0))
    _check(c, {"rpt": [0.292893, 0, 0.707107]},
           [1.41421, 0, -1.41421, 0, 0, 1, 0, 0, 0.70711, 0, 0.70711, 0, 0.29289, 0, 0.70711, 1])


def test_xform_pivots_object_and_world_space():
    _new()
    c = cmds.polyCube()[0]
    _base(c)
    cmds.xform(c, piv=(1, 2, 3))
    _check(c, {"rp": [1, 2, 3], "sp": [1, 2, 3], "rpt": [-1.133975, 0.232051, 0], "spt": [1, 0, 0]},
           [1.73205, 1, 0, 0, -0.5, 0.86603, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1])
    d = cmds.polyCube()[0]
    _base(d)
    cmds.xform(d, ws=True, piv=(1, 2, 3))
    _check(d, {"rp": [1, 1.732051, 3], "sp": [0.5, 1.732051, 3], "rpt": [-1, 0.267949, 0], "spt": [0.5, 0, 0]})
    close(cmds.xform(d, q=True, ws=True, rp=True), (1, 2, 3), "world rotate pivot")
    e = cmds.polyCube()[0]
    _base(e)
    cmds.xform(e, rp=(1, 0, 0), p=False)
    _check(e, {"rp": [1, 0, 0], "rpt": [0, 0, 0]})


def test_move_pivot_components_and_pivot_relative_moves():
    _new()
    c = cmds.polyCube()[0]
    cmds.rotate(0, 0, 30, c)
    cmds.scale(2, 1, 1, c)
    cmds.move(1, 2, 3, c + ".rotatePivot", c + ".scalePivot")
    _check(c, {"rp": [1.866025, 1.232051, 3], "sp": [0.933013, 1.232051, 3], "rpt": [-0.866025, 0.767949, 0],
               "spt": [0.933013, 0, 0]})
    d = cmds.polyCube()[0]
    cmds.rotate(0, 0, 30, d)
    cmds.xform(d, rp=(0, 1, 0))
    cmds.move(5, 0, 0, d, rpr=True)
    _check(d, {"t": [5.5, -0.866025, 0], "rpt": [-0.5, -0.133975, 0]})


def test_rotate_axis_shear_and_queries():
    _new()
    c = cmds.polyCube()[0]
    cmds.rotate(0, 0, 30, c)
    cmds.scale(2, 1, 1, c)
    cmds.xform(c, ra=(10, 20, 30), sh=(0.5, 0.25, 0.1))
    cmds.xform(c, rp=(1, 2, 3), sp=(0, 1, 0))
    _check(c, {"r": [1.116055, -22.242181, 1.548225], "ra": [10, 20, 30], "sh": [0.5, 0.25, 0.1],
               "rpt": [-1.133975, 0.232051, 0], "spt": [0.5, 0, 0]},
           [1.73205, 1, 0, 0, -0.06699, 1.11603, 0, 0, 0.16651, 0.2116, 1, 0, 0, 0, 0, 1])
    close(cmds.xform(c, q=True, ws=True, rp=True), (-0.133975, 2.232051, 3), "ws rp")
    close(cmds.xform(c, q=True, ws=True, sp=True), (-0.066987, 1.116025, 0), "ws sp")
    close(cmds.xform(c, q=True, ws=True, piv=True), (-0.066987, 1.116025, 0, -0.133975, 2.232051, 3), "ws piv")
    close(cmds.xform(c, q=True, ra=True), (10, 20, 30), "ra")
    close(cmds.xform(c, q=True, sh=True), (0.5, 0.25, 0.1), "sh")
    close(cmds.xform(c, q=True, rt=True), (-1.133975, 0.232051, 0), "rt")
    # rotate after: Blender's evaluated matrix still Maya's (rotateAxis / shear follow by re-sync)
    cmds.setAttr(c + ".rotateZ", 50)
    _check(c, {"r": [1.116055, -22.242181, 50]})
    close([cmds.getAttr(c + ".shearXY")], [0.5], "shearXY")
    assert cmds.getAttr(c + ".rotatePivot", type=True) == "double3"


def test_freeze_reset_zero_center():
    _new()
    c = cmds.polyCube()[0]
    _base(c)
    cmds.xform(c, piv=(1, 2, 3))
    cmds.makeIdentity(c, apply=True, t=1, r=1, s=1)
    _check(c, {"t": [0, 0, 0], "r": [0, 0, 0], "s": [1, 1, 1], "rp": [0.866025, 2.232051, 3],
               "sp": [1.732051, 2.732051, 3], "rpt": [0, 0, 0], "spt": [0, 0, 0]})
    d = cmds.polyCube()[0]
    _base(d)
    cmds.xform(d, piv=(1, 2, 3))
    cmds.makeIdentity(d, apply=True, t=0, r=1, s=0)
    _check(d, {"t": [1, 0, 0], "r": [0, 0, 0], "s": [2, 1, 1], "rp": [-0.133975, 2.232051, 3],
               "sp": [0.366025, 2.732051, 3], "rpt": [0, 0, 0], "spt": [0.366025, 0, 0]})
    e = cmds.polyCube()[0]
    _base(e)
    cmds.xform(e, piv=(1, 2, 3))
    cmds.makeIdentity(e, apply=False)
    _check(e, {"t": [0, 0, 0], "s": [1, 1, 1], "rp": [0, 0, 0], "rpt": [0, 0, 0], "spt": [0, 0, 0]},
           [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1])
    f = cmds.polyCube()[0]
    cmds.rotate(0, 0, 30, f)
    cmds.scale(2, 1, 1, f)
    cmds.xform(f, piv=(1, 2, 3))
    cmds.xform(f, ztp=True)
    _check(f, {"t": [0, 0, 0], "rp": [0, 0, 0], "sp": [0, 0, 0], "rpt": [0, 0, 0], "spt": [0, 0, 0]})
    g = cmds.polyCube()[0]
    cmds.move(1, 0, 0, g + ".vtx[*]", r=True)
    _base(g)
    cmds.xform(g, cp=True)
    _check(g, {"rp": [2, 0, 0], "sp": [1, 0, 0], "rpt": [-0.267949, 1, 0], "spt": [1, 0, 0]})


def test_children_follow_the_maya_matrix():
    _new()
    c = cmds.polyCube()[0]
    grp = cmds.group(c)
    _base(grp)
    cmds.xform(grp, ws=True, piv=(1, 2, 3))
    cmds.move(0, 0, 4, c, r=True)
    bpy.context.view_layer.update()
    close(cmds.getAttr(c + ".translate")[0], (0, 0, 4), "child translate")
    close(cmds.xform(c, q=True, ws=True, rp=True), (1, 0, 4), "child world pivot")
    cmds.rotate(0, 0, 60, grp)
    bpy.context.view_layer.update()
    k = cmds.linear_factor()
    close(cmds.getAttr(c + ".translate")[0], (0, 0, 4), "child translate after the parent turned")
    want = piv.maya_world(bpy.data.objects[grp]) @ piv._to_b((0, 0, 4 * k))
    close([x / k for x in piv._to_m(want)], cmds.xform(c, q=True, ws=True, rp=True), "child world pivot")
    assert piv.blender_error(bpy.data.objects[grp]) < 1e-4


def test_keyed_pivot_and_turning_object():
    _new()
    c = cmds.polyCube()[0]
    cmds.setKeyframe(c, at="rotatePivotX", t=1, v=0)
    cmds.setKeyframe(c, at="rotatePivotX", t=10, v=2)
    cmds.setKeyframe(c, at="scalePivotX", t=1, v=0)
    cmds.setKeyframe(c, at="scalePivotX", t=10, v=1)
    cmds.setKeyframe(c, at="rotateZ", t=1, v=0)
    cmds.setKeyframe(c, at="rotateZ", t=10, v=90)
    cmds.setAttr(c + ".scaleX", 2)
    ob = bpy.data.objects[c]
    for f in (1, 4, 10):
        bpy.context.scene.frame_set(f)
        assert piv.blender_error(ob) < 1e-4, (f, piv.blender_error(ob))
    close([cmds.getAttr(c + ".rotatePivotX", t=10)], [2], "keyed value")


def test_mirrored_object_follows_by_resync():
    _new()
    c = cmds.polyCube()[0]
    cmds.move(2, 0, 0, c)
    cmds.scale(-1, 1, 1, c, p=(0, 0, 0))
    _check(c, {"t": [2, 0, 0], "s": [-1, 1, 1]})
    cmds.rotate(0, 40, 0, c)
    _check(c, {"r": [0, 40, 0]})
    ob = bpy.data.objects[c]
    ob.rotation_euler[2] += 0.3                 # a Blender-side edit: the depsgraph handler re-syncs
    bpy.context.view_layer.update()
    bpy.context.view_layer.update()
    assert piv.blender_error(ob) < 1e-4


def test_locator_local_position_and_pivot_edit():
    _new()
    loc = cmds.spaceLocator(p=(2, 0, 0))[0]
    close(cmds.getAttr(loc + ".localPosition")[0], (2, 0, 0), "localPosition")
    close(cmds.xform(loc, q=True, ws=True, rp=True), (0, 0, 0), "locator pivot")
    cmds.rotate(0, 0, 90, loc)
    bpy.context.view_layer.update()
    close(piv._to_m(bpy.data.objects[loc].matrix_world.translation), (0, 2 * cmds.linear_factor(), 0),
          "locator turns about the transform origin")
    # the D / Insert pivot edit (Blender's Affect Only Origins, then pivot.rewrite) on a scaled cube: Maya's world way
    c = cmds.polyCube()[0]
    cmds.scale(2, 1, 1, c)
    ob = bpy.data.objects[c]
    bpy.context.view_layer.update()
    snap = pivot.snapshot(ob)
    world_pts = [ob.matrix_world @ v.co for v in ob.data.vertices]
    k = cmds.linear_factor()
    d = piv._to_b((1 * k, 0, 0))
    ob.location = Vector(ob.location) + d                         # what Affect Only Origins leaves behind
    ob.data.transform(Matrix.Translation(-(ob.matrix_basis.to_3x3().inverted() @ d)))
    bpy.context.view_layer.update()
    pivot.rewrite(ob, snap)
    bpy.context.view_layer.update()
    close(cmds.getAttr(c + ".translate")[0], (0, 0, 0), "translate stays")
    close(cmds.xform(c, q=True, ws=True, rp=True), (1, 0, 0), "world rotate pivot")
    close(cmds.getAttr(c + ".scalePivot")[0], (0.5, 0, 0), "scale pivot (object space)")
    close(cmds.getAttr(c + ".rotatePivot")[0], (1, 0, 0), "rotate pivot")
    for a, v in zip(world_pts, ob.data.vertices):
        close(ob.matrix_world @ v.co, a, "geometry stays")
