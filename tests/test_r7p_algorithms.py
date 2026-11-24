"""Maya algorithms found through maya.cmds probes (parity round 7, parity/probes p41-p47, a58-a59): Sweep Mesh's
Precision interpolation (rings per run of spans, ring spacing, true tangents, Maya's edge order, the node left
selected) and Quaternion Cubic rotation interpolation (Shoemake's spherical Bezier). Values from Maya 2027.3."""

import math
from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
gc = import_module(kit.MODULE + ".operators.graph_curves_203")
sweep = import_module(kit.MODULE + ".operators.sweep_mesh")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _euler_quat(deg, order='XYZ'):
    from mathutils import Euler
    return tuple(Euler([math.radians(a) for a in deg], order).to_quaternion())


def _angle_deg(q):
    return math.degrees(2.0 * math.acos(max(-1.0, min(1.0, abs(q[0])))))


def test_quaternion_cubic_is_shoemakes_bezier():
    # one axis, keys 0 / 90 / 180 deg at frames 0 / 10 / 20: Maya rotateZ 2.469375 at 0.5, 5.355 at 1, 12.24 at 2
    qs = gc.continuous([_euler_quat((0, 0, a)) for a in (0, 90, 180)])
    f = gc.segment_function(qs, "SQUAD")
    for s, maya in ((0.05, 2.4693750126), (0.1, 5.3550000225), (0.2, 12.2400000387)):
        assert abs(_angle_deg(f(0, s)) - maya) < 1e-6, (s, _angle_deg(f(0, s)))
    # the ends and the keys are met
    assert max(abs(a - b) for a, b in zip(f(0, 0.0), qs[0])) < 1e-9
    assert max(abs(a - b) for a, b in zip(f(1, 1.0), qs[2])) < 1e-9


def test_rotation_interpolation_quaternion_squad_values():
    _new()
    c = cmds.polyCube(n="box")[0]
    for t, (x, y) in ((1, (0, 0)), (12, (90, 45)), (24, (30, 120))):
        cmds.setKeyframe(c, attribute="rotateX", t=t, v=x)
        cmds.setKeyframe(c, attribute="rotateY", t=t, v=y)
        cmds.setKeyframe(c, attribute="rotateZ", t=t, v=0)
    cmds.rotationInterpolation(c + ".rotateX", c + ".rotateY", c + ".rotateZ", convert="quaternionSquad")
    got = cmds.getAttr(c + ".rotate", time=6)[0]
    maya = (38.8214, 13.6778, -10.7908)                               # Maya 2027.3 (parity row 1431)
    assert all(abs(a - b) < 1e-3 for a, b in zip(got, maya)), got


def test_sweep_precision_rings_on_a_circle():
    _new()
    cmds.loadPlugin("sweep", quiet=True)
    crv = cmds.circle(n="path", nr=(0, 1, 0), r=3)[0]
    cmds.select(crv)
    bpy.ops.allset.sweep_mesh()
    ob = bpy.data.objects["sweep1"]
    md = ob.modifiers[0]
    assert sweep.get(md, "Interpolation Mode") == 3                  # Maya's default: Precision 75
    bpy.context.view_layer.update()
    me = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
    # runs 0 | 1-4 | 5-7 | 8 of the 8 spans: 1 + 4 + 4 + 1 segments, the seam ring repeated (Maya 88 / 168 / 80)
    assert (len(me.vertices), len(me.edges), len(me.polygons)) == (88, 168, 80)
    # Maya's edge ids: face by face, corner by corner (face 0 = 0 1 9 8: edges 0-1, 1-9, 9-8, 8-0)
    assert [tuple(sorted(e.vertices)) for e in me.edges[:5]] == [(0, 1), (1, 9), (8, 9), (0, 8), (1, 2)]
    assert cmds.ls(sl=True) == ["sweepMeshCreator1"] and cmds.nodeType("sweepMeshCreator1") == "sweepMeshCreator"


def test_sweep_precision_spacing():
    # h(precision) through Maya's measured points: 100 at 0, 50 at 20, 1 at 80, 0.01 at 100; 75 -> 1.659
    a, b, c = sweep.H_CUBIC

    def h(p):
        x = p / 100.0
        return ((a * x + b) * x + c) * x + 100.0
    for p, maya in ((0, 100.0), (20, 50.0), (80, 1.0), (100, 0.01), (75, 1.658973), (50, 11.716668)):
        assert abs(h(p) - maya) < 1e-3 * max(1.0, maya), (p, h(p))
