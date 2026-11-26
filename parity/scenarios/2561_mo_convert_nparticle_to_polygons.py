"""Modify > Convert > nParticle to Polygons (NParticleToPolygons) of a selected 3-point nParticle."""
PARITY = {'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Modify/Convert/nParticle to Polygons']}

import maya.cmds as cmds
import maya.mel as mel

n = cmds.nParticle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)])[0]
cmds.select(n)
mel.eval("NParticleToPolygons")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_m = sorted(cmds.ls(type="mesh"))
