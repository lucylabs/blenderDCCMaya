"""Display > Show > nParticles (ShowNParticles): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/nParticles']}

import maya.cmds as cmds
import maya.mel as mel

cmds.nParticle(p=[(0, 0, 0), (1, 1, 1)])
mel.eval("HideNParticles")
mel.eval("ShowNParticles")
out_v = sorted((t, cmds.getAttr(t + ".visibility")) for t in cmds.ls(transforms=True) if t not in ("persp", "top", "front", "side"))
