"""Generate parity scenarios 3900-3999 (tag mash): MASH networks (Maya's procedural instancing plug-in).

Each row builds a network with Maya's public MASH Python API (``MASH.api.Network`` / ``Node``) and maya.cmds, and
dumps every network's per-point output (``PARITY["dump"] = ["mash@<frames>"]``, parity/mash_dump.py): position,
rotation, scale, id, visibility, objectIndex, colour, frame per point, per frame. The kit builds the same network on
Geometry Nodes (kit/src/allset/operators/mash_nodes.py).

    python3 tools/gen_mash.py            # (re)writes scenarios/39xx_mash_*.py

Rows whose kit side is not built yet carry ``todo``; rows driven by Maya's own random streams ``limit``.
"""

import os
import pprint

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "scenarios")

PRE = '''import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402
'''

RANDOM = ("MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the "
          "deterministic channels are compared, the random values differ")

CUBE = 'cube = cmds.polyCube(name="box")[0]\ncmds.select(cube)\n'


def net(geo="Repro", style=None, name="MASH1"):
    extra = ", distributionStyle=%d" % style if style else ""
    return 'net = mapi.Network()\nnet.createNetwork(name="%s", geometry="%s"%s)\n' % (name, geo, extra)


def sa(node, **kw):
    out = ""
    for k, v in kw.items():
        if isinstance(v, (tuple, list)):
            out += 'cmds.setAttr("%s.%s", %s, type="double3")\n' % (node, k, ", ".join(repr(x) for x in v)) \
                if len(v) == 3 and k.endswith("_d3") else \
                'cmds.setAttr("%s.%s", %s)\n' % (node, k, ", ".join(repr(x) for x in v))
        else:
            out += 'cmds.setAttr("%s.%s", %r)\n' % (node, k, v)
    return out


D = "MASH1_Distribute"
ROWS = []


def row(num, name, desc, body, frames=None, **parity):
    dump = "mash@" + ",".join(str(f) for f in frames) if frames else "mash"
    p = {"dump": [dump]}
    p.update(parity)
    ROWS.append((num, name, desc, body, p))


# ---- networks and output modes -------------------------------------------------------------------------------------
row(3900, "create_default", "MASH > Create MASH Network (CreateMashNetwork) on a selected cube: Repro output, Linear "
    "distribution of 10 points", CUBE + 'mel.eval("CreateMashNetwork")\nout_nodes = sorted(cmds.ls(type=("MASH_Waiter", '
    '"MASH_Distribute", "MASH_Repro")))\n', menu="MASH/Create MASH Network")
row(3901, "instancer_linear", "Create MASH Network with the Instancer output (MASH.api geometry='Instancer')",
    CUBE + net("Instancer") + 'out_nodes = sorted(cmds.ls(type=("MASH_Waiter", "MASH_Distribute", "instancer")))\n'
    )
row(3902, "repro_linear", "Create MASH Network with the Repro output: the ReproMesh holds one cube per point",
    CUBE + net("Repro") + 'out_count = cmds.polyEvaluate("MASH1_ReproMesh", vertex=True)\n')
row(3903, "linear_params", "Distribute Linear: 6 points, amplitude (12, 3, -4)",
    CUBE + net() + sa(D, pointCount=6, amplitudeX=12.0, amplitudeY=3.0, amplitudeZ=-4.0))
row(3904, "linear_center", "Distribute Linear: Center Distribution on, 7 points",
    CUBE + net() + sa(D, pointCount=7, centerLinearDistribution=True))
row(3905, "linear_rot_scale", "Distribute Linear with Rotate (0, 90, 45) and Scale (1, 2, 0) amounts",
    CUBE + net() + sa(D, pointCount=5, rotateX=0.0, rotateY=90.0, rotateZ=45.0, scaleX=1.0, scaleY=2.0, scaleZ=0.0))
row(3906, "radial_default", "Distribute Radial (distributionStyle 2): defaults",
    CUBE + net(style=2))
row(3907, "radial_params", "Distribute Radial: 7 points, radius 6, angle 180",
    CUBE + net(style=2) + sa(D, pointCount=7, radialRadius=6.0, radialAngle=180.0))
row(3908, "spherical_default", "Distribute Spherical (distributionStyle 3): defaults",
    CUBE + net(style=3), limit=RANDOM)
