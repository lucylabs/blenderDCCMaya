"""Maya parity round 4 fixes (parity scenarios 93, 313 / 320, 455 / 695, 477): makeIdentity's -pn default, the FBX
camera's FocusDistance curve, Chamfer off vertex numbering at a two-edge corner, Bake Simulation of an IK chain past
reach. Expected values are Maya 2027's (parity goldens)."""

from importlib import import_module

import bpy

import kit

UP_AXIS = 'Y'

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _faces(m):
    return [[int(x) for x in line.split(":")[1].split()] for line in cmds.polyInfo(m, faceToVertex=True)]


def test_freeze_mirrored_keeps_winding_by_default():
    """cmds.makeIdentity without -pn: a mirrored mesh keeps its face winding (normals point in, Maya 93); -pn 1
    reverses it (171)."""
    _new()
    c = cmds.polyCube(w=2)[0]
    before = _faces(c)
    cmds.scale(-1, 1, 1, c, p=(0, 0, 0))
    cmds.makeIdentity(c, apply=True, t=1, r=1, s=1, n=0)
    assert _faces(c) == before
    d = cmds.polyCube(w=2)[0]
    cmds.scale(-1, 1, 1, d)
    cmds.makeIdentity(d, apply=True, t=1, r=1, s=1, n=0, pn=1)
    assert _faces(d) != before


def test_chamfer_off_corner_vertex_order():
    """Chamfer off, Segments 3 on a cube's four top edges: each corner's five new vertices in Maya's order (455)."""
    _new()
    c = cmds.polyCube(n="c")[0]
    edges = cmds.ls(cmds.polyListComponentConversion(c + ".f[1]", fromFace=True, toEdge=True), flatten=True)
    cmds.polyBevel3(edges, fraction=0.5, offsetAsFraction=True, segments=3, chamfer=False, ch=1)
    got = [tuple(round(x, 4) for x in cmds.pointPosition("%s.vtx[%d]" % (c, i), world=True)) for i in range(4, 14)]
    assert got == [(-0.5, 0.25, 0.5), (-0.5, 0.375, 0.5), (-0.5, 0.5, 0.5), (-0.375, 0.5, 0.375),
                   (-0.25, 0.5, 0.25), (0.25, 0.5, 0.25), (0.375, 0.5, 0.375), (0.5, 0.5, 0.5),
                   (0.5, 0.375, 0.5), (0.5, 0.25, 0.5)]


def test_bake_ik_past_reach_is_straight():
    """Bake Simulation of an RP chain whose goal is out of reach: the chain is straight (Maya 477: joint2.rotateX
    = the rest bend, 14.2494)."""
    _new()
    cmds.select(clear=True)
    j1 = cmds.joint(p=(0, 0, 0))
    j2 = cmds.joint(p=(0, 4, 0.5))
    j3 = cmds.joint(p=(0, 8, 0))
    ik = cmds.ikHandle(startJoint=j1, endEffector=j3, solver="ikRPsolver")[0]
    cmds.setKeyframe(ik, attribute="translateZ", t=1, v=0)
    cmds.setKeyframe(ik, attribute="translateZ", t=10, v=3)
    cmds.bakeResults([j1, j2], t=(1, 10), simulation=True, attribute=["rx", "ry", "rz"])
    cmds.delete(ik)
    vals = []
    for t in range(5, 11):
        cmds.currentTime(t)
        vals.append(cmds.getAttr(j2 + ".rotateX"))
    assert all(abs(v - 14.2494) < 1e-3 for v in vals), vals


def test_fbx_camera_focus_curve():
    """File > Export All (FBX): an unkeyed focus distance writes no FocusDistance curve (Blender's writer keys it in
    millimetres, so Maya read focusDistance 4999.9995 for 5)."""
    from pathlib import Path
    _new()
    cam = cmds.camera()[0]
    cmds.move(5, 4, 10, cam)
    io = Path(__file__).resolve().parent.parent / "tmp" / "r4fix_fbx"
    io.mkdir(parents=True, exist_ok=True)
    path = io / "cam.fbx"
    if path.exists():
        path.unlink()
    res = bpy.ops.allset.file_dialog('EXEC_DEFAULT', mode='EXPORT_ALL', export_type='FBX', filepath=str(path))
    assert res == {'FINISHED'} and path.exists(), res
    fbx_rig = import_module(kit.MODULE + ".operators.fbx_rig")
    tree, _version = fbx_rig.load(str(path))
    index = fbx_rig.Index(tree)
    props = [c.props[3] for c in index.conns.elems if c.props[0] == b"OP" and len(c.props) > 3]
    assert b"FocalLength" in props and b"FocusDistance" not in props, props
