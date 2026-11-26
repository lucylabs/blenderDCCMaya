"""Maya ASCII gaps (parity 3554-3559): File > Open Scene opens a .ma; a blendShape + skinCluster stack, constraints,
NURBS surfaces and references are written and read back; the replay flags polyExtrudeFacet -lsx / -lsy, move -ls,
spaceLocator -p; Slow / Fast tangents (30 / 60 degrees per second, measured in mayapy 2027.3); the NURBS sphere's
CVs about an X axis (CV 1 at -90 degrees for every section count)."""

import math
import os
import tempfile
from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
ma_io = import_module(kit.MODULE + ".mel.ma_io")
ma_file = import_module(kit.MODULE + ".mel.ma_file")

DIR = tempfile.mkdtemp(prefix="gaps_ma_")
UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _round_trip(name):
    path = os.path.join(DIR, name + ".ma")
    ma_io.export_ma(path)
    ma_io.open_ma(path)
    return path


def _pts(name):
    return [tuple(round(c, 4) for c in cmds.pointPosition(f"{name}.vtx[{i}]", w=True))
            for i in range(cmds.polyEvaluate(name, v=True))]


def test_open_scene_lists_and_opens_ma():
    _new()
    cmds.polyCube(n="opened")
    path = os.path.join(DIR, "open_me.ma")
    ma_io.export_ma(path)
    _new()
    op = bpy.ops.allset.open_scene
    assert "*.ma" in op.get_rna_type().properties["filter_glob"].default
    assert op('EXEC_DEFAULT', filepath=path) == {'FINISHED'}
    assert cmds.objExists("opened")


def test_deformer_stack_round_trip():
    _new()
    b = cmds.polyCube(n="body", sx=2, sy=2, sz=2)[0]
    t = cmds.duplicate(b, n="tgt")[0]
    cmds.move(0, 0.5, 0, t + ".vtx[0:5]", r=True)
    cmds.select(clear=True)
    j1 = cmds.joint(n="j1", p=(0, -1, 0))
    j2 = cmds.joint(n="j2", p=(0, 1, 0))
    cmds.select(clear=True)
    bs = cmds.blendShape(t, b, n="bs")[0]
    cmds.setAttr(bs + ".tgt", 0.5)
    cmds.skinCluster(j1, j2, b, n="sk")
    cmds.delete(t)
    cmds.rotate(0, 0, 30, j2)
    before = _pts("body")
    path = _round_trip("stack")
    text = open(path).read()
    assert 'connectAttr "bs.og[0]" "sk.ip[0].ig";' in text and 'connectAttr "sk.og[0]" "bodyShape.i";' in text
    assert cmds.ls(type="skinCluster") and cmds.ls(type="blendShape")
    assert _pts("body") == before


def test_constraints_round_trip():
    _new()
    a = cmds.polyCube(n="drv")[0]
    cmds.move(1, 2, 3, a)
    cmds.rotate(10, 20, 30, a)
    cmds.scale(1, 2, 1, a)
    o = cmds.polySphere(n="pc")[0]
    cmds.move(5, 0, 0, o)
    cmds.parentConstraint(a, o, mo=True, n="pcon")
    p = cmds.polyCone(n="pt")[0]
    cmds.pointConstraint(a, p, offset=(0, 1, 0), w=0.5)
    m = cmds.polyTorus(n="aim")[0]
    cmds.aimConstraint(a, m, aim=(0, 1, 0), u=(1, 0, 0), wut="scene")
    want = {n: [round(x, 3) for x in cmds.xform(n, q=True, ws=True, m=True)] for n in ("pc", "pt", "aim")}
    path = _round_trip("cons")
    assert "createNode parentConstraint" in open(path).read()
    assert cmds.ls(type="parentConstraint") == ["pcon"]
    assert cmds.parentConstraint("pcon", q=True, tl=True) == ["drv"]
    for n, m_ in want.items():
        assert [round(x, 3) for x in cmds.xform(n, q=True, ws=True, m=True)] == m_, n
    cmds.move(0, 1, 0, "drv", r=True)        # still constrained (one target: its weight normalised to 1)
    assert abs(cmds.xform("pt", q=True, ws=True, t=True)[1] - want["pt"][13] - 1.0) < 1e-3


def test_nurbs_surface_cc_round_trip():
    _new()
    cmds.nurbsPlane(n="npc", u=1, v=2, w=2, ax=(0, 1, 0), ch=False)
    cmds.sphere(n="nsc", s=4, nsp=2, ch=False)
    cvs = {n: cmds.pointPosition(f"{n}.cv[1][2]", w=True) for n in ("npc", "nsc")}
    path = _round_trip("surf")
    text = open(path).read()
    assert '-type "nurbsSurface"' in text and "3 3 0 2 no" in text
    for n, p in cvs.items():
        assert [round(x, 4) for x in cmds.pointPosition(f"{n}.cv[1][2]", w=True)] == [round(x, 4) for x in p], n


