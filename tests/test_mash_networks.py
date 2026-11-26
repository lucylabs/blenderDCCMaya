"""MASH networks on Geometry Nodes (operators/mash_nodes.py, mash_ops.py, command_line/cmds_mash_ops.py,
mash_api.py): Create MASH Network (Repro mesh / Instancer), the Distribute arrangements, the evaluated nodes, falloffs,
the Geometry Nodes output, the MASH Python API through the Script Editor runner, the menu items and the MASH Editor.
Values from Maya 2027.3 (parity 3900-3999, tools/gen_mash.py)."""

import math
from importlib import import_module

import bpy
from mathutils import Matrix, Vector

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
mapi = import_module(kit.MODULE + ".command_line.mash_api")
mn = import_module(kit.MODULE + ".operators.mash_nodes")
mops = import_module(kit.MODULE + ".operators.mash_ops")

UP_AXIS = 'Y'
C = Matrix.Rotation(math.pi / 2, 4, 'X')


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _net(geometry="Repro", style=0, select=True):
    box = cmds.polyCube(name="box")[0]
    cmds.select(box)
    net = mapi.Network()
    net.createNetwork(name="MASH1", geometry=geometry, distributionStyle=style)
    return net


def _pts(frame=None):
    return mn.points("MASH1", frame=frame)


def _close(a, b, tol=1e-4):
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(_close(x, y, tol) for x, y in zip(a, b))
    return abs(a - b) <= tol


def test_create_repro_network():
    _new()
    _net()
    assert sorted(cmds.ls(type=("MASH_Waiter", "MASH_Distribute", "MASH_Repro"))) == [
        "MASH1", "MASH1_Distribute", "MASH1_Repro"]
    assert cmds.nodeType("MASH1") == "MASH_Waiter" and cmds.nodeType("MASH1_Distribute") == "MASH_Distribute"
    assert cmds.ls(sl=True) == ["MASH1"], "Maya selects the waiter"
    assert cmds.getAttr("box.visibility") is False or cmds.getAttr("box.visibility") == 0, "the source is hidden"
    bpy.context.view_layer.update()
    # Maya 2027.3 (parity 3902): ten cubes along X, 0 .. 20 (float32 steps)
    assert cmds.polyEvaluate("MASH1_ReproMesh", vertex=True) == 80
    p = _pts()
    assert _close([x[0] for x in p["position"]], [20 * i / 9 for i in range(10)])
    assert p["id"] == [float(i) for i in range(10)]
    assert cmds.getAttr("MASH1_Distribute.pointCount") == 10
    hist = [n for n in cmds.listHistory("MASH1_ReproMeshShape")] if hasattr(cmds, "listHistory") else []
    if hist:
        assert hist[:3] == ["MASH1_ReproMeshShape", "MASH1_Repro", "MASH1"][:len(hist[:3])] or "MASH1_Repro" in hist


def test_instancer_instances_match_points():
    _new()
    _net("Instancer")
    cmds.setAttr("MASH1_Distribute.pointCount", 4)
    node = mapi.Network("MASH1").addNode("MASH_Offset")
    cmds.setAttr(node.name + ".rotateOffsetZ", 30)
    cmds.setAttr(node.name + ".positionOffsetY", 2)
    bpy.context.view_layer.update()
    out = bpy.data.objects["MASH1_Instancer"]
    assert cmds.ls(type="instancer") == ["MASH1_Instancer"]
    gs = out.evaluated_get(bpy.context.evaluated_depsgraph_get()).evaluated_geometry()
    inst = gs.instances_pointcloud()
    assert inst is not None and len(inst.points) == 4
    mats = [Matrix([v[0:4], v[4:8], v[8:12], v[12:16]]).transposed()
            for v in _flat(inst.attributes["instance_transform"], 16, len(inst.points))]
    k = cmds.linear_factor()
    for i, m in enumerate(mats):
        maya = C.inverted() @ m @ C
        loc, rot, _s = maya.decompose()
        assert _close(list(loc / k), [20 * i / 3, 2.0, 0.0])
        assert _close([math.degrees(a) for a in rot.to_euler('XYZ')], [0.0, 0.0, 30.0], 1e-3)


def _flat(attr, width, n):
    flat = [0.0] * (width * n)
    attr.data.foreach_get("value", flat)
    return [flat[i * width:(i + 1) * width] for i in range(n)]


