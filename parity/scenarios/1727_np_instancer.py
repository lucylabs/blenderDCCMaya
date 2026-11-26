"""nParticles > Instancer (particleInstancer) of a cube on three nParticles."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nParticles/Instancer']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
npa = cmds.nParticle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="nparts")[0]
out_i = cmds.particleInstancer(npa, addObject=True, object=c)
out_types = cmds.ls(type="instancer")
