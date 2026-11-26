"""Modify > Evaluate Nodes > nParticles off, then on (doEnableNodeItems false / true nParticle)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/nParticles']}

import maya.cmds as cmds
import maya.mel as mel

n = cmds.listRelatives(cmds.nParticle(p=[(0, 0, 0), (1, 1, 1)])[0], shapes=True)[0]
mel.eval("doEnableNodeItems false nParticle")
out_off = cmds.getAttr(n + ".isDynamic")
mel.eval("doEnableNodeItems true nParticle")
out_on = cmds.getAttr(n + ".isDynamic")
