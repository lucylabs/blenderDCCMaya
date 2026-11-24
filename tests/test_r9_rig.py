"""Maya parity batch 9, rigging (parity scenarios 1150-1160): Set Rest Position and the constraint node's
restTranslate / restRotate, controller (Tag As Controller / Parent Controller) on curve controls, subcharacter sets
(character -add <character>), and the Skeleton > Joint Labelling runtime commands as shim commands. Expected values
are Maya 2027's (parity goldens)."""

from importlib import import_module

import kit

UP_AXIS = 'Y'

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _close(a, b, tol=1e-3):
    return all(abs(x - y) <= tol for x, y in zip(a, b))


def test_set_rest_position_rest_translate():
    """1150: SetRestPosition on a parent-constrained cube; restTranslate = its own translate (0 0 0)."""
    _new()
    t = cmds.spaceLocator(n="tgt")[0]
    c = cmds.polyCube(n="box")[0]
    cmds.move(2, 1, 0, t)
    con = cmds.parentConstraint(t, c, mo=True)[0]
    cmds.select(c)
    cmds.SetRestPosition()
    assert _close(cmds.getAttr(con + ".restTranslate")[0], (0, 0, 0))
    assert _close(cmds.getAttr(con + ".restRotate")[0], (0, 0, 0))
    assert cmds.objExists(con + ".restTranslate")
    cmds.setAttr(con + ".restTranslateX", 3)
    assert abs(cmds.getAttr(con + ".restTranslateX") - 3) < 1e-4


def test_point_constraint_has_no_rest_rotate():
    _new()
    t = cmds.spaceLocator(n="tgt")[0]
    c = cmds.polyCube(n="box")[0]
    con = cmds.pointConstraint(t, c)[0]
    try:
        cmds.getAttr(con + ".restRotate")
    except ValueError:
        pass
    else:
        raise AssertionError("pointConstraint has no restRotate")


def test_controller_tag_and_parent():
    """1151 / 1152: tag, then parent ctrlB under ctrlA; -q -parent is the parent's tag node, -q -children the
    child controls; the parent is selected after -p."""
    _new()
    a = cmds.circle(n="ctrlA")[0]
    b = cmds.circle(n="ctrlB")[0]
    cmds.controller(a)
    assert cmds.controller(a, isController=True) is None          # Maya: only answers with -q
    assert cmds.controller(a, q=True, isController=True) is True
    cmds.controller(b)
    cmds.controller(b, a, p=True)
    assert cmds.controller(b, q=True, parent=True) == "ctrlA_tag"
    assert cmds.controller(a, q=True, children=True) == ["ctrlB"]
    assert cmds.ls(selection=True) == ["ctrlA"]
    assert sorted(cmds.controller(q=True, allControllers=True)) == ["ctrlA_tag", "ctrlB_tag"]
    cmds.controller(b, u=True)
    assert cmds.controller(b, q=True, parent=True) is None


def test_subcharacter_add():
    """1153: character(sub, add=parent) makes sub a subcharacter; it keeps its own members."""
    _new()
    a = cmds.polyCube(n="boxA")[0]
    b = cmds.polyCube(n="boxB")[0]
    ch = cmds.character(a + ".translateX", a + ".translateY", name="hero")
    sub = cmds.character(b + ".rotateY", name="arm")
    assert cmds.character(sub, add=ch) == "hero"
    assert sorted(cmds.character(ch, q=True)) == ["arm", "boxA.translateX", "boxA.translateY"]
    assert sorted(cmds.character(sub, q=True)) == ["boxB.rotateY"]
    cmds.character(sub, remove=ch)
    assert sorted(cmds.character(ch, q=True)) == ["boxA.translateX", "boxA.translateY"]


def test_character_created_from_character():
    _new()
    b = cmds.polyCube(n="boxB")[0]
    sub = cmds.character(b + ".rotateY", name="arm")
    top = cmds.character(sub, name="body")
    assert cmds.character(top, q=True) == ["arm"]
    try:
        cmds.character(top, add=sub)                 # a loop
    except RuntimeError:
        pass
    else:
        raise AssertionError("a character can't go below its own subcharacter")


def test_joint_label_runtime_commands():
    """1158-1160: ShowAllLabels / HideAllLabels / ToggleSelectedLabels as shim commands."""
    _new()
    cmds.select(clear=True)
    r = cmds.joint(n="root", p=(0, 0, 0))
    la = cmds.joint(n="L_arm", p=(2, 0, 0))
    cmds.select(clear=True)
    cmds.ShowAllLabels()
    assert cmds.getAttr(r + ".drawLabel") and cmds.getAttr(la + ".drawLabel")
    cmds.HideAllLabels()
    assert not cmds.getAttr(r + ".drawLabel")
    cmds.select(la)
    cmds.ToggleSelectedLabels()
    assert cmds.getAttr(la + ".drawLabel") and not cmds.getAttr(r + ".drawLabel")
