"""Fields/Solvers > Radial (Radial runtime command, defaults) with nothing selected: a radialField at the origin."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Radial']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
mel.eval("Radial")
out_f = cmds.ls(type="radialField")
out_mag = round(cmds.getAttr(out_f[0] + ".magnitude"), 4)
out_att = round(cmds.getAttr(out_f[0] + ".attenuation"), 4)
