"""Fields/Solvers > Volume Axis (VolumeAxis, default options) of a selected particle object."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Volume Axis']}

import maya.cmds as cmds
import maya.mel as mel

pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
cmds.select(pt)
mel.eval("VolumeAxis")
out_f = cmds.ls(type="volumeAxisField")
out_c = cmds.listConnections(cmds.listRelatives(pt, shapes=True)[0], type="volumeAxisField")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
