"""MASH: Distribute Mesh > Vertex on a plane (normals up) (meshDistribute mode 2)."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
target = cmds.polyPlane(name="ground", w=10, h=6, sx=4, sy=3)[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.meshDistribute(target, 2)