def test_cc_parser_maya_order():
    from importlib import import_module as im
    ms = im(kit.MODULE + ".mel.ma_surfaces")
    vals = "3 3 0 0 no 6 0 0 0 1 1 1 7 0 0 0 0.5 1 1 1 20".split() + [str(i) for i in range(60)]
    d = ms.parse_cc(vals)
    assert len(d["cvs"]) == 4 and len(d["cvs"][0]) == 5 and d["cvs"][0][1] == [3.0, 4.0, 5.0]


def test_sphere_cvs_about_x_axis():
    _new()
    for s in (4, 5, 6, 7, 8, 10):
        n = cmds.sphere(s=s, nsp=2, ch=False)[0]
        ang = [math.degrees(math.atan2(p[2], p[1])) for p in
               (cmds.pointPosition("%s.cv[1][%d]" % (n, j), l=True) for j in range(s))]
        for j, a in enumerate(ang):
            want = -90.0 - (j - 1) * 360.0 / s
            assert abs((a - want + 180.0) % 360.0 - 180.0) < 1e-3, (s, j, a)


def test_reference_of_ma_with_edit():
    _new()
    b = cmds.polyCube(n="refbox")[0]
    cmds.move(0, 1, 0, b)
    src = os.path.join(DIR, "src_ref.ma")
    ma_io.export_ma(src)
    main = os.path.join(DIR, "main_ref.ma")
    with open(main, "w") as fh:
        fh.write('//Maya ASCII 2027 scene\n'
                 f'file -rdi 1 -ns "prop" -rfn "propRN" -typ "mayaAscii" "{src}";\n'
                 f'file -r -ns "prop" -dr 1 -rfn "propRN" -typ "mayaAscii" "{src}";\n'
                 'requires maya "2027";\ncurrentUnit -l centimeter -a degree -t film;\n'
                 'createNode reference -n "propRN";\n\tsetAttr ".ed" -type "dataReferenceEdits" \n'
                 '\t\t"propRN"\n\t\t"propRN" 0\n\t\t"propRN" 1\n'
                 '\t\t2 "|prop:refbox" "translate" " -type \\"double3\\" 2 1 0";\n')
    _new()
    ma_io.open_ma(main)
    assert cmds.objExists("prop:refbox")
    assert [round(x, 4) for x in cmds.getAttr("prop:refbox.translate")[0]] == [2.0, 1.0, 0.0]


def test_replay_flags():
    _new()
    c = cmds.polyCube(n="ext")[0]
    cmds.polyExtrudeFacet(c + ".f[1]", ltz=1, lsx=0.5, lsy=0.7)
    xs = sorted(p[0] for p in _pts("ext")[8:12])
    assert abs(xs[0] + 0.25) < 1e-4 and abs(xs[-1] - 0.25) < 1e-4, xs
    g = cmds.group(em=True, n="grp")
    cmds.rotate(0, 45, 0, g)
    k = cmds.polyCube(n="kid")[0]
    cmds.parent(k, g)
    cmds.rotate(0, 0, 30, k)
    cmds.move(1, 0, 0, k, r=True, ls=True)
    cmds.move(0, 2, 0, k, r=True, ls=True)
    assert [round(x, 4) for x in cmds.getAttr(k + ".translate")[0]] == [1.0, 2.0, 0.0]
    cmds.move(2, 3, 4, k, ls=True)
    assert [round(x, 4) for x in cmds.getAttr(k + ".translate")[0]] == [2.0, 3.0, 4.0]
    loc = cmds.spaceLocator(n="loc", p=(1, 2, 3))[0]
    assert [round(x, 4) for x in cmds.getAttr(loc + "Shape.localPosition")[0]] == [1.0, 2.0, 3.0]


def test_slow_fast_tangents():
    _new()
    c = cmds.polyCube(n="k")[0]
    for at in ("ty", "tz"):
        for t, v in ((1, 0), (10, 4), (20, 1)):
            cmds.setKeyframe(c, at=at, t=t, v=v)
    cmds.keyTangent(c, at="ty", itt="slow", ott="slow")
    cmds.keyTangent(c, at="tz", t=(10, 10), itt="slow", ott="fast")
    assert cmds.keyTangent("k.ty", q=True, itt=True) == ["slow"] * 3
    assert cmds.keyTangent("k.tz", q=True, ott=True) == ["auto", "fast", "auto"]
    assert [round(a, 2) for a in cmds.keyTangent("k.tz", q=True, ia=True)] == [0.0, 1.38, 0.0]
    assert [round(a, 2) for a in cmds.keyTangent("k.tz", q=True, oa=True)] == [0.0, 4.13, 0.0]
    want = [0.0, 0.1348, 0.4965, 1.021, 1.6443, 2.3023, 2.9309, 3.4661, 3.8438, 4.0, 3.9745, 3.7804, 3.4581]
    assert [round(cmds.getAttr("k.tz", t=f), 4) for f in range(1, 14)] == want
    path = _round_trip("tan")
    assert ".kit[0:2]\" 6 6 6;" in open(path).read()
    assert cmds.keyTangent("k.tz", q=True, ott=True) == ["auto", "fast", "auto"]
    assert [round(cmds.getAttr("k.tz", t=f), 4) for f in range(1, 14)] == want
