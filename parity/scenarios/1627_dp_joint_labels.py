"""Display > Animation > Joint Labels (ToggleJointLabels: displayJointLabels 2) on two selected joints."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Animation/Joint Labels']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
ja = cmds.joint(n="ja", p=(0, 0, 0))
jb = cmds.joint(n="jb", p=(0, 2, 0))
jc = cmds.joint(n="jc", p=(0, 4, 0))
cmds.setAttr(jb + ".type", 2)
cmds.select(ja, jb)
mel.eval("ToggleJointLabels")
out_draw = [cmds.getAttr(j + ".drawLabel") for j in (ja, jb, jc)]
