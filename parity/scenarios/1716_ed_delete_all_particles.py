"""Edit > Delete All by Type > Particles (DeleteAllParticles)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Particles']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
pa = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="parts")[0]
mel.eval("DeleteAllParticles")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_n = [len(cmds.ls(type=t)) for t in ("particle", "nParticle", "nCloth", "nRigid", "rigidBody")]
