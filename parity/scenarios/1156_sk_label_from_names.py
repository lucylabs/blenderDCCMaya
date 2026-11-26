"""Skeleton > Joint Labelling > Label Based on Joint Names (LabelBasedOnJointNames) on root / L_arm / R_arm."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Skeleton/Joint Labelling/Label Based on Joint Names']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
r = cmds.joint(n="root", p=(0, 0, 0))
la = cmds.joint(n="L_arm", p=(2, 0, 0))
cmds.select(r)
ra = cmds.joint(n="R_arm", p=(-2, 0, 0))
cmds.select(clear=True)
J = [r, la, ra]
cmds.select(J)
mel.eval("LabelBasedOnJointNames")
out_labels = {j: [cmds.getAttr(j + ".side"), cmds.getAttr(j + ".type"), cmds.getAttr(j + ".otherType"), cmds.getAttr(j + ".drawLabel")] for j in cmds.ls(type="joint")}