def test_distribute_arrangements():
    _new()
    _net(style=2)          # Radial: 10 points on a circle of radius 10 in XY, rotate Z = -angle
    p = _pts()
    assert _close(p["position"][1], [10 * math.sin(math.radians(36)), 10 * math.cos(math.radians(36)), 0.0])
    assert _close(p["rotation"][1], [0.0, 0.0, -36.0], 1e-3)
    _new()
    _net(style=6)          # Grid 3 x 1 x 3, amplitude 5: X and Z centred, X fastest
    p = _pts()
    assert p["position"][:4] == [[-2.5, 0.0, -2.5], [0.0, 0.0, -2.5], [2.5, 0.0, -2.5], [-2.5, 0.0, 0.0]]
    cmds.setAttr("MASH1_Distribute.gridy", 3)
    cmds.setAttr("MASH1_Distribute.gridAmplitudeY", 4)
    assert [round(x[1], 4) for x in _pts()["position"][::9]] == [0.0, 2.0, 4.0], "Y starts at 0 (not centred)"


def test_mesh_distribution_frames():
    _new()
    _net()
    ground = cmds.polyPlane(name="ground", w=10, h=6, sx=4, sy=3)[0]
    mapi.Network("MASH1").meshDistribute(ground, 2)
    p = _pts()
    # Maya 2027.3 (parity 3923): the plane's first vertices, rotation (0, -90, 0) (Z = minus the U tangent)
    assert _close(p["position"][:3], [[-5.0, 0.0, 3.0], [-2.5, 0.0, 3.0], [0.0, 0.0, 3.0]])
    assert all(_close(r, [0.0, -90.0, 0.0], 1e-3) for r in p["rotation"])
    cmds.setAttr("MASH1_Distribute.meshType", 4)      # Face Centre: the outline centroid
    assert _close(_pts()["position"][0], [-3.75, 0.0, 2.0])


def test_offset_transform_signal_values():
    _new()
    net = _net()
    net.addNode("MASH_Offset")
    for a, v in (("positionOffsetX", 1.0), ("positionOffsetY", 2.0), ("positionOffsetZ", 3.0),
                 ("rotateOffsetX", 10.0), ("scaleOffset0", 0.5)):
        cmds.setAttr("MASH1_Offset." + a, v)
    p = _pts()
    assert _close(p["position"][1], [3.222222, 2.0, 3.0]) and _close(p["rotation"][0], [10.0, 0.0, 0.0])
    assert _close(p["scale"][0], [1.5, 1.0, 1.0])
    assert cmds.getAttr("MASH1_Offset.positionOffset") == [(1.0, 2.0, 3.0)]
    _new()
    net = _net()
    net.addNode("MASH_Signal")
    cmds.setAttr("MASH1_Signal.signalType", 4)
    # Maya 2027.3 (parity 3935): Trigonometry, frame 1, point 0
    assert _close(_pts(frame=1)["position"][0], [0.571197, -4.613878, -0.993691])


def test_delay_reads_earlier_frames():
    _new()
    net = _net()
    net.addNode("MASH_Offset")
    cmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=1, v=0)
    cmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=10, v=10)
    net.addNode("MASH_Delay")
    # Maya 2027.3 (parity 3942): point 1 is ten frames late (frame 15 = the Offset at frame 5)
    p = _pts(frame=15)
    assert _close(p["position"][0][1], 10.0) and _close(p["position"][1][1], 4.170096, 1e-3)
    assert _close(_pts(frame=5)["position"][1][1], 0.0)


def test_falloff_weights_and_visibility():
    _new()
    net = _net()
    node = net.addNode("MASH_Offset")
    cmds.setAttr("MASH1_Offset.positionOffsetY", 5.0)
    shape = node.addFalloff()
    fo = cmds.listRelatives(shape, parent=True)[0]
    assert shape == "Falloff_MASH1_OffsetShape" and fo == "Falloff_MASH1_Offset"
    assert cmds.ls(sl=True) == [fo], "Maya selects the new falloff"
    cmds.setAttr(fo + ".translateX", 10)
    cmds.setAttr(fo + ".scale", 6, 6, 6)
    bpy.context.view_layer.update()
    # Maya 2027.3 (parity 3943): weight = 1 - (d^2 / r^2 - inner) / (1 - inner), inner radius 0.3
    ys = [round(p[1], 4) for p in _pts()["position"]]
    assert _close(ys[2], 1.019009, 1e-3) and _close(ys[3], 4.938272, 1e-3) and ys[0] == 0.0
    _new()
    net = _net()
    vis = net.addNode("MASH_Visibility")
    fo = cmds.listRelatives(vis.addFalloff(), parent=True)[0]
    cmds.setAttr(fo + ".translateX", 10)
    cmds.setAttr(fo + ".scale", 5, 5, 5)
    bpy.context.view_layer.update()
    assert _pts()["visibility"] == [0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0]
    assert cmds.polyEvaluate("MASH1_ReproMesh", vertex=True) == 32, "hidden points make no copies"


