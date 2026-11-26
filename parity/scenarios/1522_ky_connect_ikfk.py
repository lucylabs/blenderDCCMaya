"""Key > IK/FK Keys > Connect to IK/FK (ConnectNodeToIKFK): a locator connected to the handle's IK/FK switch."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/IK/FK Keys/Connect to IK/FK']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 4, 1), n="j2")
j3 = cmds.joint(p=(0, 8, 0), n="j3")
h = cmds.ikHandle(sj=j1, ee=j3, n="ik1")[0]
loc = cmds.spaceLocator(n="ctl")[0]
cmds.select(loc, h)
mel.eval("ConnectNodeToIKFK")
out_conn = cmds.listConnections(h + ".ikBlend", plugs=True)
