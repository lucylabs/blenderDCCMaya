"""Create > Lights > Volume Light (CreateVolumeLight, defaults)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Lights/Volume Light', 'Hypershade/Create/Lights/Volume Light']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
mel.eval("CreateVolumeLight")
out_l = cmds.ls(type="volumeLight")
out_i = cmds.getAttr(out_l[0] + ".intensity")
out_sel = cmds.ls(sl=True)
