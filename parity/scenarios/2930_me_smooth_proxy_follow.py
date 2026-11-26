"""Mesh > Smooth Proxy > Subdiv Proxy on a cube, then a cage vertex moved and the cage scaled: the smooth mesh follows its cage."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Smooth Proxy/Subdiv Proxy']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("SmoothProxy")
cmds.move(0, 0.5, 0, b + ".vtx[3]", relative=True)
cmds.scale(1, 2, 1, b)
out_s = [round(v, 4) for v in cmds.pointPosition("box1.vtx[3]", world=True)]
