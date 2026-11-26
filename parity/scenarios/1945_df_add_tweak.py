"""Deform > Add Tweak (AddTweak: deformableShape -createTweakNode) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Add Tweak']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("AddTweak")
out_tw = cmds.ls(type="tweak")
cmds.move(0, 1, 0, b + ".vtx[0]", r=True)
out_pt = cmds.pointPosition(b + ".vtx[0]", world=True)