row(3909, "spherical_params", "Distribute Spherical: 40 points, radius 8, angles (180, 360)",
    CUBE + net(style=3) + sa(D, pointCount=40, radialRadius=8.0, sphericalAngleX=180.0), limit=RANDOM)
row(3910, "grid_default", "Distribute Grid (distributionStyle 6): defaults 3 x 1 x 3",
    CUBE + net(style=6))
row(3911, "grid_params", "Distribute Grid: 4 x 3 x 2, amplitudes (6, 4, 2)",
    CUBE + net(style=6) + sa(D, gridx=4, gridy=3, gridz=2, gridAmplitudeX=6.0, gridAmplitudeY=4.0,
                             gridAmplitudeZ=2.0))
row(3912, "initial_state", "Distribute Initial State (distributionStyle 7): three locators' world matrices",
    CUBE + net(style=7) + '''locs = []
for i, (p, r, s) in enumerate((((1, 2, 3), (0, 45, 0), (1, 1, 1)), ((-4, 0, 2), (30, 0, 10), (2, 2, 2)),
                               ((0, 5, -6), (0, 0, 90), (1, 0.5, 1)))):
    loc = cmds.spaceLocator(name="mashLoc%d" % (i + 1))[0]
    cmds.xform(loc, t=p, ro=r, s=s)
    cmds.connectAttr(loc + ".worldMatrix[0]", "MASH1_Distribute.initialStateMatrix[%d]" % i)
    locs.append(loc)
''')


def mesh_row(num, name, mode, label, src, limit=None, **kw):
    body = CUBE + src + net() + 'net.meshDistribute(target, %d)\n' % mode + sa(D, **kw)
    row(num, name, "Distribute Mesh > %s (meshDistribute mode %d)" % (label, mode), body,
        **({"limit": limit} if limit else {}))


SPHERE = 'target = cmds.polySphere(name="ground", sx=8, sy=6, r=5)[0]\ncmds.select(cube)\n'
PLANE = 'target = cmds.polyPlane(name="ground", w=10, h=6, sx=4, sy=3)[0]\ncmds.select(cube)\n'
mesh_row(3913, "mesh_scatter", 1, "Scatter", SPHERE, RANDOM, pointCount=20)
mesh_row(3914, "mesh_vertex", 2, "Vertex", SPHERE)
mesh_row(3915, "mesh_random_vertex", 3, "Random Vertex", SPHERE, RANDOM, pointCount=12)
mesh_row(3916, "mesh_face", 4, "Face Centre", SPHERE)
mesh_row(3917, "mesh_random_face", 5, "Random Face Centre", SPHERE, RANDOM, pointCount=12)
mesh_row(3918, "mesh_voxel", 6, "Voxel", 'target = cmds.polyCube(name="ground", w=6, h=4, d=2)[0]\ncmds.select(cube)\n')
mesh_row(3919, "mesh_edge", 8, "Edge", PLANE)
mesh_row(3920, "mesh_random_edge", 9, "Random Edge", PLANE, RANDOM, pointCount=12)
mesh_row(3921, "mesh_uv", 10, "UV Space", PLANE, RANDOM, pointCount=12)
mesh_row(3922, "mesh_scatter_area", 1, "Scatter with Area Based Scatter", SPHERE, RANDOM, pointCount=20,
         areaBasedScatter=True)
mesh_row(3923, "mesh_vertex_plane", 2, "Vertex on a plane (normals up)", PLANE)
mesh_row(3924, "mesh_face_plane", 4, "Face Centre on a plane", PLANE)
row(3925, "volume", "Distribute Volume (distributionStyle 9), Sphere shape, 30 points", CUBE + net(style=9) +
    sa(D, pointCount=30), limit=RANDOM)
row(3926, "set_point_count", "Network.setPointCount(25) on a Linear network", CUBE + net() + 'net.setPointCount(25)\n'
    'out_count = cmds.getAttr("MASH1_Distribute.pointCount")\n')
row(3927, "rename", "Network.rename('Rows'): every node of the network renamed with the new prefix",
    CUBE + net() + 'net.rename("Rows")\nout_nodes = sorted(cmds.ls(type=("MASH_Waiter", "MASH_Distribute", '
    '"MASH_Repro")))\n')
row(3928, "two_objects_repro", "Repro network of two selected objects (ids alternate only with an ID node)",
    'a = cmds.polyCube(name="box")[0]\nb = cmds.polySphere(name="ball", r=0.5)[0]\ncmds.select(a, b)\n' + net())

