"""Maya parity round 4 (selection / delete / hide / DAG edit / misc commands): UV (``.map[]``) and NURBS CV
(``.cv[]``) selection, hidden objects kept in the selection list, Select All by Type, Hide All / Hide Unselected with
joints, Delete (All) by Type (constraints, motion paths, lattices, IK effectors, nonlinear handles), duplicate -st,
parent -w, polyEvaluate in Edit Mode, and cmds_misc_ops2 (deleteAttr, distanceDimension, annotate, color, undoInfo /
undo / redo, xform -ztp / -roo, playbackOptions -loop, camera -n, ls -type animCurve). Expected values are Maya 2027's
(parity scenarios 830-1042)."""

from importlib import import_module

import bpy

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _close(a, b, tol=1e-4):
    return all(abs(x - y) < tol for x, y in zip(a, b))


def test_poly_evaluate_in_edit_mode():
    _new()
    c = cmds.polyCube(sx=2, sy=2, sz=2)[0]
    uv_obj, shells_obj = cmds.polyEvaluate(c, uv=True), cmds.polyEvaluate(c, uvs=True)
    cmds.select(c + ".vtx[4]")
    assert bpy.context.mode == 'EDIT_MESH'
    assert cmds.polyEvaluate(c, uv=True) == uv_obj and cmds.polyEvaluate(c, uvs=True) == shells_obj
    assert bpy.context.mode == 'EDIT_MESH' and cmds.ls(sl=True) == [c + ".vtx[4]"]     # still picked


def test_uv_component_selection():
    _new()
    g = cmds.polyPlane(w=4, h=4, sx=4, sy=4)[0]
    cmds.select(g + ".map[6]")
    assert cmds.ls(sl=True) == [g + ".map[6]"]
    cmds.select(g + ".map[7:8]", add=True)
    assert cmds.ls(sl=True, fl=True) == [g + ".map[6]", g + ".map[7]", g + ".map[8]"]
    cmds.select(g + ".map[7]", d=True)
    assert cmds.ls(sl=True) == [g + ".map[6]", g + ".map[8]"]
    bpy.ops.allset.select_convert(kind='UV_SHELL')                # Select > Convert Selection > To UV Shell
    assert cmds.ls(sl=True) == [g + ".map[0:24]"]
    cmds.select(g + ".f[5]")                                      # a face pick ends the UV component
    assert cmds.ls(sl=True) == [g + ".f[5]"]
    bpy.ops.allset.select_convert(kind='UVS')
    assert cmds.ls(sl=True, fl=True) == [g + ".map[%d]" % i for i in (6, 7, 11, 12)]
    try:
        cmds.select(g + ".map[99]")
    except RuntimeError:
        pass
    else:
        raise AssertionError("no error for a missing UV")


def test_nurbs_cv_selection():
    _new()
    crv = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 1), (4, 0, 0), (6, 1, 0)])
    cmds.select(crv + ".cv[1:2]")
    assert bpy.context.mode == 'EDIT_CURVE' and cmds.ls(sl=True) == [crv + ".cv[1:2]"]
    cmds.select(crv + ".cv[4]", add=True)
    assert cmds.ls(sl=True, fl=True) == [crv + ".cv[%d]" % i for i in (1, 2, 4)]
    srf = cmds.nurbsPlane(ax=(0, 1, 0), u=4, v=4)[0]
    cmds.select(srf + ".cv[1:3][1:3]")
    bpy.ops.allset.select_cv_boundary()                           # Select > CV Selection Boundary
    assert cmds.ls(sl=True) == [srf + ".cv[1][1:3]", srf + ".cv[2][1]", srf + ".cv[2][3]", srf + ".cv[3][1:3]"]
    cmds.select(crv)
    bpy.ops.allset.select_curve_cvs(which='LAST')                 # Select > Last CV
    assert cmds.ls(sl=True) == [crv + ".cv[4]"]
    bz = cmds.curve(bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 2, 0), (3, 0, 0), (4, -2, 0), (5, -2, 0),
                                         (6, 0, 0)])
    cmds.select(bz + ".cv[3]")                                    # a bezierCurve anchor
    assert cmds.ls(sl=True) == [bz + ".cv[3]"]


