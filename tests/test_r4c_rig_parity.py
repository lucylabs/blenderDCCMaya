"""Maya parity round 4, rigging (parity scenarios 957-987, 1042): joint labels and preferredAngle from script,
insertJoint / disconnectJoint / connectJoint / reroot, dagPose, jointDisplayScale, skinCluster -ai / -ri, skinPercent
-resetToDefault, Smooth Skin Weights, ikHandle -e / -q and the spline solver, pointOnPolyConstraint,
pointCurveConstraint, nonLinear flare -curve, pathAnimation's command axes. Expected values are Maya 2027's (parity
goldens)."""

from importlib import import_module

import bpy

import kit

UP_AXIS = 'Y'

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _close(a, b, tol=1e-3):
    return all(abs(x - y) <= tol for x, y in zip(a, b))


def _chain(*points, prefix="j"):
    cmds.select(clear=True)
    out = [cmds.joint(p=p, n="%s%d" % (prefix, i + 1)) for i, p in enumerate(points)]
    cmds.select(clear=True)
    return out


def _limb():
    j1, j2, j3 = _chain((0, 0, 0), (0, 2, 0), (0, 4, 0))
    m = cmds.polyCylinder(n="limb", r=0.5, h=4, sx=6, sy=4)[0]
    cmds.move(0, 2, 0, m)            # moved just before the bind: weighed where it is now
    sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True, n="skin")[0]
    return j1, j2, j3, m, sc


def test_joint_labels_by_script():
    _new()
    j1, j2 = _chain((0, 0, 0), (0, 2, 0))
    cmds.setAttr(j1 + ".side", 2)
    cmds.setAttr(j2 + ".type", 18)
    cmds.setAttr(j2 + ".otherType", "wing", type="string")
    assert cmds.getAttr(j1 + ".side") == 2 and cmds.getAttr(j2 + ".type") == 18
    assert cmds.getAttr(j2 + ".otherType") == "wing" and cmds.getAttr(j1 + ".side") == 2


def test_preferred_angle_set_and_assume():
    """971 / 972: -setPreferredAngles stores the rotate values; setAttr .preferredAngle then
    -assumePreferredAngles turns the joint there."""
    _new()
    j1, j2, j3 = _chain((0, 0, 0), (0, 2, 1), (0, 4, 0))
    cmds.rotate(0, 0, 30, j2)
    cmds.joint(j1, edit=True, setPreferredAngles=True, children=True)
    assert _close(cmds.getAttr(j2 + ".preferredAngle")[0], (0, 0, 30))
    cmds.setAttr(j2 + ".preferredAngle", 0, 0, 40, type="double3")
    cmds.rotate(0, 0, 5, j2)
    cmds.joint(j1, edit=True, assumePreferredAngles=True, children=True)
    assert _close(cmds.getAttr(j2 + ".rotate")[0], (0, 0, 40))
    assert _close(cmds.xform(j3, q=True, ws=True, t=True), (-1.2856, 3.5321, 0))


def test_insert_disconnect_reroot():
    _new()
    j1, j2, j3 = _chain((0, 0, 0), (0, 2, 1), (0, 4, 0))
    new = cmds.insertJoint(j1)                                      # 962
    assert new == "joint1" and cmds.listRelatives(j1, children=True) == ["joint1"]
    assert cmds.listRelatives(j2, parent=True) == ["joint1"]
    _new()
    j1, j2, j3 = _chain((0, 0, 0), (0, 2, 1), (0, 4, 0))
    assert cmds.disconnectJoint(j2) == "|j1|joint1"                 # 966
    assert cmds.listRelatives(j2, parent=True) is None
    assert _close(cmds.xform("joint1", q=True, ws=True, t=True), (0, 2, 1))
    _new()
    j1, j2, j3 = _chain((0, 0, 0), (0, 2, 1), (0, 4, 0))
    cmds.reroot(j2)                                                 # 967
    assert cmds.listRelatives(j1, parent=True) == ["j2"] and cmds.listRelatives(j2, parent=True) is None
    assert _close(cmds.getAttr(j1 + ".translate")[0], (0, -2, -1))
    assert _close(cmds.xform(j3, q=True, ws=True, t=True), (0, 4, 0))


def test_connect_joint_modes():
    """964 / 965: connect mode moves k1 onto j3 under j2; parent mode puts k1 under j3 where it is."""
    for mode, parent, t in (("connectMode", "j2", (0, 2, -1)), ("parentMode", "j3", (2, 1, 0))):
        _new()
        _chain((0, 0, 0), (0, 2, 1), (0, 4, 0))
        k1, _k2 = _chain((2, 5, 0), (4, 5, 0), prefix="k")
        cmds.connectJoint(k1, "j3", **{mode: True})
        assert cmds.listRelatives(k1, parent=True) == [parent], mode
        assert _close(cmds.getAttr(k1 + ".translate")[0], t), mode
        assert _close(cmds.getAttr("k2.translate")[0], (2, 0, 0)), mode


def test_dag_pose_and_joint_size():
    _new()
    j1, j2, j3, m, sc = _limb()
    assert cmds.dagPose(j1, q=True, bindPose=True) == ["bindPose1"]
    cmds.rotate(0, 0, 30, j2)
    assert cmds.dagPose(j1, q=True, atPose=True) is False
    cmds.dagPose(j1, restore=True, g=True, bindPose=True)           # 976
    assert _close(cmds.getAttr(j2 + ".rotate")[0], (0, 0, 0))
    cmds.jointDisplayScale(2.0)                                     # 1042
    assert cmds.jointDisplayScale(q=True) == 2.0