# ---- nodes ---------------------------------------------------------------------------------------------------------
row(3930, "random_default", "Random node (defaults: position +-1 on X/Y/Z)", CUBE + net() +
    'node = net.addNode("MASH_Random")\nout_node = node.name\n', limit=RANDOM)
row(3931, "offset", "Offset node: position (1, 2, 3), rotation (10, 20, 30), scale (0.5, 0.5, 0.5)", CUBE + net() +
    'node = net.addNode("MASH_Offset")\n' + sa("MASH1_Offset", positionOffsetX=1.0, positionOffsetY=2.0,
                                               positionOffsetZ=3.0, rotateOffsetX=10.0, rotateOffsetY=20.0,
                                               rotateOffsetZ=30.0, scaleOffset0=0.5, scaleOffset1=0.5,
                                               scaleOffset2=0.5))
row(3932, "offset_multiply", "Offset node, Multiply mode: position (2, 1, 1) on a Linear network", CUBE + net() +
    'node = net.addNode("MASH_Offset")\n' + sa("MASH1_Offset", offsetType=2, positionOffsetX=2.0,
                                               positionOffsetY=1.0, positionOffsetZ=1.0))
row(3933, "transform", "Transform node: position (0, 3, 0), rotation (0, 45, 0), scale (2, 1, 1)", CUBE + net() +
    'node = net.addNode("MASH_Transform")\n' + sa("MASH1_Transform", positionAmount1=3.0, rotationAmount1=45.0,
                                                  scaleAmount0=2.0))
row(3934, "signal_noise", "Signal node, 4D Noise (default) over frames 1, 10", CUBE + net() +
    'node = net.addNode("MASH_Signal")\n', frames=[1, 10],
    limit="MASH's 4D noise function is its own: values can't be reproduced; counts and ids compared")
row(3935, "signal_trig", "Signal node, Trigonometry, position Y amplitude 5, frames 1, 5, 10", CUBE + net() +
    'node = net.addNode("MASH_Signal")\n' + sa("MASH1_Signal", signalType=4), frames=[1, 5, 10])
row(3936, "curve", "Curve node: points animated along a NURBS curve, frames 1, 10, 20",
    'crv = cmds.curve(name="path", d=3, p=[(0, 0, 0), (5, 0, 5), (10, 5, 0), (15, 0, -5), (20, 0, 0)])\n' + CUBE + net() +
    'node = net.addNode("MASH_Curve")\nshape = cmds.listRelatives(crv, shapes=True)[0]\n'
    'cmds.connectAttr(shape + ".worldSpace[0]", "MASH1_Curve.inCurves[0]")\nout_node = node.name\n',
    frames=[1, 10, 20], todo="Curve node (points travelling along the curve, their frames and offsets)")
row(3937, "color", "Color node: colour (1, 0.2, 0) on a Repro network", CUBE + net() +
    'node = net.addNode("MASH_Color")\n' + sa("MASH1_Color", colorR=1.0, colorG=0.2, colorB=0.0))
row(3938, "id_two_objects", "ID node on a network of two objects: ids 0, 1, 0, 1 ... (numObjects 2)",
    'a = cmds.polyCube(name="box")[0]\nb = cmds.polySphere(name="ball", r=0.5)[0]\ncmds.select(a, b)\n' + net() +
    sa(D, pointCount=10) + 'out_num = cmds.getAttr("MASH1_ID.numObjects")\n')
row(3939, "id_cycle", "ID node Cycle mode, 3 ids, frames 1, 2, 5",
    'a = cmds.polyCube(name="box")[0]\nb = cmds.polySphere(name="ball", r=0.5)[0]\nc = cmds.polyCone(name="cone")[0]\n'
    'cmds.select(a, b, c)\n' + net() + sa(D, pointCount=10) + sa("MASH1_ID", idtype=4), frames=[1, 2, 5],
    limit="the ID node's Cycle mode picks ids from MASH's random stream: " + RANDOM)
row(3940, "time", "Time node: Time Offset 5 on a network of an animated cube (frame per point), frames 1, 10",
    CUBE + 'cmds.setKeyframe(cube, at="ty", t=1, v=0)\ncmds.setKeyframe(cube, at="ty", t=10, v=5)\n' + net() +
    'node = net.addNode("MASH_Time")\n' + sa("MASH1_Time", timeOffset=5), frames=[1, 10])
