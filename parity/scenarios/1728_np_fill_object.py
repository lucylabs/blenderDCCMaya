"""nParticles > Fill Object (ParticleFill, defaults) of a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nParticles/Fill Object'], 'limit': "Maya's Fill Object grid / inside test (particleFill) is not documented: Maya 2027 puts 1715 nParticles in the unit cube at Resolution 10 (no regular grid: 11x12x13 = 1716, 12^3 = 1728); the kit fills a 10^3 cell-centre grid (1000 particles); nParticle1 / nucleus1 / selection match"}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.select(c)
mel.eval("ParticleFill")
out_n = [cmds.particle(p, q=True, count=True) for p in cmds.ls(type="nParticle")]
