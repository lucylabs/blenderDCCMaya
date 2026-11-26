"""Separate pivots through the kit's tools and files (parity 3305-3307, measured in mayapy):
xform -os -rp / -q -os -rp (the object-space point under the rotate pivot), parenting a turned child under a
non-uniformly scaled parent (Maya's shear split), FBX / Alembic import and export of rotatePivot / scalePivot /
their translates (and Alembic's shear), Rebuild Surface keeping degree 7, and Group under World with Center pivot."""

import os
import tempfile
from importlib import import_module

import bpy

import kit

UP_AXIS = 'Y'

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
owb = import_module(kit.MODULE + ".operators.option_windows_basic")
fit = import_module(kit.MODULE + ".operators.curves_math_fit")
preferences = import_module(kit.MODULE + ".preferences")


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _r(v, n=4):
    return [round(x, n) + 0.0 for x in v]


def _scene():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.xform(c, t=(2, 1, 0), ro=(0, 30, 15), s=(1, 2, 1))
    cmds.xform(c, os=True, rp=(0.5, 0.5, 0), sp=(0, -0.5, 0.25))
    k = cmds.polySphere(n="kid", r=0.3)[0]
    cmds.parent(k, c)
    cmds.xform(k, t=(0, 1, 0))
    cmds.select(clear=True)
    return c, k


def _pivots(name):
    return {a: _r(cmds.getAttr(name + "." + a)[0]) for a in
            ("translate", "rotatePivot", "scalePivot", "rotatePivotTranslate", "scalePivotTranslate", "shear")}


def test_xform_os_rotate_pivot_and_parent_shear():
    _scene()
    p = _pivots("box")
    assert p["rotatePivot"] == [0.5, 1.0, 0.0], p
    assert p["rotatePivotTranslate"] == [-0.3406, 0.078, -0.25], p
    assert p["scalePivotTranslate"] == [0.0, -0.5, 0.0], p
    assert _r(cmds.xform("box", q=True, os=True, rp=True)) == [0.5, 0.5, 0.0]
    assert _r(cmds.xform("box", q=True, ws=True, rp=True)) == [2.1594, 2.078, -0.25]
    k = _pivots("kid")
    assert k["shear"] == [0.375, 0.0, 0.0], k
    assert _r(cmds.getAttr("kid.rotate")[0]) == [4.384, -29.7075, -8.794]
    assert _r(cmds.xform("kid", q=True, ws=True, t=True)) == [1.4824, 2.9319, 0.0]


def _roundtrip(fmt):
    _scene()
    want = {n: (_pivots(n), _r(cmds.xform(n, q=True, ws=True, rp=True)), _r(cmds.xform(n, q=True, ws=True, sp=True)))
            for n in ("box", "kid")}
    path = os.path.join(tempfile.mkdtemp(), "piv." + fmt.lower())
    assert 'FINISHED' in bpy.ops.allset.file_export_all('EXEC_DEFAULT', filepath=path, export_type=fmt,
                                                         maya_conversion=True)
    _new()
    bpy.ops.allset.file_import(filepath=path)
    return want


def test_fbx_round_trip_keeps_separate_pivots():
    want = _roundtrip('FBX')
    got = _pivots("box")
    for a in ("translate", "rotatePivot", "scalePivot", "rotatePivotTranslate", "scalePivotTranslate"):
        assert got[a] == want["box"][0][a], (a, got, want)
    assert _r(cmds.xform("box", q=True, ws=True, sp=True)) == want["box"][2]


def test_abc_round_trip_keeps_pivots_and_shear():
    # Maya Units (1 BU = 1 cm, the artist's setting): the Alembic stack is written at scale 1
    prefs = preferences.get()
    prefs.maya_units = True
    try:
        _abc_round_trip()
    finally:
        prefs.maya_units = False


def _abc_round_trip():
    want = _roundtrip('ABC')
    for n in ("box", "kid"):
        got = _pivots(n)
        for a in ("translate", "rotatePivot", "scalePivot", "rotatePivotTranslate", "scalePivotTranslate", "shear"):
            assert got[a] == want[n][0][a], (n, a, got, want)
        assert _r(cmds.xform(n, q=True, ws=True, rp=True)) == want[n][1]


def test_rebuild_surface_keeps_degree_seven():
    _new()
    s = cmds.nurbsPlane(n="sheet", u=4, v=4, w=4, ax=(0, 1, 0), ch=False)[0]
    cmds.rebuildSurface(s, rpo=True, rt=0, su=2, sv=3, du=7, dv=7, kr=0, dir=2, ch=False)
    assert cmds.getAttr(s + ".degreeU") == 7 and cmds.getAttr(s + ".degreeV") == 7


def test_degree_elevating_fit_space():
    # 3 -> 7 over 4 -> 2 spans: knots at the multiplicity of the degree-elevated curves (m + 7 - degree)
    knots = [0.0, 0.0, 0.0, 0.25, 0.5, 0.75, 1.0, 1.0, 1.0]
    line = [(0.0, 0.0, 0.0), (1.0, 2.0, 0.0), (2.0, -1.0, 0.0), (3.0, 0.5, 0.0), (4.0, 0.0, 0.0), (5.0, 1.0, 0.0),
            (6.0, 0.0, 0.0)]
    lines, new = fit.rebuild_lines([line], knots, 3, 2, 7)
    assert len(lines[0]) == 9 and len(new) == 15


def test_group_under_world_center_pivot_window():
    _new()
    a = cmds.polyCube(n="box")[0]
    b = cmds.polySphere(n="ball")[0]
    cmds.move(1, 0, 0, a)
    cmds.move(0, 2, -1, b)
    cmds.group(a, b, n="outer")
    cmds.xform("outer", t=(3, 1, 0), ro=(0, 30, 0), s=(2, 2, 2))
    ws = {n: _r(cmds.xform(n, q=True, ws=True, t=True)) for n in ("box", "ball")}
    cmds.select(a, b)
    owb._run_group(bpy.context, {"group_under": "World", "pivot": "Center", "preserve": True})
    g = cmds.ls(sl=True)[0]
    assert cmds.listRelatives(g, parent=True) is None
    assert _r(cmds.getAttr(g + ".translate")[0]) == [0.0, 0.0, 0.0]
    assert _r(cmds.getAttr(g + ".rotate")[0]) == [0.0, 0.0, 0.0]
    assert {n: _r(cmds.xform(n, q=True, ws=True, t=True)) for n in ("box", "ball")} == ws
