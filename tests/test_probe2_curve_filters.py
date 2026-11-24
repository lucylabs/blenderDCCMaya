"""filterCurve -filter simplify / butterworth and Smart Bevel's default width, against Maya 2027 results recorded by
the parity probes (parity/probes p14, p19-p24)."""

from importlib import import_module

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")
anim2 = import_module(kit.MODULE + ".command_line.cmds_anim_ops2")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _keys(c, vals, tan="auto"):
    for i, v in enumerate(vals):
        cmds.setKeyframe(c, attribute="translateX", t=i + 1, v=v, itt=tan, ott=tan)


def test_simplify_keep_matches_maya_cases():
    k = anim2.simplify_keep
    # p22: a value-only sweep (default tolerance 0.001 x value range)
    assert k([1.0, 3.0, 4.0, 5.549, 6.678, 8.678, 9.678, 12.678, 14.678],
             [-0.0194, 0.5093, 0.5157, 0.5288, 1.0072, 0.9909, 0.4747, 0.0258, 0.4594], 0.001, 0.0, 24) == list(range(9))
    assert k([1.0, 2.0, 3.0, 6.0, 6.5, 8.5, 10.5, 11.5, 12.0],
             [1.288, -0.1, 1.064, -1.759, 0.003, 0.175, -0.496, -1.412, 0.695], 0.3, 0.0, 24) == [0, 1, 2, 3, 4, 7, 8]
    # time tolerance: runs of keys closer than 0.05 s / 0.1 s
    assert k([1.0, 4.0, 7.0, 8.0, 11.0, 12.0, 14.0, 14.5],
             [-0.85, 0.953, -0.408, 1.667, -0.014, -1.335, -0.393, -0.889], 0.01, 0.05, 24) == [0, 1, 3, 5, 7]
    assert k([1.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 9.542, 10.542],
             [-1.417, 0.138, 0.439, -0.726, -1.498, 1.437, 1.801, 0.62, 0.959], 0.1, 0.1, 24) == [0, 4, 8]
    bump = [t * 0.5 + (2.0 if t == 10 else 0.0) for t in range(1, 21)]
    assert k(list(range(1, 21)), bump, 0.001, 0.05, 24) == [0, 9, 12, 19]
    # three keys: the middle one goes when the next key is closer than the time tolerance
    assert k([1, 2, 3], [0, 1, 0], 0.001, 0.05, 24) == [0, 2]
    assert k([1, 3, 5], [0, 1, 0], 0.001, 0.05, 24) == [0, 1, 2]


def test_simplify_through_filter_curve():
    _new()
    c = cmds.polyCube(n="box")[0]
    _keys(c, [t * 0.5 + (2.0 if t == 10 else 0.0) for t in range(1, 21)])
    cmds.filterCurve(c, filter="simplify", timeTolerance=0.05)
    assert cmds.keyframe(c, attribute="translateX", q=True, timeChange=True) == [1, 10, 13, 20]
    _new()
    c = cmds.polyCube(n="box")[0]
    _keys(c, [0, 0.4, 1.1, 1.3, 2.2, 2.0, 3.1, 3.4, 4.6, 4.2, 5.0, 5.3, 6.4, 6.1, 7.0, 7.6, 8.2, 8.0, 9.1, 9.5])
    cmds.filterCurve(c, filter="simplify")          # Maya's defaults drop only the key on a straight line (16)
    assert cmds.keyframe(c, attribute="translateX", q=True, timeChange=True) == [t for t in range(1, 21) if t != 16]


def test_butterworth_linear_impulse_matches_maya():
    _new()
    c = cmds.polyCube(n="box")[0]
    imp = [0.0] * 21
    imp[10] = 1.0
    _keys(c, imp, "linear")
    cmds.filterCurve(c + ".translateX", filter="butterworth")
    got = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
    maya = [0.0, 0.00018096, 0.001300092, -0.001384569, -0.004579819, 0.007768685, 0.014099561, -0.039010044,
            -0.026227932, 0.279864628, 0.536543627, 0.279864628, -0.026227932, -0.039010044, 0.014099561,
            0.007768685, -0.004579819, -0.001384569, 0.001300092, 0.00018096, 0.0]
    assert len(got) == 21 and max(abs(a - b) for a, b in zip(got, maya)) < 1e-6
    _new()
    c = cmds.polyCube(n="box")[0]
    _keys(c, [float(i) for i in range(21)], "linear")    # a straight line stays as it is
    cmds.filterCurve(c + ".translateX", filter="butterworth", samplingRate=48)
    got = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
    assert len(got) == 41 and max(abs(v - i * 0.5) for i, v in enumerate(got)) < 1e-6


def test_smart_bevel_default_width():
    sb = import_module(kit.MODULE + ".operators.smart_bevel")
    import bmesh
    for size, want in ((1.0, 0.19), (2.0, 0.38)):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=size)
        bm.edges.ensure_lookup_table()
        e = bm.edges[0]
        assert abs(sb.auto_inset([e]) - want) < 1e-6
        bm.free()
