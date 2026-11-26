"""MASH: Breakout node: the first two points drive two locators."""
PARITY = {'dump': ['mash'], 'todo': 'Breakout node (per-point outputs to transforms)'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Breakout")
outs = []
for i in range(2):
    loc = cmds.spaceLocator(name="out%d" % (i + 1))[0]
    cmds.connectAttr("MASH1_Breakout.outputs[%d].translate" % i, loc + ".translate")
    cmds.connectAttr("MASH1_Breakout.outputs[%d].rotate" % i, loc + ".rotate")
    cmds.connectAttr("MASH1_Breakout.outputs[%d].scale" % i, loc + ".scale")
