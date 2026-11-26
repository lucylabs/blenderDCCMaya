"""Modify > Evaluate Nodes > Particles off (DisableParticles), then on again (EnableParticles): node state."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/Particles']}

import maya.cmds as cmds
import maya.mel as mel

n = cmds.particle(p=[(0, 0, 0), (1, 0, 0)], n="pt")[1]
mel.eval("DisableParticles")
out_off = cmds.getAttr(n + ".nodeState")
mel.eval("EnableParticles")
out_on = cmds.getAttr(n + ".nodeState")