row(3941, "visibility_falloff", "Visibility node with a Sphere falloff at x = 10 (radius 5): points inside hidden",
    CUBE + net() + 'node = net.addNode("MASH_Visibility")\nfo = cmds.listRelatives(node.addFalloff(), parent=True)[0]\n'
    'cmds.setAttr(fo + ".translateX", 10)\ncmds.setAttr(fo + ".scale", 5, 5, 5)\nout_falloff = fo\n')
row(3942, "delay", "Delay node after a keyed Offset (Y 0 -> 10, frames 1 -> 10): frames 1, 5, 10, 15", CUBE + net() +
    'node = net.addNode("MASH_Offset")\ncmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=1, v=0)\n'
    'cmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=10, v=10)\nnode2 = net.addNode("MASH_Delay")\n',
    frames=[1, 5, 10, 15])
row(3943, "offset_falloff", "Offset node (Y 5) with a Sphere falloff at x = 10, scale 6", CUBE + net() +
    'node = net.addNode("MASH_Offset")\n' + sa("MASH1_Offset", positionOffsetY=5.0) +
    'fo = cmds.listRelatives(node.addFalloff(), parent=True)[0]\ncmds.setAttr(fo + ".translateX", 10)\ncmds.setAttr(fo + ".scale", 6, 6, 6)\n'
    'out_falloffs = node.getFalloffs()\n')
row(3944, "strength", "Strength node after an Offset (Y 4): strength 0.5 on position", CUBE + net() +
    'node = net.addNode("MASH_Offset")\n' + sa("MASH1_Offset", positionOffsetY=4.0) +
    'node2 = net.addNode("MASH_Strength")\nout_node = node2.name\n')
row(3945, "replicator", "Replicator node: 3 replicants, offset Z -2 (default)", CUBE + net() +
    'node = net.addNode("MASH_Replicator")\n' + sa("MASH1_Replicator", replicants=3))
row(3946, "orient_target", "Orient node, Aim at Target (0, 10, 0)", CUBE + net() +
    'node = net.addNode("MASH_Orient")\n' + sa("MASH1_Orient", orientMode=2, targetInput1=10.0))
row(3947, "influence", "Influence node with two locator guides", CUBE + net() +
    'node = net.addNode("MASH_Influence")\nguides = [cmds.listConnections("MASH1_Influence.guideMatrices[0]")[0]]\n'
    'cmds.xform(guides[0], t=(5, 3, 0))\ng = cmds.spaceLocator(name="guide2")[0]\ncmds.xform(g, t=(15, -2, 2), ro=(0, 30, 0))\n'
    'cmds.connectAttr(g + ".worldMatrix[0]", "MASH1_Influence.guideMatrices[1]")\nout_guides = guides\n',
    todo="Influence node (guide rotation / scale blend by distance)")
row(3948, "python", "Python node with its default script (y = point index)", CUBE + net() +
    'node = net.addNode("MASH_Python")\nout_node = node.name\n',
    todo="Python node: run the node's openMASH script (MASHData) on the point arrays")
row(3949, "offset_keyed", "Offset node with keyed position X (0 at frame 1, 6 at frame 10): frames 1, 5, 10",
    CUBE + net() + 'node = net.addNode("MASH_Offset")\ncmds.setKeyframe("MASH1_Offset", at="positionOffsetX", t=1, v=0)\n'
    'cmds.setKeyframe("MASH1_Offset", at="positionOffsetX", t=10, v=6)\n', frames=[1, 5, 10])
row(3950, "signal_trig_rot", "Signal Trigonometry on rotation Y (90) and scale, time scale 2: frames 1, 7",
    CUBE + net() + 'node = net.addNode("MASH_Signal")\n' + sa("MASH1_Signal", signalType=4, positionY=0.0,
                                                              rotationY=90.0, scaleX=1.0, timeScale=2.0),
    frames=[1, 7])
row(3951, "id_fixed", "ID node Fixed mode (fixed id 1) on two objects",
    'a = cmds.polyCube(name="box")[0]\nb = cmds.polySphere(name="ball", r=0.5)[0]\ncmds.select(a, b)\n' + net() +
    sa(D, pointCount=10) + sa("MASH1_ID", idtype=5, fixed=1))
