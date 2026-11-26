"""Deform > Morph (Morph) of a selected base cube toward a selected target cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Morph']}

import maya.cmds as cmds
import maya.mel as mel

base = cmds.polyCube(n="base")[0]
t = cmds.polyCube(n="tgt")[0]
cmds.move(0, 0.5, 0, t + ".vtx[2:3]", r=True)
cmds.move(3, 0, 0, t)
cmds.select(t, base)
mel.eval("Morph")
out_def = cmds.ls(type="morph")
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (base, i), world=True) for i in range(8)]
