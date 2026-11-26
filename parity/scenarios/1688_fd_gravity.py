"""Fields/Solvers > Gravity (Gravity runtime command, defaults) with nothing selected: a gravityField at the origin."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Gravity']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
mel.eval("Gravity")
out_f = cmds.ls(type="gravityField")
out_mag = round(cmds.getAttr(out_f[0] + ".magnitude"), 4)
out_att = round(cmds.getAttr(out_f[0] + ".attenuation"), 4)