row(3952, "offset_falloff_cube", "Offset node (scale 1) with a Cube falloff", CUBE + net() +
    'node = net.addNode("MASH_Offset")\n' + sa("MASH1_Offset", scaleOffset0=1.0, scaleOffset1=1.0,
                                               scaleOffset2=1.0) +
    'fo = cmds.listRelatives(node.addFalloff(), parent=True)[0]\ncmds.setAttr(fo + ".falloffShape", 2)\ncmds.setAttr(fo + ".translateX", 6)\n'
    'cmds.setAttr(fo + ".scale", 4, 4, 4)\n')
row(3953, "visibility_reverse", "Visibility node, Reverse on, with a falloff at x = 5 (radius 4)", CUBE + net() +
    'node = net.addNode("MASH_Visibility")\ncmds.setAttr("MASH1_Visibility.reverse", True)\nfo = cmds.listRelatives(node.addFalloff(), parent=True)[0]\n'
    'cmds.setAttr(fo + ".translateX", 5)\ncmds.setAttr(fo + ".scale", 4, 4, 4)\n')
row(3954, "instancer_offset", "Instancer network with an Offset node (position Y 2, rotation Z 30)",
    CUBE + net("Instancer") + 'node = net.addNode("MASH_Offset")\n' +
    sa("MASH1_Offset", positionOffsetY=2.0, rotateOffsetZ=30.0))
row(3955, "chain", "Node chain: Grid -> Offset (rotation Y 45) -> Transform (scale 1.5) -> Color (blue)",
    CUBE + net(style=6) + 'net.addNode("MASH_Offset")\nnet.addNode("MASH_Transform")\nnet.addNode("MASH_Color")\n' +
    sa("MASH1_Offset", rotateOffsetY=45.0) + sa("MASH1_Transform", scaleAmount0=1.5, scaleAmount1=1.5,
                                                 scaleAmount2=1.5) + sa("MASH1_Color", colorR=0.0, colorG=0.0))
row(3956, "orient_default", "Orient node defaults (Aim at Target, target at the origin) after a keyed Offset: frames 2, 6",
    CUBE + net() + 'node = net.addNode("MASH_Offset")\ncmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=1, v=0)\n'
    'cmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=10, v=10)\nnet.addNode("MASH_Orient")\n',
    frames=[2, 6])

# ---- MASH menu items -----------------------------------------------------------------------------------------------
row(3960, "switch_geometry", "MASH > Utilities > Switch MASH Geometry Type (Repro -> Instancer) with the waiter selected",
    CUBE + net() + 'cmds.select("MASH1")\nmel.eval("SwitchMashGeometryType")\n'
    'out_nodes = sorted(cmds.ls(type=("MASH_Repro", "instancer")))\n', menu="MASH/Utilities/Switch MASH Geometry Type",
    unverified="SwitchMashGeometryType changes nothing in headless mayapy (waiter, Repro mesh, Repro node or "
               "Distribute selected): needs a GUI Maya recording")
row(3961, "mesh_from_points", "MASH > Utilities > Create Mesh from MASH Points (createMeshFromPoints -waiter MASH1)",
    CUBE + net(style=6) + 'out_mesh = cmds.createMeshFromPoints(waiter="MASH1")\n',
    menu="MASH/Utilities/Create Mesh from MASH Points")
row(3962, "instancer_pivot", "MASH > Utilities > Create Instancer Pivot on an Instancer network",
    CUBE + net("Instancer") + 'cmds.select("MASH1_Instancer")\nmel.eval("CreateInstancerPivot")\n',
    menu="MASH/Utilities/Create Instancer Pivot", todo="Create Instancer Pivot")
row(3963, "mash_deformer", "MASH > Utilities > Create MASH Deformer on a mesh",
    'target = cmds.polyPlane(name="ground", w=10, h=10, sx=5, sy=5)[0]\ncmds.select(target)\n'
    'mel.eval("AddMashDeformer")\nout_nodes = sorted(cmds.ls(type=("MASH_Deformer", "MASH_Waiter", "MASH_Distribute")))\n',
    menu="MASH/Utilities/Create MASH Deformer", todo="MASH Deformer (points of a mesh driven by a network)")
