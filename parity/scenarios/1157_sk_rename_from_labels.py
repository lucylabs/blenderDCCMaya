"""Skeleton > Joint Labelling > Rename Joints From Labels: left 'Other' joint labelled 'hand'."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Skeleton/Joint Labelling/Rename Joints From Labels']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
r = cmds.joint(n="root", p=(0, 0, 0))
la = cmds.joint(n="L_arm", p=(2, 0, 0))
cmds.select(r)
ra = cmds.joint(n="R_arm", p=(-2, 0, 0))
cmds.select(clear=True)
J = [r, la, ra]
cmds.setAttr(la + ".side", 1)
cmds.setAttr(la + ".type", 18)
cmds.setAttr(la + ".otherType", "hand", type="string")
cmds.select(la)
mel.eval("RenameJointsFromLabels")
out_joints = sorted(cmds.ls(type="joint"))
