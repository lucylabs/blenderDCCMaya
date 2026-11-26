"""Fields/Solvers > Turbulence (Turbulence runtime command, defaults) with nothing selected: a turbulenceField at the origin."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Turbulence']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
mel.eval("Turbulence")
out_f = cmds.ls(type="turbulenceField")
out_mag = round(cmds.getAttr(out_f[0] + ".magnitude"), 4)
out_att = round(cmds.getAttr(out_f[0] + ".attenuation"), 4)
