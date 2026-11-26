"""nParticles > Use Selected Emitter (UseSelectedEmitter): a particle object, then an emitter."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nParticles/Use Selected Emitter']}

import maya.cmds as cmds
import maya.mel as mel

pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
e = cmds.emitter(n="em", pos=(0, 0, 0))[0]
cmds.select(pt, e)
mel.eval("UseSelectedEmitter")
out_c = cmds.listConnections(cmds.listRelatives(pt, shapes=True)[0], type="pointEmitter")
