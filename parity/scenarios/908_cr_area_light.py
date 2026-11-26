"""Create > Lights > Area Light (default intensity and colour)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Create/Lights/Area Light']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("CreateAreaLight")
out_sel = cmds.ls(sl=True)