row(3964, "blend_deformer", "MASH > Utilities > Create MASH Blend Deformer on two meshes",
    'a = cmds.polyPlane(name="ground", w=10, h=10, sx=5, sy=5)[0]\nb = cmds.polyPlane(name="target", w=10, h=10, sx=5, sy=5)[0]\n'
    'cmds.move(0, 3, 0, b + ".vtx[0:35]", r=True)\ncmds.select(b, a)\nmel.eval("AddMashBlendDeformer")\n'
    'out_nodes = sorted(cmds.ls(type=("MASH_BlendDeformer", "MASH_Waiter")))\n',
    menu="MASH/Utilities/Create MASH Blend Deformer", todo="MASH Blend Deformer")
row(3965, "jiggle_deformer", "MASH > Utilities > Create Jiggle Deformer on a mesh",
    'target = cmds.polyPlane(name="ground", w=10, h=10, sx=5, sy=5)[0]\ncmds.select(target)\n'
    'mel.eval("AddMashJiggleDeformer")\nout_nodes = sorted(cmds.ls(type=("MASH_Jiggle", "MASH_Waiter")))\n',
    menu="MASH/Utilities/Create Jiggle Deformer", todo="MASH Jiggle deformer")
row(3966, "shell_dynamics", "MASH > Dynamics > Add Shell Dynamics (createShellDynamics) on a cube",
    CUBE + 'net = mapi.Network()\nnet.createShellDynamics(cube)\n'
    'out_nodes = sorted(cmds.ls(type=("MASH_Dynamics", "MASH_BulletSolver", "MASH_Waiter")))\n',
    menu="MASH/Dynamics/Add Shell Dynamics", todo="MASH Bullet dynamics (no Bullet solver in Blender's GN)")
row(3967, "add_solver", "MASH > Dynamics > Add Solver (a Dynamics node and a Bullet solver)",
    CUBE + net() + 'node = net.addNode("MASH_Dynamics")\nout_solver = net.getSolver()\n'
    'out_nodes = sorted(cmds.ls(type=("MASH_Dynamics", "MASH_BulletSolver")))\n',
    menu="MASH/Dynamics/Add Solver", todo="MASH Dynamics / Bullet solver")
row(3968, "particles_distribute", "MASH > Utilities > Use nParticles to distribute MASH points (MASHnNetworkConnect)",
    CUBE + net() + 'cmds.select("MASH1")\nmel.eval("ConnectMashToParticles")\n'
    'out_nodes = sorted(cmds.ls(type=("nParticle", "MASH_Waiter")))\n',
    menu="MASH/Utilities/Use nParticles to distribute MASH points", todo="MASH <-> nParticles")
row(3969, "breakout", "Breakout node: the first two points drive two locators", CUBE + net() +
    'node = net.addNode("MASH_Breakout")\nouts = []\nfor i in range(2):\n'
    '    loc = cmds.spaceLocator(name="out%d" % (i + 1))[0]\n'
    '    cmds.connectAttr("MASH1_Breakout.outputs[%d].translate" % i, loc + ".translate")\n'
    '    cmds.connectAttr("MASH1_Breakout.outputs[%d].rotate" % i, loc + ".rotate")\n'
    '    cmds.connectAttr("MASH1_Breakout.outputs[%d].scale" % i, loc + ".scale")\n',
    todo="Breakout node (per-point outputs to transforms)")


AE_FAIL = ("MASH.api addNode of this node type fails in headless mayapy (the waiter's Attribute Editor template "
           "refresh raises; the node is not made): needs a GUI Maya recording")


# ---- recorded ahead: more nodes and option variants (3970-3999) ---------------------------------------------------
KEYED_OFFSET = ('net.addNode("MASH_Offset")\ncmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=1, v=0)\n'
                'cmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=10, v=10)\n')
row(3970, "noise", "Noise node (defaults) over frames 1, 10", CUBE + net() + 'net.addNode("MASH_Noise")\n',
    frames=[1, 10], limit="MASH's noise function is its own: values can't be reproduced; counts and ids compared")
row(3971, "trig", "Trig node (defaults: amplitude 5, frequencies 0.1 / 0.2 / 0.3) over frames 1, 5, 12",
    CUBE + net() + 'net.addNode("MASH_Trig")\n', frames=[1, 5, 12], unverified=AE_FAIL, todo="Trig node")
row(3972, "spring", "Spring node after a keyed Offset: frames 1, 5, 10, 15", CUBE + net() + KEYED_OFFSET +
    'net.addNode("MASH_Spring")\n', frames=[1, 5, 10, 15], todo="Spring node (simulated, frame by frame)")
