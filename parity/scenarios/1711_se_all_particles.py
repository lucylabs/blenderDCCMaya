"""Select > All by Type > Particles (SelectAllParticles)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Particles']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
pa = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="parts")[0]
cmds.select(clear=True)
mel.eval("SelectAllParticles")
out_sel = sorted(cmds.ls(sl=True))
