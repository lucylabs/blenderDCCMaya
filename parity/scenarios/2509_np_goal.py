"""nParticles > Goal (Goal, default weight 0.5): a particle object, then a sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nParticles/Goal']}

import maya.cmds as cmds
import maya.mel as mel

pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
s = cmds.polySphere(n="ball")[0]
cmds.select(pt, s)
mel.eval("Goal")
out_g = cmds.goal(pt, q=True, goal=True)
out_w = cmds.particle(pt, q=True, attribute="goalWeight[0]") if False else cmds.getAttr(cmds.listRelatives(pt, shapes=True)[0] + ".goalWeight[0]")