row(3973, "symmetry", "Symmetry node (defaults) on a Linear network", CUBE + net() +
    sa(D, amplitudeY=5.0) + 'net.addNode("MASH_Symmetry")\n')
row(3974, "world", "World node (defaults) on a Grid network", CUBE + net(style=6) + 'net.addNode("MASH_World")\n',
    todo="World node (ecosystem placement)")
row(3975, "explode", "Explode node on a polySphere (Node.addExplodeMesh)",
    'ball = cmds.polySphere(name="ball", sx=8, sy=6)[0]\n' + CUBE + net() + 'node = net.addNode("MASH_Explode")\n'
    'node.addExplodeMesh(ball)\n', todo="Explode node (a mesh broken into its faces)")
row(3976, "blend", "Blend node after an Offset (Y 4)", CUBE + net() + 'net.addNode("MASH_Offset")\n' +
    sa("MASH1_Offset", positionOffsetY=4.0) + 'net.addNode("MASH_Blend")\n', todo="Blend node", unverified=AE_FAIL)
row(3977, "inherit", "Inherit node (defaults)", CUBE + net() + 'net.addNode("MASH_Inherit")\n',
    todo="Inherit node (another network's channels)", unverified=AE_FAIL)
row(3978, "placer", "Placer node (defaults, no painted points)", CUBE + net() + 'net.addNode("MASH_Placer")\n')
row(3979, "points", "Points node (defaults)", CUBE + net() + 'net.addNode("MASH_Points")\n',
    todo="Points node (point display / particle-like output)")
row(3980, "flight", "Flight node (defaults) over frames 1, 5", CUBE + net() + 'net.addNode("MASH_Flight")\n',
    frames=[1, 5], todo="Flight node (flocking simulation)")
row(3981, "trails", "Trails node (defaults) after a keyed Offset: frames 1, 5, 10", CUBE + net() + KEYED_OFFSET +
    'net.addNode("MASH_Trails")\nout_nodes = sorted(cmds.ls(type="MASH_Trails"))\n', frames=[1, 5, 10],
    todo="Trails node (trail curves / meshes)")
row(3982, "visibility_plain", "Visibility node without a falloff (defaults)", CUBE + net() +
    'net.addNode("MASH_Visibility")\n')
row(3983, "strength_half", "Strength node (position strength 0.5) after an Offset (Y 4)", CUBE + net() +
    'net.addNode("MASH_Offset")\n' + sa("MASH1_Offset", positionOffsetY=4.0) + 'net.addNode("MASH_Strength")\n' +
    sa("MASH1_Strength", positionStrength0=0.5, positionStrength1=0.5, positionStrength2=0.5))
row(3984, "falloff_inner_invert", "Offset (Y 5) with a Sphere falloff: inner radius 0, invert on, at x = 10 scale 6",
    CUBE + net() + 'node = net.addNode("MASH_Offset")\n' + sa("MASH1_Offset", positionOffsetY=5.0) +
    'fo = cmds.listRelatives(node.addFalloff(), parent=True)[0]\ncmds.setAttr(fo + ".translateX", 10)\n'
    'cmds.setAttr(fo + ".scale", 6, 6, 6)\ncmds.setAttr(fo + ".innerRadius", 0.0)\n'
    'cmds.setAttr(fo + ".invertFalloff", True)\n')
row(3985, "radial_amounts", "Distribute Radial with Rotate (30, 0, 0) and Scale (1, 1, 1) amounts",
    CUBE + net(style=2) + sa(D, rotateX=30.0, scaleX=1.0, scaleY=1.0, scaleZ=1.0))
row(3986, "grid_amounts", "Distribute Grid with Rotate (0, 90, 0) amount", CUBE + net(style=6) + sa(D, rotateY=90.0))
row(3987, "delay_offset", "Delay node (time step 4, offset 2) after a keyed Offset: frames 5, 10", CUBE + net() +
    KEYED_OFFSET + 'net.addNode("MASH_Delay")\n' + sa("MASH1_Delay", timeStep=4.0, offset=2.0), frames=[5, 10])
row(3988, "replicator_points", "Replicator node: 2 replicants, rotate points (0, 15, 0), scale points (0.5, 0, 0)",
    CUBE + net() + 'net.addNode("MASH_Replicator")\n' + sa("MASH1_Replicator", replicants=2, rotatePointsY=15.0,
                                                             scalePointsX=0.5))
