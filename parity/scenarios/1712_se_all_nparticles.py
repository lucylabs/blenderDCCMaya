"""Select > All by Type > nParticles (SelectAllNParticles)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/nParticles']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
npa = cmds.nParticle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="nparts")[0]
cmds.select(clear=True)
mel.eval("SelectAllNParticles")
out_sel = sorted(cmds.ls(sl=True))
