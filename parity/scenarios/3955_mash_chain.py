"""MASH: Node chain: Grid -> Offset (rotation Y 45) -> Transform (scale 1.5) -> Color (blue)."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro", distributionStyle=6)
net.addNode("MASH_Offset")
net.addNode("MASH_Transform")
net.addNode("MASH_Color")
cmds.setAttr("MASH1_Offset.rotateOffsetY", 45.0)
cmds.setAttr("MASH1_Transform.scaleAmount0", 1.5)
cmds.setAttr("MASH1_Transform.scaleAmount1", 1.5)
cmds.setAttr("MASH1_Transform.scaleAmount2", 1.5)
cmds.setAttr("MASH1_Color.colorR", 0.0)
cmds.setAttr("MASH1_Color.colorG", 0.0)