def test_skin_influences_reset_smooth_normalize():
    _new()
    j1, j2, j3, m, sc = _limb()
    assert _close(cmds.skinPercent(sc, m + ".vtx[0]", q=True, value=True), (0.9966, 0.0034, 0), 1e-4)
    j4 = cmds.joint(p=(2, 2, 0), n="j4")
    cmds.select(clear=True)
    cmds.skinCluster(sc, edit=True, addInfluence=j4, weight=0)      # 978
    assert cmds.skinCluster(sc, q=True, influence=True) == ["j1", "j2", "j3", "j4"]
    assert _close(cmds.skinPercent(sc, m + ".vtx[12]", q=True, value=True), (0.5, 0.5, 0, 0))
    cmds.skinCluster(sc, edit=True, removeInfluence=j4)
    cmds.skinPercent(sc, m + ".vtx[0:5]", transformValue=[(j3, 1.0)])
    cmds.skinPercent(sc, m + ".vtx[0:5]", resetToDefault=True)      # 981
    assert _close(cmds.skinPercent(sc, m + ".vtx[0]", q=True, value=True), (0.9966, 0.0034, 0), 1e-4)
    cmds.select(m + ".vtx[*]")
    bpy.ops.allset.smooth_skin_weights()                            # 977
    assert _close(cmds.skinPercent(sc, m + ".vtx[12]", q=True, value=True), (0.4981, 0.5, 0.0019), 1e-4)
    assert _close(cmds.skinPercent(sc, m + ".vtx[0]", q=True, value=True), (0.99445, 0.00555, 0), 1e-4)


def test_force_normalize_after_weight_over_one():
    """985: post normalization, -tv j1 2 without normalizing, then -forceNormalizeWeights."""
    _new()
    j1, j2, j3, m, sc = _limb()
    cmds.setAttr(sc + ".normalizeWeights", 2)
    cmds.skinPercent(sc, m + ".vtx[0]", transformValue=[(j1, 2.0)], normalize=False)
    cmds.skinCluster(sc, edit=True, forceNormalizeWeights=True)
    assert _close(cmds.skinPercent(sc, m + ".vtx[0]", q=True, value=True), (0.9983, 0.0017, 0), 1e-4)


def test_ik_spline_handle_and_edit():
    """970: auto curve, the chain follows a moved CV; 973: -e -disableHandles is Ik Blend 0; -q flags."""
    _new()
    js = _chain(*[(0, 2 * i, 0) for i in range(4)], prefix="s")
    out = cmds.ikHandle(sj=js[0], ee=js[3], solver="ikSplineSolver", n="spik")
    assert out == ["spik", "effector1", "curve1"]
    cmds.move(2, 0, 0, out[2] + ".cv[3]", relative=True)
    assert _close(cmds.xform(js[3], q=True, ws=True, t=True), (1.6445, 5.6211, 0))
    assert _close(cmds.xform("spik", q=True, ws=True, t=True), (1.6445, 5.6211, 0))
    assert cmds.ikHandle("spik", q=True, solver=True) == "ikSplineSolver"
    assert cmds.ikHandle("spik", q=True, curve=True) == "curve1"
    _new()
    j1, j2, j3 = _chain((0, 0, 0), (0, 2, 1), (0, 4, 0))
    ik = cmds.ikHandle(sj=j1, ee=j3, n="ikh")[0]
    cmds.select(ik)
    cmds.ikHandle(edit=True, disableHandles=True)
    assert cmds.getAttr(ik + ".ikBlend") == 0
    cmds.ikHandle(edit=True, enableHandles=True)
    assert cmds.getAttr(ik + ".ikBlend") == 1
    assert cmds.ikHandle(ik, q=True, startJoint=True) == "j1"


def test_point_on_poly_and_point_on_curve():
    _new()
    p = cmds.polyPlane(n="p", w=4, h=4, sx=2, sy=2)[0]
    cmds.move(1, 2, 0, p)
    loc = cmds.spaceLocator(n="loc")[0]
    assert cmds.pointOnPolyConstraint(p + ".vtx[2]", loc) == ["loc_pointOnPolyConstraint1"]
    assert _close(cmds.xform(loc, q=True, ws=True, t=True), (-1, 2, 2))     # Maya: the node's UV 0 0 (986)
    _new()
    crv = cmds.curve(n="crv", d=3, ep=[(0, 0, 0), (2, 0, 0), (4, 0, 0), (6, 0, 0)])
    res = cmds.pointCurveConstraint(crv + ".ep[1]", ch=True)
    assert res == ["locator1", "leastSquaresModifier1"]
    cmds.move(0, 2, 0, res[0], relative=True)
    bpy.context.view_layer.update()
    got = [cmds.pointPosition("%s.cv[%d]" % (crv, i), world=True) for i in (1, 2, 3)]
    for g, want in zip(got, [(0.6667, 1.1610, 0), (2, 2.7090, 0), (4, 0.7740, 0)]):
        assert _close(g, want), got


def test_flare_curve_and_path_axes():
    _new()
    cyl = cmds.polyCylinder(n="cyl", r=0.5, h=4, sx=6, sy=8)[0]
    out = cmds.nonLinear(cyl, type="flare", curve=0.5)              # 957
    assert out == ["flare1", "flare1Handle"]
    assert _close(cmds.pointPosition(cyl + ".vtx[26]", world=True), (-0.75, 0, 0))
    _new()
    crv = cmds.curve(n="path", d=3, p=[(0, 0, 0), (3, 0, 0), (6, 2, 0), (9, 0, 0)])
    c = cmds.polyCube(n="box")[0]
    cmds.pathAnimation(c, c=crv, follow=True, startTimeU=1, endTimeU=24)    # 987: front Y, up Z
    cmds.currentTime(12)
    assert _close(cmds.getAttr(c + ".rotate")[0], (-79.4485, -90, 0), 1e-2)