row(3989, "transform_falloff", "Transform node (position Y 4) with a Sphere falloff at x = 0, scale 8", CUBE + net() +
    'node = net.addNode("MASH_Transform")\n' + sa("MASH1_Transform", positionAmount1=4.0) +
    'fo = cmds.listRelatives(node.addFalloff(), parent=True)[0]\ncmds.setAttr(fo + ".scale", 8, 8, 8)\n')
row(3990, "color_falloff", "Color node (red) with a Sphere falloff at x = 20, scale 9", CUBE + net() +
    'node = net.addNode("MASH_Color")\n' + sa("MASH1_Color", colorG=0.0, colorB=0.0) +
    'fo = cmds.listRelatives(node.addFalloff(), parent=True)[0]\ncmds.setAttr(fo + ".translateX", 20)\n'
    'cmds.setAttr(fo + ".scale", 9, 9, 9)\n')
row(3991, "orient_velocity", "Orient node, Velocity mode, after a keyed Offset: frames 2, 6", CUBE + net() +
    KEYED_OFFSET + 'net.addNode("MASH_Orient")\n' + sa("MASH1_Orient", orientMode=1), frames=[2, 6])
row(3992, "radial_offset", "Distribute Radial with radial offset (0, 2, 0)", CUBE + net(style=2) +
    sa(D, radialOffset1=2.0), todo="Distribute radial offset (a small tilt Maya applies from radialOffset)")
row(3993, "instancer_two_objects", "Instancer network of two objects (ID node: object index 0, 1, 0, 1 ...)",
    'a = cmds.polyCube(name="box")[0]\nb = cmds.polySphere(name="ball", r=0.5)[0]\ncmds.select(a, b)\n' +
    net("Instancer") + sa(D, pointCount=6))
row(3994, "vertex_wrap", "Distribute Mesh > Vertex with more points (12) than the cube's 8 vertices",
    CUBE + 'target = cmds.polyCube(name="ground", w=4, h=4, d=4)[0]\ncmds.select(cube)\n' + net() +
    'net.meshDistribute(target, 2)\n' + sa(D, pointCount=12))
row(3995, "linear_one", "Distribute Linear with a single point", CUBE + net() + sa(D, pointCount=1))
row(3996, "signal_cos_scale", "Signal Trigonometry, cosine on X, signal scale 2, step 50: frames 1, 4",
    CUBE + net() + 'net.addNode("MASH_Signal")\n' + sa("MASH1_Signal", signalType=4, trigonometryModeX=2,
                                                       signalScale=2.0, stepAmount=50.0), frames=[1, 4])
row(3997, "maths", "Maths node (defaults)", CUBE + net() + 'net.addNode("MASH_Maths")\n',
    todo="Maths node", unverified=AE_FAIL)
row(3998, "two_networks", "Two networks on one cube (MASH1 Linear, MASH2 Grid), second network named by Maya",
    CUBE + net() + 'cmds.select(cube)\nnet2 = mapi.Network()\nnet2.createNetwork(name="MASH1", distributionStyle=6)\n'
    'out_waiters = sorted(cmds.ls(type="MASH_Waiter"))\nout_names = [net2.waiter, net2.distribute, net2.instancer]\n')
row(3999, "delete_network", "Delete a network's waiter: Maya deletes the network's nodes and its Repro mesh",
    CUBE + net() + 'net.addNode("MASH_Offset")\ncmds.delete("MASH1")\n'
    'out_left = sorted(cmds.ls(type=("MASH_Waiter", "MASH_Distribute", "MASH_Offset", "MASH_Repro")))\n'
    'out_mesh = cmds.objExists("MASH1_ReproMesh")\n')


def write():
    os.makedirs(OUT, exist_ok=True)
    for num, name, desc, body, p in ROWS:
        path = os.path.join(OUT, "%d_mash_%s.py" % (num, name))
        text = '"""MASH: %s."""\nPARITY = %s\n\n%s\n%s' % (desc, pprint.pformat(p, width=110, sort_dicts=False),
                                                           PRE, body)
        with open(path, "w") as fh:
            fh.write(text)
    print("%d scenarios written" % len(ROWS))


if __name__ == "__main__":
    write()
