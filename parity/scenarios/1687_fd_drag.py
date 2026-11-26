"""Fields/Solvers > Drag (Drag runtime command, defaults) with nothing selected: a dragField at the origin."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Drag']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
mel.eval("Drag")
out_f = cmds.ls(type="dragField")
out_mag = round(cmds.getAttr(out_f[0] + ".magnitude"), 4)
out_att = round(cmds.getAttr(out_f[0] + ".attenuation"), 4)
