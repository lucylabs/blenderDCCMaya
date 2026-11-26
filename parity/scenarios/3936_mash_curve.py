"""MASH: Curve node: points animated along a NURBS curve, frames 1, 10, 20."""
PARITY = {'dump': ['mash@1,10,20'], 'todo': 'Curve node (points travelling along the curve, their frames and offsets)'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

crv = cmds.curve(name="path", d=3, p=[(0, 0, 0), (5, 0, 5), (10, 5, 0), (15, 0, -5), (20, 0, 0)])
cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Curve")
shape = cmds.listRelatives(crv, shapes=True)[0]
cmds.connectAttr(shape + ".worldSpace[0]", "MASH1_Curve.inCurves[0]")
out_node = node.name