def test_two_objects_id_and_repro_order():
    _new()
    a = cmds.polyCube(name="box")[0]
    b = cmds.polySphere(name="ball", r=0.5)[0]
    cmds.select(a, b)
    mapi.Network().createNetwork(name="MASH1")
    assert cmds.ls(type="MASH_Id") == ["MASH1_ID"] and cmds.getAttr("MASH1_ID.numObjects") == 2
    cmds.setAttr("MASH1_Distribute.pointCount", 4)
    assert _pts()["objectIndex"] == [0.0, 1.0, 0.0, 1.0]
    bpy.context.view_layer.update()
    me = bpy.data.objects["MASH1_ReproMesh"].evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    # Maya's Repro mesh lists the copies object by object: two cubes first
    assert len(me.vertices) == 2 * 8 + 2 * 382
    assert round(me.vertices[8].co.x, 4) == round((20 / 3 * 2 - 0.5) * cmds.linear_factor(), 4)


def test_python_api_through_runner():
    _new()
    runner.run("box = cmds.polyCube(name='box')[0]\ncmds.select(box)\nimport MASH.api as mapi\n"
               "net = mapi.Network()\nnet.createNetwork(name='MASH1', geometry='Instancer')\n"
               "net.setPointCount(5)\nnode = net.addNode('MASH_Replicator')\n", remember=False)
    assert cmds.getAttr("MASH1_Distribute.pointCount") == 5
    cmds.setAttr("MASH1_Replicator.replicants", 2)
    assert len(_pts()["position"]) == 15
    assert mapi.Network("MASH1").getAllNodesInNetwork() == ["MASH1", "MASH1_Distribute", "MASH1_Replicator",
                                                           "MASH1_Instancer"]


def test_menu_items_and_editor():
    _new()
    box = cmds.polyCube(name="box")[0]
    cmds.select(box)
    assert bpy.ops.allset.mash_create_network(geometry='Instancer', distribution='6') == {'FINISHED'}
    w = mn.waiters()[0]
    assert mn.network(w)["geometry"] == "Instancer" and len(_pts_of(w)) == 9
    assert bpy.ops.allset.mash_add_node(node_type='MASH_Offset', network=w) == {'FINISHED'}
    assert [n["type"] for n in mn.network(w)["nodes"]] == ["MASH_Distribute", "MASH_Offset"]
    ob = mn.waiter_object(w)
    assert ob.get(w + "_Offset.positionOffsetX") == 0.0, "the sidebar's fields exist"
    assert bpy.ops.allset.mash_switch_geometry() == {'FINISHED'}
    assert mn.network(w)["geometry"] == "Repro" and bpy.data.objects.get(w + "_ReproMesh") is not None
    assert bpy.ops.allset.mash_mesh_from_points() == {'FINISHED'}
    assert bpy.data.objects.get("meshFromPoints1") is not None
    assert bpy.ops.allset.mash_delete(node=w + "_Offset") == {'FINISHED'}
    assert [n["type"] for n in mn.network(w)["nodes"]] == ["MASH_Distribute"]
    assert bpy.ops.allset.mash_delete(node=w) == {'FINISHED'}
    assert mn.waiters() == [] and bpy.data.objects.get(w + "_ReproMesh") is None


def _pts_of(w):
    return mn.points(w)["position"]


def test_delete_and_two_networks():
    _new()
    _net()
    cmds.select("box")
    net2 = mapi.Network()
    net2.createNetwork(name="MASH1", distributionStyle=6)
    assert net2.waiter == "MASH2" and net2.distribute == "MASH2_Distribute"
    assert cmds.ls(sl=True) == ["MASH2"]
    cmds.delete("MASH1")
    assert sorted(cmds.ls(type="MASH_Waiter")) == ["MASH2"] and not cmds.objExists("MASH1_ReproMesh")


def test_points_follow_frame_changes():
    _new()
    net = _net()
    net.addNode("MASH_Offset")
    cmds.setKeyframe("MASH1_Offset", at="positionOffsetX", t=1, v=0)
    cmds.setKeyframe("MASH1_Offset", at="positionOffsetX", t=10, v=6)
    bpy.context.scene.frame_set(10)
    pc = mn.waiter_object("MASH1").data
    pos = [0.0] * (3 * len(pc.points))
    pc.attributes["mash_position"].data.foreach_get("vector", pos)
    assert _close(pos[0], 6.0), "the frame change handler re-ran the network"