def test_hidden_objects_stay_selected():
    _new()
    a = cmds.polyCube(n="boxA")[0]
    b = cmds.polyCube(n="boxB")[0]
    cmds.hide(b)
    cmds.select(a, b)
    assert cmds.ls(sl=True) == [a, b]
    bpy.ops.allset.visibility(action='TOGGLE', behaviour='INDEPENDENT')     # Display > Toggle Show/Hide
    assert not cmds.getAttr(a + ".visibility") and cmds.getAttr(b + ".visibility")
    assert cmds.ls(sl=True) == [a, b]
    cmds.select(b)
    assert cmds.ls(sl=True) == [b]


def test_select_all_by_type_and_hide_joints():
    _new()
    box = cmds.polyCube(n="box")[0]
    ball = cmds.polySphere(n="ball")[0]
    crv = cmds.curve(d=1, p=[(0, 0, 0), (1, 1, 0)])
    cmds.select(clear=True)
    ja = cmds.joint(n="ja", p=(0, 0, 0))
    jb = cmds.joint(n="jb", p=(0, 2, 0))
    cmds.select(clear=True)
    loc = cmds.spaceLocator(n="loc")[0]
    cmds.select(clear=True)
    bpy.ops.allset.select_all_by_type(type='JOINTS')
    assert sorted(cmds.ls(sl=True)) == [ja, jb]
    bpy.ops.allset.select_all_by_type(type='POLYGON_GEOMETRY')
    assert cmds.ls(sl=True) == [ball, box]                       # Maya: by name
    bpy.ops.allset.select_all_by_type(type='GEOMETRY')
    assert cmds.ls(sl=True) == sorted([ball, box, crv, loc])
    cmds.select(box)
    bpy.ops.allset.visibility(action='HIDE_UNSELECTED')
    assert not cmds.getAttr(ja + ".visibility") and cmds.getAttr(jb + ".visibility")    # the top joint only
    bpy.ops.allset.visibility(action='SHOW_ALL')
    assert cmds.getAttr(ja + ".visibility")
    bpy.ops.allset.visibility(action='HIDE_ALL')
    assert not cmds.getAttr(ja + ".visibility") and not cmds.getAttr(jb + ".visibility")


def test_delete_by_type_completeness():
    _new()
    t = cmds.spaceLocator(n="target")[0]
    a = cmds.polyCube(n="boxA")[0]
    b = cmds.polyCube(n="boxB")[0]
    cmds.pointConstraint(t, a)
    cmds.orientConstraint(t, b)
    cmds.select(t)
    cmds.delete(all=True, constraints=True)
    assert not cmds.ls(type="constraint")
    crv = cmds.curve(n="path", d=3, p=[(0, 0, 0), (3, 0, 0), (6, 2, 0), (9, 0, 0)])
    c = cmds.polyCube(n="mover")[0]
    cmds.pathAnimation(c, c=crv, startTimeU=1, endTimeU=24)
    cmds.delete(c, motionPaths=True)
    assert not cmds.ls(type="motionPath")
    assert not [o for o in bpy.data.objects if o.name.startswith("positionMarker")]
    cmds.setKeyframe(a, attribute="translateX", t=1, v=0)
    cmds.setKeyframe(a, attribute="translateX", t=10, v=4)
    cmds.setKeyframe(b, attribute="translateY", t=1, v=1)
    cmds.setKeyframe(b, attribute="translateY", t=10, v=1)
    assert sorted(cmds.ls(type="animCurve")) == ["boxA_translateX", "boxB_translateY"]
    cmds.delete(all=True, staticChannels=True)
    assert cmds.ls(type="animCurve") == ["boxA_translateX"]
    # Delete All by Type > Lattices / Nonlinears / IK Handles take their ffd base, handle and effector along
    cyl = cmds.polyCylinder(n="cyl", h=4, sy=8)[0]
    cmds.lattice(cyl, divisions=(2, 2, 2), objectCentered=True)
    cmds.nonLinear(cyl, type="bend", curvature=45)
    cmds.select(clear=True)
    j1 = cmds.joint(p=(0, 0, 0))
    cmds.joint(p=(0, 2, 1))
    j3 = cmds.joint(p=(0, 4, 0))
    cmds.ikHandle(sj=j1, ee=j3)
    cmds.select(clear=True)
    for kind in ('LATTICES', 'NONLINEARS', 'IK_HANDLES'):
        bpy.ops.allset.delete_by_type(type=kind, all=True)
    left = sorted(cmds.ls(dag=True, transforms=True))
    for gone in ("ffd1Base", "ffd1Lattice", "bend1Handle", "ikHandle1", "effector1"):
        assert gone not in left, (gone, left)
    assert not [m for m in bpy.data.objects[cyl].modifiers if m.type == 'LATTICE']


