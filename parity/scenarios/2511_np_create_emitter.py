"""nParticles > Create Emitter (NCreateEmitter, default options): an omni emitter, nParticle and nucleus."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nParticles/Create Emitter']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("NCreateEmitter")
out_e = cmds.ls(type="pointEmitter")
out_np = cmds.ls(type="nParticle")
out_nu = cmds.ls(type="nucleus")
out_rate = [cmds.getAttr(e + ".rate") for e in out_e]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
