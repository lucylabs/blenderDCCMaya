"""Fields/Solvers > Air (Air runtime command, defaults) with nothing selected: a airField at the origin."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Air']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
mel.eval("Air")
out_f = cmds.ls(type="airField")
out_mag = round(cmds.getAttr(out_f[0] + ".magnitude"), 4)
out_att = round(cmds.getAttr(out_f[0] + ".attenuation"), 4)