def test_duplicate_smart_transform_and_unparent():
    _new()
    c = cmds.polyCube(n="box")[0]
    d1 = cmds.duplicate(c)[0]
    cmds.move(2, 0, 0, d1, relative=True)
    cmds.select(d1)
    d2 = cmds.duplicate(smartTransform=True)[0]                   # no -st / -rr record yet: in place
    assert _close(cmds.getAttr(d2 + ".translate")[0], cmds.getAttr(d1 + ".translate")[0])
    g = cmds.group(c, n="grp")
    cmds.move(2, 1, 0, g)
    cmds.rotate(0, 45, 0, g)
    cmds.parent(c, world=True)                                    # world pose kept
    assert _close(cmds.getAttr(c + ".translate")[0], (2, 1, 0)) and _close(cmds.getAttr(c + ".rotate")[0],
                                                                            (0, 45, 0), 1e-3)


def test_misc_commands():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.addAttr(c, longName="speed", attributeType="double", keyable=True)
    cmds.addAttr(c, longName="gain", attributeType="double", keyable=True)
    cmds.deleteAttr(c, attribute="speed")
    assert cmds.listAttr(c, userDefined=True) == ["gain"]
    cmds.color(c, rgbColor=(1, 0, 0))
    assert cmds.getAttr(c + ".useObjectColor") == 2 and _close(cmds.getAttr(c + ".wireColorRGB")[0], (1, 0, 0))
    cmds.color(c, userDefined=3)
    assert [cmds.getAttr(c + ".useObjectColor"), cmds.getAttr(c + ".objectColor")] == [1, 2]
    dd = cmds.distanceDimension(sp=(0, 0, 0), ep=(3, 4, 0))
    assert dd == "distanceDimensionShape1" and abs(cmds.getAttr(dd + ".distance") - 5.0) < 1e-6
    ann = cmds.annotate(c, tx="hello", p=(0, 2, 0))
    assert ann == "annotationShape1 " and cmds.getAttr(ann + ".text") == "hello"
    cmds.playbackOptions(loop="oscillate")
    assert cmds.playbackOptions(q=True, loop=True) == "oscillate"
    cmds.playbackOptions(loop="continuous")
    b = cmds.polyCube(n="rot")[0]
    cmds.rotate(30, 45, 60, b)
    bpy.context.view_layer.update()
    m = bpy.data.objects[b].matrix_world.to_3x3().copy()
    cmds.xform(b, rotateOrder="zxy", preserve=True)
    bpy.context.view_layer.update()
    assert cmds.getAttr(b + ".rotateOrder") == 2
    assert all(abs(x - y) < 1e-5 for r1, r2 in zip(m, bpy.data.objects[b].matrix_world.to_3x3()) for x, y in
               zip(r1, r2))
    cmds.xform(b, ws=True, piv=(3, 1, 0))
    cmds.xform(b, zeroTransformPivots=True)
    assert _close(cmds.xform(b, q=True, ws=True, rp=True), cmds.getAttr(b + ".translate")[0])
    cam = cmds.camera(n="shot")
    assert cam == ["shot1", "shotShape1"]


def test_undo_redo():
    _new()
    cmds.undoInfo(state=True)
    try:
        assert cmds.undoInfo(q=True, state=True)
        c = cmds.polyCube(n="box")[0]
        cmds.move(3, 0, 0, c)
        cmds.move(0, 2, 0, c, relative=True)
        cmds.getAttr(c + ".translate")                            # a query is no undo step
        cmds.undo()
        assert _close(cmds.getAttr(c + ".translate")[0], (3, 0, 0))
        cmds.redo()
        assert _close(cmds.getAttr(c + ".translate")[0], (3, 2, 0))
    finally:
        cmds.undoInfo(state=False)
