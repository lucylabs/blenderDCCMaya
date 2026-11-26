"""Create > Volume Primitives > Sphere (CreateVolumeSphere: createImplicitVolume sphere)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Volume Primitives/Sphere']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
mel.eval("CreateVolumeSphere")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(shapes=True) if cmds.nodeType(n) != "camera"))
out_mat = sorted(cmds.ls(materials=True))
out_sel = cmds.ls(sl=True)
