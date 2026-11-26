"""nParticles > Create Springs (CreateSpring, default options) of a selected particle object."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nParticles/Create Springs']}

import maya.cmds as cmds
import maya.mel as mel

pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
cmds.select(pt)
mel.eval("CreateSpring")
out_s = cmds.ls(type="spring")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
