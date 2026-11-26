"""Deform > Blend Shape > Bake Topology To Targets (bakePartialHistory -prePostDeformers) after smoothing the base."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Blend Shape/Bake Topology To Targets']}

import maya.cmds as cmds
import maya.mel as mel

base = cmds.polyCube(n="base")[0]
t1 = cmds.duplicate(base, n="t1")[0]
cmds.move(0, 0.5, 0, t1 + ".vtx[2:3]", r=True)
cmds.move(3, 0, 0, t1)
bs = cmds.blendShape(t1, base, n="bs")[0]
cmds.polySmooth(base)
cmds.select(base)
mel.eval("BakeTopologyToTargets")
out_n = [cmds.polyEvaluate(o, v=True) for o in (base, t1)]
